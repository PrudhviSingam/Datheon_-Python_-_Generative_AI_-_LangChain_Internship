import sys
from pathlib import Path

# Ensure project root is in sys.path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st
from task3_ai_agent.logic import run

st.set_page_config(
    page_title="Task 3 — Multi-Tool Agent",
    page_icon="🛠️",
    layout="wide"
)

st.title("🛠️ Task 3 — Bounded Multi-Tool AI Agent")
st.caption(
    "Autonomous agent pattern: LLM tool selection, bounded execution (AST Calculator, "
    "Workspace File Reader, DuckDuckGo Search), and grounded answer generation."
)

with st.expander("ℹ️ Available Agent Tools & Bounded Security Controls", expanded=False):
    st.markdown("""
    - **`calculator`**: Safe arithmetic evaluation via Python `ast` parser (no arbitrary code execution / `eval` disabled).
    - **`read_file`**: Bounded strictly to `task3_ai_agent/workspace/` (path traversal outside workspace blocked).
    - **`web_search`**: Real-time live web search using DuckDuckGo API.
    - **`direct`**: Answers conversational questions directly without tools.
    """)

st.write("💡 **Quick Test Scenarios (Click to Load):**")
c1, c2, c3 = st.columns(3)

if "agent_request" not in st.session_state:
    st.session_state.agent_request = "Calculate (45 * 12) / 3 + 25"

if c1.button("🧮 Tool 1: Calculator Test", use_container_width=True):
    st.session_state.agent_request = "Calculate (45 * 12) / 3 + 25"
if c2.button("📄 Tool 2: Read Workspace File", use_container_width=True):
    st.session_state.agent_request = "Read notes.txt and summarize it"
if c3.button("🌐 Tool 3: Web Search Test", use_container_width=True):
    st.session_state.agent_request = "Search for latest features in Python 3.13"

query = st.text_input(
    "Enter request for the AI Agent:",
    value=st.session_state.agent_request,
    placeholder="e.g. Calculate 2*(3+4), or Read notes.txt"
)

if st.button("🚀 Run Agent", type="primary", use_container_width=True):
    if not query.strip():
        st.warning("Please enter a request for the agent.")
    else:
        with st.spinner("Agent planning tool selection, executing tool, and synthesizing answer..."):
            try:
                answer, trace = run(query)

                st.subheader("🤖 Agent Final Answer")
                st.success(answer)

                st.write("---")
                st.subheader("🛠️ Tool Execution Trace")
                for step in trace:
                    with st.chat_message("assistant", avatar="⚙️"):
                        tool_name = step.get('tool', 'unknown')
                        st.markdown(f"**Tool Selected:** `{tool_name}`")
                        if 'input' in step:
                            st.markdown(f"**Tool Argument:** `{step.get('input')}`")
                        with st.expander("🔍 View Raw Tool Observation", expanded=True):
                            st.text(step.get('observation', ''))
            except Exception as e:
                st.error(f"❌ Error during agent execution:\n{e}")
