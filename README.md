# 🎓 Campus Predict AI

AI-powered Campus Placement Prediction System that predicts student placement chances using 6 Machine Learning models, recommends courses, companies and a 30-day improvement plan.

## 🔗 Live Demo
https://campus-predict-ai-oqgp.onrender.com/

## 👩‍💻 Developed By
**Shital Kumbhare**

## ✨ Features
- 🤖 Placement prediction using 6 ML Models
- 💰 Expected Salary Prediction (LPA)
- 🏢 Company Eligibility Check (TCS, Infosys, Wipro, Accenture, Capgemini, Google/Microsoft)
- 📊 Skill Gap Analysis (Present vs Missing Skills)
- 📅 30 Days Personalized Improvement Plan
- 📚 Recommended Courses with YouTube Links
- 🗄️ SQLite Database - Known student data auto-fetched
- 📄 Download Prediction Report

## 🧠 Machine Learning Models Used
| Model | Purpose |
|---|---|
| Random Forest | Best accuracy, ensemble learning |
| XGBoost | Gradient boosting, high performance |
| Logistic Regression | Binary classification |
| Decision Tree | Rule-based prediction |
| SVM | Support Vector Machine |
| KNN | K-Nearest Neighbors |

## 🛠️ Tech Stack
- **Frontend:** HTML, CSS, Bootstrap, Chart.js
- **Backend:** Python, Flask
- **ML:** Scikit-learn, XGBoost, Pandas, NumPy
- **Database:** SQLite
- **Deployment:** Render, Gunicorn, GitHub

## 📥 Input Parameters
- CGPA (out of 10)
- Attendance Percentage
- Technical Skills (Python, Java, DSA, SQL, ML, HTML, CSS, JavaScript)

## ▶️ How To Run Locally
```bash
git clone https://github.com/sdkumbhare06-crypto/campus-predict-ai.git
cd campus-predict-ai
pip install -r requirements.txt
python app.py
```
Open: http://127.0.0.1:5000

## 📂 Project Structure
```
campus-predict-ai/
├── app.py
├── campus.db
├── requirements.txt
├── Procfile
└── templates/
    ├── index.html
    ├── login.html
    ├── new_student.html
    └── dashboard.html
```

## 🎯 Future Scope
- Real college dataset integration
- Aptitude test score prediction
- Resume analysis using NLP
- Admin dashboard for TPO

---
⭐ If you like this project, give it a star!
