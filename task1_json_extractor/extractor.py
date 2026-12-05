#!/usr/bin/env python3
"""
Task 1: Executable script parsing complex unstructured text documents into validated JSON schemas.
Uses Google Gemini API, parameterized prompt templates with few-shot examples, and Pydantic schema validation.

Usage:
  python task1_json_extractor/extractor.py --demo
  python task1_json_extractor/extractor.py --type invoice --file task1_json_extractor/sample_documents/sample_invoice.txt
  python task1_json_extractor/extractor.py --type resume --file task1_json_extractor/sample_documents/sample_resume.txt --output result.json
"""
import sys
import os
import argparse
import json
from pathlib import Path

# Ensure project root is in sys.path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from task1_json_extractor.logic import extract
from task1_json_extractor.schemas import Invoice, Resume


def parse_document(text: str, doc_type: str, output_path: str = None) -> dict:
    """
    Parses unstructured document text into a validated JSON schema.
    """
    print(f"\n{'='*70}")
    print(f"  DOCUMENT EXTRACTION & PYDANTIC VALIDATION")
    print(f"  Target Type: {doc_type.upper()}")
    print(f"  Input Length: {len(text)} characters")
    print(f"{'='*70}")

    print("\n[1/3] Building Parameterized Prompt with Few-Shot Examples...")
    schema_cls = Invoice if doc_type.capitalize() == "Invoice" else Resume
    print(f"      Schema: {schema_cls.__name__} (Fields: {', '.join(schema_cls.model_fields.keys())})")

    print("\n[2/3] Calling Google Gemini API for structured extraction...")
    try:
        validated_data = extract(text=text, kind=doc_type)
    except Exception as e:
        print(f"\n❌ EXTRACTION / VALIDATION ERROR:\n{e}")
        sys.exit(1)

    print("\n[3/3] ✅ Pydantic Schema Validation Passed!")
    json_output = json.dumps(validated_data, indent=2)

    print("\n--- EXTRACTED VALIDATED JSON RESULT ---")
    print(json_output)
    print("---------------------------------------")

    if output_path:
        out_file = Path(output_path)
        out_file.write_text(json_output, encoding="utf-8")
        print(f"\n💾 Output successfully saved to: {out_file.resolve()}")

    return validated_data


def run_demo():
    """Runs automated extraction on sample invoice and sample resume."""
    print("=" * 70)
    print("  RUNNING TASK 1 AUTOMATED DEMONSTRATION")
    print("=" * 70)

    sample_dir = Path(__file__).parent / "sample_documents"
    invoice_file = sample_dir / "sample_invoice.txt"
    resume_file = sample_dir / "sample_resume.txt"

    if invoice_file.exists():
        print(f"\n>>> Running Demo 1: Unstructured Invoice Parsing ({invoice_file.name}) <<<")
        parse_document(invoice_file.read_text(encoding="utf-8"), doc_type="Invoice")

    if resume_file.exists():
        print(f"\n>>> Running Demo 2: Unstructured Resume Parsing ({resume_file.name}) <<<")
        parse_document(resume_file.read_text(encoding="utf-8"), doc_type="Resume")


def main():
    parser = argparse.ArgumentParser(
        description="Extract structured, Pydantic-validated JSON from unstructured invoices or resumes using Google Gemini API."
    )
    parser.add_argument(
        "--type",
        choices=["invoice", "resume", "Invoice", "Resume"],
        help="Type of document to parse: 'invoice' or 'resume'."
    )
    parser.add_argument(
        "--file",
        type=str,
        help="Path to the text file containing the unstructured document."
    )
    parser.add_argument(
        "--output",
        type=str,
        default=None,
        help="Optional path to save the validated JSON output."
    )
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Run built-in demo with sample invoice and sample resume documents."
    )

    args = parser.parse_args()

    if args.demo:
        run_demo()
        return

    if not args.type or not args.file:
        print("Error: Both --type and --file are required unless running with --demo.")
        print("\nExamples:")
        print("  python task1_json_extractor/extractor.py --demo")
        print("  python task1_json_extractor/extractor.py --type invoice --file task1_json_extractor/sample_documents/sample_invoice.txt")
        print("  python task1_json_extractor/extractor.py --type resume --file task1_json_extractor/sample_documents/sample_resume.txt")
        sys.exit(1)

    file_path = Path(args.file)
    if not file_path.is_file():
        print(f"Error: File not found: {file_path}")
        sys.exit(1)

    text = file_path.read_text(encoding="utf-8")
    parse_document(text=text, doc_type=args.type, output_path=args.output)


if __name__ == "__main__":
    main()
