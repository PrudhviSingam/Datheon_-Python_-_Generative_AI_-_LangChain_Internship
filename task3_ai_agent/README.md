# Task 3 — Bounded Multi-Tool AI Agent

## Problem Statement & Deliverable
An autonomous tool-calling AI agent pattern using Google Gemini API:
1. **Planner**: Decides the best bounded tool based on the user's intent.
2. **Tools**:
   - `calculator`: AST-based safe arithmetic parser (no unsafe `eval`).
   - `read_file`: Filesystem reader strictly sandboxed to `task3_ai_agent/workspace/`.
   - `web_search`: Live search via DuckDuckGo API.
   - `direct`: Answers without tools when unnecessary.
3. **Synthesis**: Grounds final answer exclusively on the tool observation.

---

## How to Run

### Option 1: Executable CLI Script (Standalone)
Run from repository root:

1. **Automated Demo (Runs Calculator, File Reader, and Web Search):**
```powershell
python task3_ai_agent/agent_runner.py --demo
```

2. **Calculator Test:**
```powershell
python task3_ai_agent/agent_runner.py --request "Calculate (45 * 12) / 3 + 25"
```

3. **Workspace File Reader Test:**
```powershell
python task3_ai_agent/agent_runner.py --request "Read notes.txt"
```

4. **Live Web Search Test:**
```powershell
python task3_ai_agent/agent_runner.py --request "Search for latest Python 3.13 features"
```

---

### Option 2: Interactive Streamlit UI
Run from repository root:
```powershell
streamlit run task3_ai_agent/app.py
```
- Click 1-click test buttons for Calculator, Workspace File, or Web Search.
- View real-time **Tool Execution Trace** (Selected Tool, Arguments, and Raw Observations).
- Inspect synthesized grounded answer.
