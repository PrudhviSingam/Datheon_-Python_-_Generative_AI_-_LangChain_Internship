import sys
from pathlib import Path
import json

# Ensure project root is in sys.path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st
from task1_json_extractor.logic import extract
from task1_json_extractor.prompts import build_extraction_prompt
from task1_json_extractor.schemas import Invoice, Resume

st.set_page_config(
    page_title="Task 1 — Structured JSON Extractor",
    page_icon="🧾",
    layout="wide"
)

st.title("🧾 Task 1 — Structured JSON Extractor")
st.caption(
    "Connects to Google Gemini API with parameterized prompt templates, "
    "few-shot examples, and strict Pydantic schema validation."
)

col_ctrl, col_sample = st.columns([2, 1])

with col_ctrl:
    doc_type = st.selectbox("Select Document Type", ["Invoice", "Resume"])

sample_dir = Path(__file__).parent / "sample_documents"
sample_invoice_path = sample_dir / "sample_invoice.txt"
sample_resume_path = sample_dir / "sample_resume.txt"

# State for text area content
if "source_text" not in st.session_state:
    st.session_state.source_text = ""

with col_sample:
    st.write("")
    st.write("")
    if st.button(f"📥 Load Sample Unstructured {doc_type}", use_container_width=True):
        target_path = sample_invoice_path if doc_type == "Invoice" else sample_resume_path
        if target_path.exists():
            st.session_state.source_text = target_path.read_text(encoding="utf-8")
            st.rerun()

source_text = st.text_area(
    "Unstructured Document Text (Invoice or Resume):",
    value=st.session_state.source_text,
    height=250,
    placeholder="Paste raw invoice text, receipt details, or resume content here..."
)

# Optional prompt inspection expander
with st.expander("🔍 Inspect Parameterized Prompt Template & Few-Shot Examples", expanded=False):
    schema_cls = Invoice if doc_type == "Invoice" else Resume
    preview_prompt = build_extraction_prompt(
        kind=doc_type,
        text="[USER_DOCUMENT_TEXT_HERE]",
        schema_dict=schema_cls.model_json_schema()
    )
    st.code(preview_prompt, language="markdown")

if st.button("🚀 Extract and Validate with Pydantic", type="primary", use_container_width=True):
    if not source_text.strip():
        st.warning("Please provide or load unstructured document text first.")
    else:
        with st.spinner("Calling Gemini API & enforcing Pydantic schema validation..."):
            try:
                validated_json = extract(text=source_text, kind=doc_type)
                st.success("✅ Extraction & Pydantic Schema Validation Passed Successfully!")
                
                tab1, tab2 = st.tabs(["📊 Interactive JSON Viewer", "📄 Raw Formatted JSON"])
                with tab1:
                    st.json(validated_json)
                with tab2:
                    st.code(json.dumps(validated_json, indent=2), language="json")

                st.download_button(
                    label="💾 Download Validated JSON",
                    data=json.dumps(validated_json, indent=2),
                    file_name=f"validated_{doc_type.lower()}_{validated_json.get('invoice_number', 'extracted')}.json",
                    mime="application/json",
                    use_container_width=True
                )
            except Exception as e:
                st.error(f"❌ Extraction / Validation Error:\n{e}")
