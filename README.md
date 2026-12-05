# Datheon Generative AI Internship

Four Python/GenAI practice tasks: structured extraction, document Q&A/RAG, bounded multi-tool agent, and interactive chatbot.

## Setup (Windows PowerShell)
Recommended Python: 3.11 or 3.12. Python 3.13 may work, but if dependency installation fails use Python 3.12.
```powershell
cd path\to\Datheon_Generative_AI_Internship
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```
Edit `.env`, paste your Gemini API key after `GEMINI_API_KEY=`, and save. Never commit `.env`.

## Run
```powershell
streamlit run app.py
```

### Standalone Executable CLI Scripts (Task-wise)
Each task has an executable deliverable script that can be run from the root directory:
```powershell
# Task 1: Structured JSON Extractor
python task1_json_extractor/extractor.py --demo

# Task 2: Document Q&A (RAG Assistant)
python task2_rag_assistant/rag_query.py --demo

# Task 3: Bounded Multi-Tool AI Agent
python task3_ai_agent/agent_runner.py --demo

# Task 4: Interactive Gemini Chatbot
python task4_ai_chatbot/chat_cli.py --demo
```

### Interactive Streamlit Web Apps (Task-wise)
Run each task independently (separate terminal command, from project root):
```powershell
streamlit run task1_json_extractor/app.py
streamlit run task2_rag_assistant/app.py
streamlit run task3_ai_agent/app.py
streamlit run task4_ai_chatbot/app.py
```
Stop with Ctrl+C. Main dashboard provides overview; task apps are independently runnable.

## Test
```powershell
python -m compileall .
python -m unittest discover -s tests -v
```
Then manually verify: Task 1 extracts and downloads JSON; Task 2 answers from sample text and a test PDF/TXT with sources; Task 3 calculates `2*(3+4)`, reads `notes.txt`, and runs web search; Task 4 preserves history and clears chat. Test missing API key and invalid inputs too. Live Gemini/web functionality requires network and valid credentials. Automated syntax/tests do not prove the live API works.

## GitHub
Create a public repository named `Datheon_Generative_AI_Internship`. Check `git status` and ensure `.env` is not listed. Then:
```powershell
git init
git add .
git commit -m "Build Datheon GenAI internship tasks"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/Datheon_Generative_AI_Internship.git
git push -u origin main
```
Replace `YOUR_USERNAME` with your GitHub username.

## Deploy to Streamlit Community Cloud
1. Visit https://share.streamlit.io/ and connect GitHub.
2. Create app from your repository, branch `main`, main file `app.py`.
3. In app Settings → Secrets add:
```toml
GEMINI_API_KEY = "your_real_api_key"
GEMINI_MODEL = "gemini-3.8-flash"
```
4. Deploy, open the public URL, test each task using the dedicated task commands locally first. For public task demos, deploy each task folder as a separate Streamlit app with its own main-file path if desired.
5. If deployment fails, inspect build logs and resolve the first dependency/import error.

## Honest scope notes
Task 2 currently uses TF-IDF/cosine retrieval, a lightweight RAG baseline, not neural embeddings with FAISS/Chroma. Task 3 is a one-tool-per-request demo, not an unrestricted autonomous agent. Review outputs before relying on them. Never expose API keys or upload private documents to a public demo.
