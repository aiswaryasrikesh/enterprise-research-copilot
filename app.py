import streamlit as st
from google import genai
from PyPDF2 import PdfReader

# ---- Page Config ----
st.set_page_config(page_title="Gemini RAG Assistant", layout="wide")

# ---- Custom CSS Styling ----
st.markdown("""
    <style>
    body {
        font-family: 'Segoe UI', sans-serif;
    }

    .main-title {
        font-size: 48px;
        font-weight: 700;
        color: #2E2E38;
        display: flex;
        align-items: center;
        gap: 15px;
        margin-bottom: 30px;
    }

    .subtitle {
        font-size: 18px;
        color: #6c757d;
        margin-bottom: 20px;
    }

    .stButton>button {
        background-color: #6C63FF;
        color: white;
        font-weight: 600;
        border-radius: 8px;
        padding: 10px 20px;
    }

    .stButton>button:hover {
        background-color: #5a54d1;
        color: white;
    }

    </style>
""", unsafe_allow_html=True)

# ---- Custom Title ----
st.markdown(
    '<div class="main-title">🤖 Autonomous Enterprise Research Copilot</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Upload a PDF and ask intelligent questions</div>',
    unsafe_allow_html=True
)

# ---- Gemini Client ----
client = genai.Client(api_key="AIzaSyAR__-WSDIdM0jFxOpTMuZtpSy4D0tL1us")

def extract_text(uploaded_file):
    reader = PdfReader(uploaded_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

uploaded_file = st.file_uploader("Upload PDF", type=["pdf"])

if uploaded_file:
    document_text = extract_text(uploaded_file)
    question = st.text_input("Ask a question")

    if st.button("Get Answer"):
        response = client.models.generate_content(
            model="models/gemini-2.5-flash",
            contents=f"{document_text}\n\nQuestion: {question}"
        )
        st.write(response.text)