import sys
from pathlib import Path

# Ensure project root is in sys.path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st
from task4_ai_chatbot.logic import reply

st.set_page_config(
    page_title="Task 4 — Gemini Chatbot",
    page_icon="💬",
    layout="wide"
)

st.title("💬 Task 4 — Interactive Gemini Chatbot")
st.caption(
    "Multi-turn conversational agent with session memory state management powered by Google Gemini 3.8 Flash."
)

if 'messages' not in st.session_state:
    st.session_state.messages = []

# Top controls
col_info, col_clear = st.columns([4, 1])
with col_info:
    msg_count = len(st.session_state.messages)
    st.caption(f"Conversation length: **{msg_count} messages** | History memory window: **Last 12 turns**")
with col_clear:
    if st.button("🧹 Clear Chat History", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# Starter prompts if chat is empty
if not st.session_state.messages:
    st.write("💡 **Quick Conversation Starters:**")
    sc1, sc2, sc3 = st.columns(3)
    if sc1.button("🤖 What are the 4 tasks in Datheon Internship?", use_container_width=True):
        st.session_state.messages.append({'role': 'user', 'content': 'What are the 4 tasks in Datheon Internship?'})
        st.rerun()
    if sc2.button("🔬 Explain RAG vs Fine-Tuning in simple terms", use_container_width=True):
        st.session_state.messages.append({'role': 'user', 'content': 'Explain RAG vs Fine-Tuning in simple terms'})
        st.rerun()
    if sc3.button("⚡ Give 3 prompt engineering tips for LLMs", use_container_width=True):
        st.session_state.messages.append({'role': 'user', 'content': 'Give 3 prompt engineering tips for LLMs'})
        st.rerun()

# Display chat history
for m in st.session_state.messages:
    avatar = "👤" if m['role'] == 'user' else "🤖"
    with st.chat_message(m['role'], avatar=avatar):
        st.markdown(m['content'])

# Handle user input
user_input = st.chat_input("Type your message here...")

# If triggered by a quick starter button or chat_input
pending_prompt = None
if user_input:
    pending_prompt = user_input
    st.session_state.messages.append({'role': 'user', 'content': user_input})
    with st.chat_message('user', avatar="👤"):
        st.markdown(user_input)
elif st.session_state.messages and st.session_state.messages[-1]['role'] == 'user':
    # Last message was added by a starter button
    pending_prompt = st.session_state.messages[-1]['content']

if pending_prompt:
    try:
        history_context = '\n'.join(
            f"{m['role']}: {m['content']}" for m in st.session_state.messages[-12:]
        )
        with st.chat_message('assistant', avatar="🤖"):
            with st.spinner("Gemini is thinking..."):
                response_text = reply(history_context)
                st.markdown(response_text)

        st.session_state.messages.append({'role': 'assistant', 'content': response_text})
    except Exception as e:
        st.error(f"❌ Error generating response:\n{e}")
