import sys
from pathlib import Path

# Ensure project root is in sys.path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st
from task2_rag_assistant.logic import answer, DEFAULT

st.set_page_config(
    page_title="Task 2 — Document Q&A (RAG)",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Task 2 — Document Q&A (RAG Assistant)")
st.caption(
    "Retrieval-Augmented Generation: Document chunking, TF-IDF vector retrieval, "
    "and strictly grounded Gemini response generation with source citation."
)

col_upload, col_kb = st.columns([2, 1])

with col_upload:
    uploaded_file = st.file_uploader(
        "Upload a custom PDF or TXT file (or leave empty to use built-in knowledge base):",
        type=["pdf", "txt"]
    )

with col_kb:
    st.info("ℹ️ **Active Knowledge Source:**\n" + (
        f"Custom Upload: `{uploaded_file.name}`" if uploaded_file else f"Default: `{DEFAULT.name}`"
    ))
    with st.expander("📖 View Default Knowledge Base Content", expanded=False):
        st.text(DEFAULT.read_text(encoding="utf-8"))

st.write("---")

# Quick sample question helpers
st.write("💡 **Sample Questions to Try:**")
sample_q1 = "What are the four tasks in the internship?"
sample_q2 = "How does Retrieval-Augmented Generation work?"
sample_q3 = "What should the system do when an answer is not in the document?"

cols = st.columns(3)
if "query_input" not in st.session_state:
    st.session_state.query_input = sample_q1

if cols[0].button(f"📌 {sample_q1}", use_container_width=True):
    st.session_state.query_input = sample_q1
if cols[1].button(f"📌 {sample_q2}", use_container_width=True):
    st.session_state.query_input = sample_q2
if cols[2].button(f"📌 {sample_q3}", use_container_width=True):
    st.session_state.query_input = sample_q3

question = st.text_input(
    "Enter your question:",
    value=st.session_state.query_input,
    placeholder="Ask anything about the uploaded document or knowledge base..."
)

if st.button("🔍 Answer from Document", type="primary", use_container_width=True):
    if not question.strip():
        st.warning("Please enter a question.")
    else:
        with st.spinner("Retrieving relevant passages and synthesizing grounded answer with Gemini..."):
            try:
                response_text, sources = answer(question=question, upload=uploaded_file)

                st.subheader("🤖 Grounded Answer")
                st.markdown(response_text)

                st.write("---")
                st.subheader("📑 Retrieved Source Citations")
                st.caption("Passages extracted and supplied to Gemini as grounding context:")
                for i, src in enumerate(sources, 1):
                    with st.expander(f"Passage {i}: {src.split(':', 1)[0]}", expanded=True):
                        st.write(src)
            except Exception as e:
                st.error(f"❌ Error during RAG execution:\n{e}")
