#!/usr/bin/env python3
"""
Task 3: Executable CLI script for Bounded Multi-Tool AI Agent.
Demonstrates LLM tool-calling with:
- Safe AST Calculator
- Workspace-Bounded File Reader
- DuckDuckGo Web Search

Usage:
  python task3_ai_agent/agent_runner.py --demo
  python task3_ai_agent/agent_runner.py --request "Calculate (45 * 12) / 3 + 25"
  python task3_ai_agent/agent_runner.py --request "Read notes.txt"
  python task3_ai_agent/agent_runner.py --request "Search latest news on Gemini AI"
"""
import sys
import argparse
from pathlib import Path

# Ensure project root is in sys.path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from task3_ai_agent.logic import run


def execute_agent(query: str):
    print("\n" + "=" * 70)
    print("  TASK 3: MULTI-TOOL AI AGENT")
    print("=" * 70)
    print(f"User Request: {query}")

    print("\n[Thinking] Agent planning and executing bounded tools...")

    try:
        answer, trace = run(query)
    except Exception as e:
        print(f"❌ Agent Error: {e}")
        return

    print("--- 🛠️ TOOL EXECUTION TRACE ---")
    for step in trace:
        print(f"Tool Selected : {step.get('tool')}")
        if 'input' in step:
            print(f"Tool Argument : {step.get('input')}")
        print(f"Observation   : {step.get('observation')}")

    print("\n--- 🤖 AGENT FINAL ANSWER ---")
    print(answer.strip())
    print("=" * 70)


def run_demo():
    print("=" * 70)
    print("  RUNNING TASK 3 AUTOMATED DEMONSTRATION")
    print("=" * 70)

    demo_requests = [
        "Calculate (45 * 12) / 3 + 25",
        "Read notes.txt",
        "Search current Python latest release"
    ]

    for i, req in enumerate(demo_requests, 1):
        execute_agent(req)
        if i < len(demo_requests):
            print("\nPausing 3s between demo queries to respect Free Tier API quotas...")
            import time
            time.sleep(3)


def main():
    parser = argparse.ArgumentParser(
        description="Run bounded multi-tool AI agent with Calculator, File Reader, and Web Search."
    )
    parser.add_argument(
        "--request",
        type=str,
        help="Request or prompt for the agent to solve using its tools."
    )
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Run built-in demo executing all 3 tools (calculator, file reader, web search)."
    )

    args = parser.parse_args()

    if args.demo:
        run_demo()
        return

    if not args.request:
        print("Error: --request is required unless running with --demo.")
        print("\nExamples:")
        print("  python task3_ai_agent/agent_runner.py --demo")
        print("  python task3_ai_agent/agent_runner.py --request \"Calculate (120 / 4) * 5\"")
        print("  python task3_ai_agent/agent_runner.py --request \"Read notes.txt\"")
        sys.exit(1)

    execute_agent(args.request)


if __name__ == "__main__":
    main()
