```markdown
# 🩺 Medical Q&A Chatbot

A Medical Question Answering Chatbot built using the **MedQuAD dataset** and **Streamlit**.  
The chatbot allows users to ask medical questions and receive relevant answers in a **patient–doctor conversational UI**.

> ⚠️ This project is for **educational purposes only** and should not be used for real medical diagnosis.

---

## 🚀 Features

- 📚 Medical question answering using MedQuAD dataset
- 🔍 Retrieval-based answer mechanism
- 💬 Patient–Doctor chat-style user interface
- 🧬 Basic medical entity recognition (symptoms, diseases, treatments)
- 🖥️ Simple and clean Streamlit web interface
- 🗂️ Clean project structure with dataset excluded from GitHub

---

## 🧠 Project Architecture

```

User Question
↓
Question Retrieval (TF-IDF)
↓
Relevant Medical Answer
↓
Doctor AI Response (UI)

```

---

## 📁 Project Structure

```

medical-qa-chatbot/
│
├── assets/
│   ├── patient.png
│   └── doctor.png
│
├── data/                    # Not tracked by Git
│   └── medquad.csv
│
├── src/
│   ├── app.py               # Streamlit UI
│   ├── retriever.py         # Question retrieval logic
│   ├── entity_recognition.py
│   └── preprocess.py        # Dataset preprocessing
│
├── requirements.txt
├── README.md
└── .gitignore

````

---

## 📦 Dataset

This project uses the **MedQuAD (Medical Question Answering Dataset)**.

🔗 Dataset link:  
https://github.com/abachaa/MedQuAD

> The dataset is **not uploaded to GitHub** due to its size.  
> Please download it separately and preprocess it locally.

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/umrao001/medical-qa-chatbot.git
cd medical-qa-chatbot
````

---

### 2️⃣ Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate   # macOS / Linux
venv\Scripts\activate      # Windows
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Download MedQuAD Dataset

```bash
git clone https://github.com/abachaa/MedQuAD.git
```

---

### 5️⃣ Preprocess Dataset

```bash
python src/preprocess.py
```

This will generate:

```
data/medquad.csv
```

---

### 6️⃣ Run the Application

```bash
streamlit run src/app.py
```

---

## 💻 User Interface

* Patient question appears on the **left**
* Doctor/AI response appears on the **right**
* Chat bubbles simulate real doctor–patient interaction

---

## 🧪 Example Question

```
What are the symptoms of diabetes?
```

---

## 🎓 Educational Use

This project is suitable for:

* Academic projects
* Mini / Major projects
* MCA / BCA / Engineering submissions
* Demonstrating NLP and information retrieval concepts

---

## 🔮 Future Enhancements

* Integrate LLM-based RAG (FAISS + Transformers)
* Add multi-turn chat history
* Improve medical entity recognition
* Deploy on Streamlit Cloud
* Add confidence scoring for answers

---

## ⚠️ Disclaimer

This chatbot is **not a medical professional**.
Always consult a qualified doctor for medical advice.

---

## 📜 License

This project is open-source and intended for educational use.

````

---

## ✅ Next Steps

After pasting this into `README.md`, run:

```bash
git add README.md
git commit -m "Add README"
git push
````

