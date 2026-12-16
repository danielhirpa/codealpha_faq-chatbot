FAQ Chatbot

An NLP-powered FAQ chatbot built in Python that preprocesses questions with NLTK, matches user queries against a JSON knowledge base using TF-IDF and cosine similarity, and serves an interactive chat UI with Streamlit.

Features
Structured FAQ knowledge base with intent labels (`faqs.json`)
Text preprocessing (lowercasing, punctuation removal, tokenization, stopword removal, lemmatization)
Similarity matching with confidence scores and fallback responses
Interactive web chat interface in Streamlit

Setup & Run
1. Create and activate a virtual environment:
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1