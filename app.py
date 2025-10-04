import streamlit as st
import joblib
import docx2txt
import PyPDF2
import os

# Load model + vectorizer
model = joblib.load("resume_classifier_model.pkl")
vectorizer = joblib.load("tf_idf_vectorizer.pkl")

# --- Function to extract text from resume ---
def extract_text_from_file(uploaded_file):
    if uploaded_file.name.endswith(".pdf"):
        pdf_reader = PyPDF2.PdfReader(uploaded_file)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text()
        return text
    elif uploaded_file.name.endswith(".docx"):
        return docx2txt.process(uploaded_file)
    else:
        return None

# --- Streamlit UI ---
st.set_page_config(page_title="Smart Resume Classifier", page_icon="📄", layout="wide")

# Add some HTML/CSS for beauty
st.markdown("""
    <style>
    .main { background-color: #f4f9f9; }
    .title { font-size:40px; font-weight:bold; color:#2c3e50; text-align:center; }
    .subtitle { font-size:20px; color:#16a085; text-align:center; }
    .result-box { padding:20px; border-radius:10px; background:#ecf0f1; text-align:center; }
    </style>
""", unsafe_allow_html=True)

st.markdown('<div class="title">📄 Smart Resume Classifier</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Upload your resume and let AI categorize it</div>', unsafe_allow_html=True)

# File uploader
uploaded_file = st.file_uploader("Upload Resume (PDF/DOCX)", type=["pdf", "docx"])

if uploaded_file is not None:
    resume_text = extract_text_from_file(uploaded_file)

    if resume_text:
        # Transform & predict
        features = vectorizer.transform([resume_text])
        prediction = model.predict(features)[0] 

        # SHow Predection 
        st.markdown(
            f"<h3 style='color:pink;'>Predicted Category: <b>{prediction}</b></h3>",
            unsafe_allow_html=True
)
    else:
        st.error("❌ Unsupported file format or unable to read file.")
