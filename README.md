# Revanth - CodeAlpha Task 2: Chatbot for FAQs

## 💬 PayEasy Help Assistant

An FAQ chatbot for **PayEasy**, a made-up UPI payment app, built with **Python**, **Streamlit**, **NLTK** and **scikit-learn**.

## Features
- **NLP preprocessing:** lowercases and tokenizes text, removes common words and applies stemming.
- **FAQ matching:** uses TF-IDF and cosine similarity to find the closest question.
- **7 topics:** failed payments, refunds, UPI PIN, bank accounts, limits, wrong transfers and safety.
- **Chat interface:** message bubbles, times and quick question buttons.

## 📁 Project Structure
```
CodeAlpha_FAQChatbot/
├── app.py
├── faqs.py
├── requirements.txt
└── README.md
```

## ▶️ How to Run
```
pip install -r requirements.txt
python -m streamlit run app.py
```
