# Task 2 — Document Q&A / RAG Assistant

## Problem Statement & Deliverable
Connects Python to Google Gemini API to build a Retrieval-Augmented Generation (RAG) assistant.
- Ingests documents (PDF and TXT).
- Splits documents into passages/chunks.
- Uses vector similarity (TF-IDF + Cosine Similarity) to retrieve the top relevant passages matching the user's query.
- Prompts Gemini 3.8 Flash with strictly grounded context to prevent hallucinations and cite source passages.

---

## How to Run

### Option 1: Executable CLI Script (Standalone)
Run from the repository root:

1. **Automated Demo (queries internal knowledge base):**
```powershell
python task2_rag_assistant/rag_query.py --demo
```

2. **Ask custom question against default knowledge:**
```powershell
python task2_rag_assistant/rag_query.py --query "What are the four tasks in the internship?"
```

3. **Ask question against your own custom document (PDF or TXT):**
```powershell
python task2_rag_assistant/rag_query.py --file path/to/document.pdf --query "Summarize the key conclusions"
```

---

### Option 2: Interactive Streamlit UI
Run from the repository root:
```powershell
streamlit run task2_rag_assistant/app.py
```
- Upload any PDF or TXT file (or leave empty to query the built-in knowledge base).
- Click sample question buttons or type your own question.
- Click **"🔍 Answer from Document"** to inspect the grounded answer and retrieved source passages.
