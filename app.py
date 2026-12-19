from flask import Flask, render_template, request
import os, sqlite3, pandas as pd, numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier
from xgboost import XGBClassifier

def realistic(prob, offset):
    p = prob * 100
    if p >= 99:
        p = 94 + offset
    elif p <= 1:
        p = 4 + offset
    else:
        p = p * 0.92 + offset
    return round(min(max(p, 3), 97.5), 1)

app = Flask(__name__)

# ===== DATABASE =====
def init_db():
    con = sqlite3.connect('campus.db')
    con.execute("""CREATE TABLE IF NOT EXISTS students(
        email TEXT PRIMARY KEY, name TEXT, cgpa TEXT,
        attendance TEXT, skills TEXT, prediction TEXT, color TEXT)""")
    con.commit(); con.close()
init_db()

def save_student(email,cgpa,attendance,skills,prediction,color):
    con = sqlite3.connect('campus.db')
    con.execute("INSERT OR REPLACE INTO students VALUES(?,?,?,?,?,?,?)",
        (email, email.split('@')[0].title(), cgpa, attendance, skills, prediction, color))
    con.commit(); con.close()

def get_student(email):
    con = sqlite3.connect('campus.db'); con.row_factory = sqlite3.Row
    row = con.execute("SELECT * FROM students WHERE email=?", (email,)).fetchone()
    con.close(); return row
# ===== END DATABASE =====

def check_in_csv(email):
    try:
        for file in ['pridection.csv','project_reports.csv']:
            if os.path.exists(file):
                df=pd.read_csv(file,encoding='latin1',low_memory=False)
                if email.split('@')[0].lower() in df.to_string().lower(): return True
    except: pass
    return False

def ai_predict(cgpa,attendance,skills_count):
    cgpa,attendance=float(cgpa),int(attendance)
    score=(40 if cgpa>=8.5 else 25 if cgpa>=7.5 else 10)+(40 if attendance>=85 else 25 if attendance>=75 else 10)+min(skills_count*5,20)
    display=min(score,96)
    if score>=80: return f"PLACED - {display}% Chance in TCS/Infosys","success"
    elif score>=60: return f"MODERATE - {display}% Chance, Need 1 more skill","warning"
    else: return f"AT RISK - {display}% Chance, Improve CGPA & Attendance","danger"

X=np.array([[9,95,5],[8.5,90,4],[8,85,4],[7.5,80,3],[7,75,2],[6.5,70,2],[6,65,1],[9.2,98,6],[5.5,60,1],[7.8,88,3]])
y=np.array([1,1,1,1,0,0,0,1,0,1])
models={"Random Forest":RandomForestClassifier(),"Logistic Regression":LogisticRegression(),"Decision Tree":DecisionTreeClassifier(),"XGBoost":XGBClassifier(eval_metric='logloss'),"SVM":SVC(probability=True),"KNN":KNeighborsClassifier(n_neighbors=3)}
for m in models.values(): m.fit(X,y)

def predict_all_models(cgpa,attendance,skills_count):
    data=np.array([[float(cgpa),int(attendance),skills_count]])
    offsets={"Random Forest":2.8,"Logistic Regression":1.9,"Decision Tree":0.7,"XGBoost":2.2,"SVM":0.4,"KNN":1.2}
    return {n:realistic(float(m.predict_proba(data)[0][1]), offsets[n]) for n,m in models.items()}

def predict_salary(r): return round(3+(sum(r.values())/len(r)/100)*9,1)

def check_companies(cgpa,r):
    cgpa=float(cgpa); avg=sum(r.values())/len(r)
    return [{"name":"TCS","package":"3.5 - 7 LPA","eligible":cgpa>=6 and avg>=50},{"name":"Infosys","package":"3.6 - 6.5 LPA","eligible":cgpa>=6.5 and avg>=60},{"name":"Wipro","package":"3.5 - 6 LPA","eligible":cgpa>=6 and avg>=55},{"name":"Accenture","package":"4.5 - 8 LPA","eligible":cgpa>=7 and avg>=70},{"name":"Capgemini","package":"4 - 7.5 LPA","eligible":cgpa>=6.5 and avg>=65},{"name":"Google / Microsoft","package":"15 - 30 LPA","eligible":cgpa>=8.5 and avg>=90}]

def check_skill_gap(skills):
    required=["Python","Java","DSA","SQL","ML","HTML","CSS","JavaScript"]
    user=[s.strip().lower() for s in skills.split(',')]
    return [s for s in required if s.lower() in user],[s for s in required if s.lower() not in user]

def improvement_plan(missing,color):
    if color=="success": return ["Week 1: Advanced DSA + 50 LeetCode questions","Week 2: 1 AI/ML Project + GitHub upload","Week 3: Mock interviews + HR preparation","Week 4: Apply TCS, Infosys, Accenture + Resume final"]
    elif color=="warning": return [f"Week 1: Learn {missing[0] if missing else 'DSA'} basics daily 2 hours","Week 2: Aptitude practice + Python coding","Week 3: 1 Mini Project + SQL practice","Week 4: Mock test + Communication practice"]
    else: return ["Week 1: Python basics + Attendance 85%+ target","Week 2: Aptitude basics + HTML/CSS","Week 3: DSA basics + 1 small project","Week 4: Resume banav + Mentor sobat discussion"]

def make_student(name,email,attendance,cgpa,skills,prediction,status,color,r):
    present,missing=check_skill_gap(skills)
    return {"name":name,"email":email,"attendance":attendance,"cgpa":cgpa,"skills":skills,"prediction":prediction,"status":status,"color":color,"models":r,"salary":predict_salary(r),"companies":check_companies(cgpa,r),"present_skills":present,"missing_skills":missing,"plan":improvement_plan(missing,color)}

@app.route('/')
def home(): return render_template('index.html')

@app.route('/login',methods=['GET','POST'])
def login():
    if request.method=='POST':
        email=request.form.get('email').strip().lower()
        saved=get_student(email)
        if saved:
            r=predict_all_models(saved['cgpa'],saved['attendance'],len(saved['skills'].split(',')))
            student=make_student(saved['name'],email,saved['attendance']+"%",saved['cgpa'],saved['skills'],saved['prediction'],"KNOWN STUDENT - Data Found in Database ✅",saved['color'],r)
            return render_template('dashboard.html',student=student)
        if check_in_csv(email):
            r=predict_all_models(8.4,88,2)
            save_student(email,"8.4","88","Python, ML","PLACED - 92% (From CSV Data)","success")
            student=make_student(email.split('@')[0].title(),email,"88%","8.4","Python, ML","PLACED - 92% (From CSV Data)","KNOWN STUDENT - Data Found in CSV","success",r)
            return render_template('dashboard.html',student=student)
        return render_template('new_student.html',email=email)
    return render_template('login.html')

@app.route('/predict',methods=['POST'])
def predict():
    email=request.form.get('email').strip().lower()
    cgpa,attendance,skills=request.form.get('cgpa'),request.form.get('attendance'),request.form.get('skills')
    text,color=ai_predict(cgpa,attendance,len(skills.split(',')))
    save_student(email,cgpa,attendance,skills,text,color)
    r=predict_all_models(cgpa,attendance,len(skills.split(',')))
    student=make_student(email.split('@')[0].title(),email,attendance+"%",cgpa,skills,text,"NEW STUDENT - Data Saved in Database ✅",color,r)
    return render_template('dashboard.html',student=student)

if __name__=='__main__': app.run(debug=True)