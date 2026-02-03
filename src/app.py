import streamlit as st
import os
from retriever import MedicalRetriever
from entity_recognition import extract_entities

# ---------------- Page Config ----------------
st.set_page_config(
    page_title="Medical Q&A Chatbot",
    layout="wide"
)

# ---------------- Paths ----------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_PATH = os.path.join(BASE_DIR, "data", "medquad.csv")

PATIENT_IMG = os.path.join(BASE_DIR, "patient.png")
DOCTOR_IMG = os.path.join(BASE_DIR, "doctor.png")

# ---------------- Load Retriever ----------------
retriever = MedicalRetriever(CSV_PATH)

# ---------------- Custom CSS ----------------
st.markdown("""
<style>
body {
    background-color: #f3e6d3;
}

.icon {
    text-align: center;
    font-size: 28px;
}

.bubble {
    padding: 18px;
    border-radius: 18px;
    width: 70%;
    font-size: 16px;
    position: relative;
    margin-top: 10px;
}

.patient-bubble {
    background-color: #ef6b6b;
    color: black;
}
.patient-bubble::after {
    content: "";
    position: absolute;
    left: -12px;
    top: 20px;
    border-width: 12px;
    border-style: solid;
    border-color: transparent #ef6b6b transparent transparent;
}

.doctor-bubble {
    background-color: #3a9fbf;
    color: white;
    margin-left: auto;
}
.doctor-bubble::after {
    content: "";
    position: absolute;
    right: -12px;
    top: 20px;
    border-width: 12px;
    border-style: solid;
    border-color: transparent transparent transparent #3a9fbf;
}
</style>
""", unsafe_allow_html=True)

# ---------------- Header ----------------
st.markdown("## 🩺 Medical Q&A Chatbot")
st.caption("Patient–Doctor conversational interface")

# ---------------- Symptom Icons ----------------
icon_cols = st.columns(6)
icons = ["🌡️", "🤧", "🤕", "🦠", "💊", "🧴"]
labels = ["Fever", "Cold", "Headache", "Virus", "Medicine", "Treatment"]

for col, icon, label in zip(icon_cols, icons, labels):
    with col:
        st.markdown(f"<div class='icon'>{icon}<br>{label}</div>", unsafe_allow_html=True)

st.markdown("---")

# ---------------- Input ----------------
question = st.text_input("💬 Ask your medical question")

if st.button("Ask Doctor 🤖"):
    if question.strip():
        answer = retriever.get_answer(question)
        entities = extract_entities(question)

        left, right = st.columns(2)

        # -------- Patient Side --------
        with left:
            if os.path.exists(PATIENT_IMG):
                st.image(PATIENT_IMG, width=220)
            else:
                st.markdown("### 👤 Patient")

            st.markdown(
                f"""
                <div class="bubble patient-bubble">
                <b>Patient</b><br>
                {question}
                </div>
                """,
                unsafe_allow_html=True
            )

        # -------- Doctor Side --------
        with right:
            if os.path.exists(DOCTOR_IMG):
                st.image(DOCTOR_IMG, width=220)
            else:
                st.markdown("### 🤖 Doctor AI")

            st.markdown(
                f"""
                <div class="bubble doctor-bubble">
                <b>Doctor AI</b><br>
                {answer}
                </div>
                """,
                unsafe_allow_html=True
            )

        # -------- Medical Entities --------
        st.markdown("### 🔬 Detected Medical Entities")
        st.json(entities)

    else:
        st.warning("Please enter a medical question.")
