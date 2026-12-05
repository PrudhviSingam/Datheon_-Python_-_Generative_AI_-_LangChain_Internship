# Task 4 — Interactive Gemini Chatbot

## Problem Statement & Deliverable
A multi-turn conversational AI chatbot using Google Gemini 3.8 Flash:
- Maintains session dialogue history and context across turns.
- Generates natural, helpful, and accurate conversational responses.
- Allows clearing and resetting conversation state.

---

## How to Run

### Option 1: Executable CLI Script (Standalone)
Run from repository root:

1. **Automated Multi-Turn Demo (Tests context retention across 3 turns):**
```powershell
python task4_ai_chatbot/chat_cli.py --demo
```

2. **Interactive Terminal Chat Session:**
```powershell
python task4_ai_chatbot/chat_cli.py
```
*(Chat directly in terminal. Type `clear` to reset or `exit` to quit).*

---

### Option 2: Interactive Streamlit UI
Run from repository root:
```powershell
streamlit run task4_ai_chatbot/app.py
```
- Click quick conversation starter buttons or type freely in the bottom input bar.
- Test follow-up questions to see multi-turn memory in action.
- Click **"🧹 Clear Chat History"** to reset the conversation.
