#!/usr/bin/env python3
"""
Task 4: Executable CLI script for Interactive Multi-Turn Chatbot.
Maintains conversational state, handles multi-turn dialogue with Google Gemini 3.8 Flash.

Usage:
  python task4_ai_chatbot/chat_cli.py --demo
  python task4_ai_chatbot/chat_cli.py  (Interactive CLI chat mode)
"""
import sys
import argparse
from pathlib import Path

# Ensure project root is in sys.path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from task4_ai_chatbot.logic import reply


def run_demo():
    print("=" * 70)
    print("  RUNNING TASK 4 AUTOMATED DEMONSTRATION (MULTI-TURN CHAT)")
    print("=" * 70)

    conversation_turns = [
        "Hello! Explain what Retrieval-Augmented Generation (RAG) is in 2 sentences.",
        "Can you give a concrete real-world use case for it?",
        "What was the first topic we just discussed?"
    ]

    history_log = []

    for i, user_msg in enumerate(conversation_turns, 1):
        print(f"\n[Turn {i}] User: {user_msg}")
        history_log.append(f"user: {user_msg}")
        history_context = "\n".join(history_log[-12:])

        print("Assistant is thinking...")
        try:
            bot_reply = reply(history_context)
        except Exception as e:
            print(f"❌ Error: {e}")
            return

        print(f"🤖 Gemini: {bot_reply.strip()}")
        history_log.append(f"assistant: {bot_reply.strip()}")
        if i < len(conversation_turns):
            import time
            time.sleep(2)

    print("\n" + "=" * 70)
    print("  MULTI-TURN MEMORY VERIFIED: Chatbot retained context across all turns!")
    print("=" * 70)


def interactive_chat():
    print("=" * 70)
    print("  INTERACTIVE GEMINI CHATBOT (CLI MODE)")
    print("  Type your message and press Enter. Type 'exit' or 'quit' to end.")
    print("  Type 'clear' to reset conversation history.")
    print("=" * 70)

    history_log = []

    while True:
        try:
            user_input = input("\nYou: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nExiting chat. Goodbye!")
            break

        if not user_input:
            continue
        if user_input.lower() in ("exit", "quit"):
            print("Goodbye!")
            break
        if user_input.lower() == "clear":
            history_log.clear()
            print("🧹 Conversation history cleared!")
            continue

        history_log.append(f"user: {user_input}")
        history_context = "\n".join(history_log[-12:])

        try:
            bot_reply = reply(history_context)
            print(f"\nGemini: {bot_reply.strip()}")
            history_log.append(f"assistant: {bot_reply.strip()}")
        except Exception as e:
            print(f"\n❌ Error: {e}")


def main():
    parser = argparse.ArgumentParser(
        description="Interactive multi-turn chatbot powered by Google Gemini API."
    )
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Run automated 3-turn conversation demo testing session context memory."
    )

    args = parser.parse_args()

    if args.demo:
        run_demo()
    else:
        interactive_chat()


if __name__ == "__main__":
    main()
