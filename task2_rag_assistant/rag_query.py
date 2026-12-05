#!/usr/bin/env python3
"""
Task 2: Executable CLI script for Document Q&A (RAG Assistant).
Performs document ingestion (PDF/TXT), chunking, vector retrieval, and grounded Gemini Q&A.

Usage:
  python task2_rag_assistant/rag_query.py --demo
  python task2_rag_assistant/rag_query.py --query "What is Retrieval-augmented generation?"
  python task2_rag_assistant/rag_query.py --file my_doc.pdf --query "What are the main findings?"
"""
import sys
import argparse
from pathlib import Path

# Ensure project root is in sys.path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from task2_rag_assistant.logic import answer, DEFAULT


class MockUpload:
    """Wraps a local file path to match Streamlit's UploadedFile interface."""
    def __init__(self, file_path: Path):
        self.name = file_path.name
        self._path = file_path

    def getvalue(self) -> bytes:
        return self._path.read_bytes()


def query_rag(question: str, file_path: str = None):
    print("\n" + "=" * 70)
    print("  TASK 2: DOCUMENT Q&A (RAG ASSISTANT)")
    print("=" * 70)
    print(f"Question : {question}")

    upload_obj = None
    if file_path:
        p = Path(file_path)
        if not p.is_file():
            print(f"❌ Error: File not found: {p}")
            sys.exit(1)
        print(f"Document : {p.name} ({p.stat().st_size} bytes)")
        upload_obj = MockUpload(p)
    else:
        print(f"Document : Default Knowledge Base ({DEFAULT.name})")

    print("\n[1/3] Ingesting document & generating text chunks...")
    print("[2/3] Computing TF-IDF vector embeddings & cosine similarity ranking...")
    print("[3/3] Prompting Gemini 3.8 Flash with grounded context passages...\n")

    try:
        response, sources = answer(question=question, upload=upload_obj)
    except Exception as e:
        print(f"❌ RAG Error: {e}")
        sys.exit(1)

    print("--- 🤖 GEMINI ANSWER ---")
    print(response.strip())
    print("\n--- 📚 RETRIEVED SOURCE PASSAGES (GROUNDING) ---")
    for i, s in enumerate(sources, 1):
        print(f"[{i}] {s}")
    print("=" * 70)


def run_demo():
    print("=" * 70)
    print("  RUNNING TASK 2 AUTOMATED DEMONSTRATION")
    print("=" * 70)

    demo_questions = [
        "What are the four tasks in the internship?",
        "How does Retrieval-Augmented Generation work according to the document?",
        "What should a good document Q&A system do when an answer is not present?"
    ]

    for i, q in enumerate(demo_questions, 1):
        query_rag(question=q)
        if i < len(demo_questions):
            print("\nPausing 3s between demo queries to respect Free Tier API quotas...")
            import time
            time.sleep(3)


def main():
    parser = argparse.ArgumentParser(
        description="Ask questions grounded in documents (PDF/TXT) using RAG + Google Gemini."
    )
    parser.add_argument(
        "--query",
        type=str,
        help="Question to ask the document."
    )
    parser.add_argument(
        "--file",
        type=str,
        default=None,
        help="Optional path to a .pdf or .txt file. If omitted, uses default sample knowledge."
    )
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Run built-in demo with sample questions against the internal knowledge base."
    )

    args = parser.parse_args()

    if args.demo:
        run_demo()
        return

    if not args.query:
        print("Error: --query is required unless running with --demo.")
        print("\nExamples:")
        print("  python task2_rag_assistant/rag_query.py --demo")
        print("  python task2_rag_assistant/rag_query.py --query \"What are the four tasks?\"")
        print("  python task2_rag_assistant/rag_query.py --file sample.pdf --query \"Summarize Section 2\"")
        sys.exit(1)

    query_rag(question=args.query, file_path=args.file)


if __name__ == "__main__":
    main()
