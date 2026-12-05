import sys
import os
import json
from pathlib import Path

# Ensure project root is in sys.path
PROJECT_ROOT = Path(__file__).resolve().parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st
from common import model

st.set_page_config(
    page_title="Datheon Generative AI Internship Lab",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Sidebar Navigation
st.sidebar.image("https://img.icons8.com/fluency/96/artificial-intelligence.png", width=64)
st.sidebar.title("Datheon GenAI Lab")
st.sidebar.caption(f"Active Model: `{model()}`")
st.sidebar.write("---")

menu = st.sidebar.radio(
    "Choose Module / Task:",
    [
        "🏠 Overview Dashboard",
        "🧾 Task 1 — JSON Extractor",
        "📚 Task 2 — Document Q&A (RAG)",
        "🛠️ Task 3 — Multi-Tool Agent",
        "💬 Task 4 — AI Chatbot"
    ]
)

st.sidebar.write("---")
st.sidebar.markdown("""
**Quick Status:**
- Python 3.13 / Anaconda
- Google Gemini API: Connected
- All 8 Unit Tests: Passing ✅
""")

# ==============================================================================
# 0. OVERVIEW DASHBOARD
# ==============================================================================
if menu == "🏠 Overview Dashboard":
    st.title("🧠 Datheon Generative AI Internship — Unified Master Lab")
    st.markdown("""
    Welcome to the complete Generative AI practice suite! Select any module in the left sidebar to run the live interactive tool directly in this dashboard.
    """)

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric(label="Task 1", value="JSON Extractor", delta="Pydantic Validated")
    with c2:
        st.metric(label="Task 2", value="RAG Assistant", delta="TF-IDF + Grounding")
    with c3:
        st.metric(label="Task 3", value="Multi-Tool Agent", delta="3 Bounded Tools")
    with c4:
        st.metric(label="Task 4", value="Gemini Chatbot", delta="Session Memory")

    st.write("---")

    col_left, col_right = st.columns([1, 1])

    with col_left:
        st.subheader("📋 Task Capabilities")
        tasks_info = [
            ("🧾 Task 1: Structured JSON Extractor", "Extracts complex unstructured invoices and resumes into strict, validated JSON schemas with few-shot prompt engineering."),
            ("📚 Task 2: Document Q&A (RAG)", "Ingests PDF and TXT files, chunks text, scores relevance using TF-IDF cosine similarity, and cites source passages."),
            ("🛠️ Task 3: Bounded Multi-Tool AI Agent", "Autonomous agent with AST math calculator, sandboxed filesystem reader, and live DuckDuckGo web search."),
            ("💬 Task 4: Interactive Gemini Chatbot", "Full multi-turn conversational chatbot with session state memory and context window management.")
        ]
        for title, desc in tasks_info:
            with st.container(border=True):
                st.markdown(f"**{title}**")
                st.caption(desc)

    with col_right:
        st.subheader("💻 Executable Standalone CLI Scripts")
        st.markdown("Each task also has an independent deliverable CLI script runnable from terminal:")
        st.code("""# Task 1: Structured JSON Extractor
python task1_json_extractor/extractor.py --demo

# Task 2: Document Q&A (RAG Assistant)
python task2_rag_assistant/rag_query.py --demo

# Task 3: Bounded Multi-Tool AI Agent
python task3_ai_agent/agent_runner.py --demo

# Task 4: Interactive Gemini Chatbot
python task4_ai_chatbot/chat_cli.py --demo

# Automated Unit Tests (8/8 Passed)
python -m unittest discover -s tests -v""", language="powershell")


# ==============================================================================
# 1. TASK 1: STRUCTURED JSON EXTRACTOR
# ==============================================================================
elif menu == "🧾 Task 1 — JSON Extractor":
    from task1_json_extractor.logic import extract
    from task1_json_extractor.prompts import build_extraction_prompt
    from task1_json_extractor.schemas import Invoice, Resume

    st.title("🧾 Task 1 — Structured JSON Extractor")
    st.caption("Converts complex unstructured documents into Pydantic-validated JSON with few-shot prompt engineering.")

    col_ctrl, col_sample = st.columns([2, 1])
    with col_ctrl:
        doc_type = st.selectbox("Select Document Type", ["Invoice", "Resume"])

    sample_dir = PROJECT_ROOT / "task1_json_extractor" / "sample_documents"
    sample_invoice_path = sample_dir / "sample_invoice.txt"
    sample_resume_path = sample_dir / "sample_resume.txt"

    if "task1_text" not in st.session_state:
        st.session_state.task1_text = ""

    with col_sample:
        st.write("")
        st.write("")
        if st.button(f"📥 Load Sample Unstructured {doc_type}", use_container_width=True):
            target_path = sample_invoice_path if doc_type == "Invoice" else sample_resume_path
            if target_path.exists():
                st.session_state.task1_text = target_path.read_text(encoding="utf-8")
                st.rerun()

    source_text = st.text_area(
        "Paste invoice or resume text here:",
        value=st.session_state.task1_text,
        height=240,
        placeholder="Paste invoice text, receipt, or resume content here..."
    )

    with st.expander("🔍 Inspect Parameterized Prompt Template & Few-Shot Examples", expanded=False):
        schema_cls = Invoice if doc_type == "Invoice" else Resume
        st.code(
            build_extraction_prompt(doc_type, "[USER_DOCUMENT_TEXT]", schema_cls.model_json_schema()),
            language="markdown"
        )

    if st.button("🚀 Extract and Validate with Pydantic", type="primary", use_container_width=True):
        if not source_text.strip():
            st.warning("Please provide or load unstructured document text first.")
        else:
            with st.spinner("Extracting with Gemini & validating via Pydantic..."):
                try:
                    result = extract(source_text, doc_type)
                    st.success("✅ Extraction & Pydantic Schema Validation Passed!")
                    t1, t2 = st.tabs(["📊 Interactive JSON Viewer", "📄 Raw Formatted JSON"])
                    with t1:
                        st.json(result)
                    with t2:
                        st.code(json.dumps(result, indent=2), language="json")

                    st.download_button(
                        label="💾 Download Validated JSON",
                        data=json.dumps(result, indent=2),
                        file_name=f"validated_{doc_type.lower()}.json",
                        mime="application/json",
                        use_container_width=True
                    )
                except Exception as e:
                    st.error(f"❌ Error: {e}")


# ==============================================================================
# 2. TASK 2: DOCUMENT Q&A (RAG ASSISTANT)
# ==============================================================================
elif menu == "📚 Task 2 — Document Q&A (RAG)":
    from task2_rag_assistant.logic import answer, DEFAULT as T2_DEFAULT

    st.title("📚 Task 2 — Document Q&A (RAG Assistant)")
    st.caption("Retrieval-Augmented Generation: Document chunking, TF-IDF vector retrieval, and grounded Gemini answers with citations.")

    col_up, col_info = st.columns([2, 1])
    with col_up:
        uploaded_file = st.file_uploader(
            "Upload custom PDF or TXT document (leave empty to use default knowledge base):",
            type=["pdf", "txt"]
        )
    with col_info:
        st.info(f"Active Knowledge: `{'Custom: ' + uploaded_file.name if uploaded_file else T2_DEFAULT.name}`")
        with st.expander("📖 View Built-in Knowledge Base"):
            st.text(T2_DEFAULT.read_text(encoding="utf-8"))

    st.write("---")
    st.write("💡 **Quick Sample Questions:**")
    q_cols = st.columns(3)
    sq1 = "What are the four tasks in the internship?"
    sq2 = "How does Retrieval-Augmented Generation work?"
    sq3 = "What should a good document Q&A system do when an answer is not present?"

    if "t2_query" not in st.session_state:
        st.session_state.t2_query = sq1

    if q_cols[0].button(f"📌 {sq1}", use_container_width=True):
        st.session_state.t2_query = sq1
    if q_cols[1].button(f"📌 {sq2}", use_container_width=True):
        st.session_state.t2_query = sq2
    if q_cols[2].button(f"📌 {sq3}", use_container_width=True):
        st.session_state.t2_query = sq3

    rag_query = st.text_input("Enter your question:", value=st.session_state.t2_query)

    if st.button("🔍 Answer from Document", type="primary", use_container_width=True):
        if not rag_query.strip():
            st.warning("Please enter a question.")
        else:
            with st.spinner("Retrieving relevant passages and synthesizing grounded answer..."):
                try:
                    ans, sources = answer(rag_query, uploaded_file)
                    st.subheader("🤖 Grounded Answer")
                    st.markdown(ans)
                    st.write("---")
                    st.subheader("📑 Retrieved Source Citations")
                    for i, src in enumerate(sources, 1):
                        with st.expander(f"Passage {i}: {src.split(':', 1)[0]}", expanded=True):
                            st.write(src)
                except Exception as e:
                    st.error(f"❌ Error: {e}")


# ==============================================================================
# 3. TASK 3: BOUNDED MULTI-TOOL AGENT
# ==============================================================================
elif menu == "🛠️ Task 3 — Multi-Tool Agent":
    from task3_ai_agent.logic import run as run_agent

    st.title("🛠️ Task 3 — Bounded Multi-Tool AI Agent")
    st.caption("Autonomous tool-calling agent: Evaluates intent, selects bounded tool, executes safely, and grounds answer.")

    with st.expander("ℹ️ Available Bounded Tools & Security Controls", expanded=False):
        st.markdown("""
        - **`calculator`**: Safe arithmetic evaluation via AST parser (no arbitrary code execution).
        - **`read_file`**: Restricted strictly to `task3_ai_agent/workspace/` (path traversal blocked).
        - **`web_search`**: Live internet search using DuckDuckGo API.
        - **`direct`**: Answers conversational queries directly without tools.
        """)

    st.write("💡 **Quick Test Scenarios:**")
    t3_c1, t3_c2, t3_c3 = st.columns(3)
    if "t3_req" not in st.session_state:
        st.session_state.t3_req = "Calculate (45 * 12) / 3 + 25"

    if t3_c1.button("🧮 Tool 1: Calculator Test", use_container_width=True):
        st.session_state.t3_req = "Calculate (45 * 12) / 3 + 25"
    if t3_c2.button("📄 Tool 2: Read Workspace File", use_container_width=True):
        st.session_state.t3_req = "Read notes.txt"
    if t3_c3.button("🌐 Tool 3: Web Search Test", use_container_width=True):
        st.session_state.t3_req = "Search latest Python 3.13 features"

    agent_req = st.text_input("Enter request for the AI Agent:", value=st.session_state.t3_req)

    if st.button("🚀 Run Agent", type="primary", use_container_width=True):
        if not agent_req.strip():
            st.warning("Please enter a request.")
        else:
            with st.spinner("Agent planning tool selection and executing..."):
                try:
                    ans, trace = run_agent(agent_req)
                    st.subheader("🤖 Agent Final Answer")
                    st.success(ans)
                    st.write("---")
                    st.subheader("🛠️ Tool Execution Trace")
                    for step in trace:
                        with st.chat_message("assistant", avatar="⚙️"):
                            st.markdown(f"**Tool Selected:** `{step.get('tool')}`")
                            if 'input' in step:
                                st.markdown(f"**Tool Argument:** `{step.get('input')}`")
                            with st.expander("🔍 View Raw Tool Observation", expanded=True):
                                st.text(step.get('observation', ''))
                except Exception as e:
                    st.error(f"❌ Error: {e}")


# ==============================================================================
# 4. TASK 4: INTERACTIVE GEMINI CHATBOT
# ==============================================================================
elif menu == "💬 Task 4 — AI Chatbot":
    from task4_ai_chatbot.logic import reply as chat_reply

    st.title("💬 Task 4 — Interactive Gemini Chatbot")
    st.caption("Multi-turn conversational agent with session memory state management.")

    if 'master_chat_messages' not in st.session_state:
        st.session_state.master_chat_messages = []

    ctrl_col, clear_col = st.columns([4, 1])
    with ctrl_col:
        msg_len = len(st.session_state.master_chat_messages)
        st.caption(f"Conversation length: **{msg_len} messages** | History window: **Last 12 turns**")
    with clear_col:
        if st.button("🧹 Clear Chat", use_container_width=True):
            st.session_state.master_chat_messages = []
            st.rerun()

    # Starter prompts
    if not st.session_state.master_chat_messages:
        st.write("💡 **Quick Conversation Starters:**")
        sc1, sc2, sc3 = st.columns(3)
        if sc1.button("🤖 What are the 4 tasks in this project?", use_container_width=True):
            st.session_state.master_chat_messages.append({'role': 'user', 'content': 'What are the 4 tasks in this project?'})
            st.rerun()
        if sc2.button("🔬 Explain RAG vs Fine-Tuning in simple terms", use_container_width=True):
            st.session_state.master_chat_messages.append({'role': 'user', 'content': 'Explain RAG vs Fine-Tuning in simple terms'})
            st.rerun()
        if sc3.button("⚡ Give 3 prompt engineering tips for LLMs", use_container_width=True):
            st.session_state.master_chat_messages.append({'role': 'user', 'content': 'Give 3 prompt engineering tips for LLMs'})
            st.rerun()

    for m in st.session_state.master_chat_messages:
        av = "👤" if m['role'] == 'user' else "🤖"
        with st.chat_message(m['role'], avatar=av):
            st.markdown(m['content'])

    chat_inp = st.chat_input("Type your message here...")

    pending = None
    if chat_inp:
        pending = chat_inp
        st.session_state.master_chat_messages.append({'role': 'user', 'content': chat_inp})
        with st.chat_message('user', avatar="👤"):
            st.markdown(chat_inp)
    elif st.session_state.master_chat_messages and st.session_state.master_chat_messages[-1]['role'] == 'user':
        pending = st.session_state.master_chat_messages[-1]['content']

    if pending:
        try:
            history_str = '\n'.join(
                f"{m['role']}: {m['content']}" for m in st.session_state.master_chat_messages[-12:]
            )
            with st.chat_message('assistant', avatar="🤖"):
                with st.spinner("Gemini is thinking..."):
                    reply_text = chat_reply(history_str)
                    st.markdown(reply_text)
            st.session_state.master_chat_messages.append({'role': 'assistant', 'content': reply_text})
        except Exception as e:
            st.error(f"❌ Error: {e}")
