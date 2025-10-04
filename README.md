# 📄 Resume Screening AI App

An AI-powered application that automatically **screens resumes** and predicts the **job category/domain** (e.g., Data Science, HR, Software Engineering).  
Built with **NLP (TF-IDF)** + **SVM Classifier**, and deployed with **Streamlit** for an interactive web interface.  

---

## 🚀 Features
- Upload resumes in **PDF or DOCX** format
- Extracts and cleans text automatically
- Predicts the **resume category** with high accuracy
- Interactive **Streamlit UI**
- Easily extendable with new datasets or ML models

---

## 🛠️ Tech Stack
- **Python 3.9+**
- **NLP**: NLTK, TF-IDF
- **Machine Learning**: Scikit-learn (SVM)
- **Web App**: Streamlit
- **Resume Parsing**: docx2txt, PyPDF2

---

## 📂 Project Structure
Resume-Screening-AI-app/
│
├── app.py # Main Streamlit app
├── model.pkl # Trained ML model (SVM)
├── vectorizer.pkl # Saved TF-IDF vectorizer
├── requirements.txt # Dependencies
├── README.md # Project documentation
└── .gitignore # Ignore unnecessary files


---

## ⚙️ Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Yuvraj-Singh-bot/Resume-Screening-AI-app.git
   cd Resume-Screening-AI-app

python -m venv env
# Activate the env:
# On Windows:
env\Scripts\activate
# On Linux/Mac:
source env/bin/activate

pip install -r requirements.txt

# Run the app locally 
streamlit run app.py
