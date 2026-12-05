# Task 1 — Structured JSON Extractor

## Problem Statement & Deliverable
Connects Python to Google Gemini API, uses parameterized prompt templates with few-shot examples, and enforces strictly validated JSON outputs for invoice or resume analysis using Pydantic schemas.

### Key Components:
- **`schemas.py`**: Strict Pydantic models for `Invoice` (with `LineItem`) and `Resume` (with `Education`, `WorkExperience`, `Project`).
- **`prompts.py`**: Parameterized prompt templates with realistic few-shot demonstration inputs and outputs.
- **`logic.py`**: Extraction workflow sending prompts to Gemini API, stripping fences, and validating via Pydantic.
- **`extractor.py`**: **Executable CLI script** parsing complex unstructured text documents into validated JSON schemas.
- **`app.py`**: Interactive Streamlit web interface with built-in sample document loaders, prompt template inspector, and JSON export.
- **`sample_documents/`**: Complex unstructured invoice and resume files for immediate testing.

---

## How to Run

### Option 1: Executable CLI Script (Standalone)
Run from repository root:

1. **Automated Demo (runs both invoice and resume extraction):**
```powershell
python task1_json_extractor/extractor.py --demo
```

2. **Parse Unstructured Invoice:**
```powershell
python task1_json_extractor/extractor.py --type invoice --file task1_json_extractor/sample_documents/sample_invoice.txt
```

3. **Parse Unstructured Resume (and save JSON to file):**
```powershell
python task1_json_extractor/extractor.py --type resume --file task1_json_extractor/sample_documents/sample_resume.txt --output extracted_resume.json
```

---

### Option 2: Interactive Streamlit UI
Run from repository root:
```powershell
streamlit run task1_json_extractor/app.py
```
- Click **"📥 Load Sample Unstructured Invoice"** or **"📥 Load Sample Unstructured Resume"**.
- Click **"🚀 Extract and Validate with Pydantic"**.
- View interactive JSON tree, raw formatted JSON, and click **"💾 Download Validated JSON"**.
