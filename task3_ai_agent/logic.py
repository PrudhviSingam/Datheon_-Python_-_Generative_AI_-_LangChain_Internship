import ast
import operator
import json
import re
from pathlib import Path

ROOT = (Path(__file__).parent / 'workspace').resolve()
OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos
}


def calculate(expr: str):
    """Safely evaluates bounded arithmetic expressions using AST parsing."""
    if len(expr) > 180:
        raise ValueError('Expression too long')

    def ev(n, d=0):
        if d > 20:
            raise ValueError('Expression too complex')
        if isinstance(n, ast.Expression):
            return ev(n.body, d + 1)
        if isinstance(n, ast.Constant) and type(n.value) in (int, float):
            return n.value
        if isinstance(n, ast.BinOp) and type(n.op) in OPS:
            a, b = ev(n.left, d + 1), ev(n.right, d + 1)
            if isinstance(n.op, ast.Pow) and abs(b) > 8:
                raise ValueError('Exponent too large')
            r = OPS[type(n.op)](a, b)
            if abs(r) > 10**12:
                raise ValueError('Result limit exceeded')
            return r
        if isinstance(n, ast.UnaryOp) and type(n.op) in OPS:
            return OPS[type(n.op)](ev(n.operand, d + 1))
        raise ValueError('Unsupported expression')

    return ev(ast.parse(expr, mode='eval'))


def read_file(name: str) -> str:
    """Reads a file strictly bounded inside the task3 workspace."""
    p = (ROOT / name).resolve()
    if ROOT not in p.parents or not p.is_file():
        raise ValueError(f"File '{name}' must exist inside task3_ai_agent/workspace")
    return p.read_text(encoding='utf-8')[:10000]


def search(q: str) -> str:
    """Runs a DuckDuckGo search query."""
    from ddgs import DDGS

    results = DDGS().text(q, max_results=5)
    formatted = '\n'.join(
        f"{r.get('title','')} — {r.get('body','')} ({r.get('href','')})"
        for r in results
    )
    return formatted or 'No results found'


def run(query: str):
    """
    Agent planner:
    1. Selects the most appropriate tool (calculator, read_file, web_search, direct).
    2. Executes the bounded tool to gather real observations.
    3. Synthesizes a grounded final answer using the observation.
    """
    from common import ask

    if not query or not query.strip():
        raise ValueError('Enter a valid request')

    prompt = (
        "You are an AI Agent with access to specific bounded tools.\n"
        "Select exactly ONE tool and respond with valid JSON ONLY (keys: 'tool', 'input').\n\n"
        "Available Tools:\n"
        "1. calculator: Arithmetic evaluation only (e.g. input: '(45 * 12) / 3 + 10').\n"
        "2. read_file: Read a text file strictly inside the workspace (e.g. input: 'notes.txt').\n"
        "3. web_search: Search current web information (e.g. input: 'latest Gemini updates').\n"
        "4. direct: Answer general conversational questions without external tools (e.g. input: 'direct response').\n\n"
        f"USER REQUEST: {query.strip()}\n"
        "JSON RESPONSE:"
    )

    raw = ask(prompt).strip()

    # Clean markdown code blocks if returned
    cleaned = raw
    if "```" in cleaned:
        cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned, flags=re.IGNORECASE)
        cleaned = re.sub(r"\s*```$", "", cleaned)
        cleaned = cleaned.strip()

    try:
        plan = json.loads(cleaned)
    except json.JSONDecodeError:
        match = re.search(r"(\{.*\})", cleaned, re.DOTALL)
        if match:
            plan = json.loads(match.group(1))
        else:
            raise ValueError(f"Could not parse agent decision JSON:\n{raw}")

    tool = plan.get('tool', '').strip().lower()
    value = str(plan.get('input', '')).strip()

    if tool == 'direct':
        return value, [{'tool': 'direct', 'observation': 'Answered directly without external tool'}]

    if tool == 'calculator':
        obs = str(calculate(value))
        final = f"Calculated result: {obs}"
        return final, [{'tool': tool, 'input': value, 'observation': obs}]
    elif tool == 'read_file':
        obs = read_file(value)
    elif tool == 'web_search':
        obs = search(value)
    else:
        raise ValueError(f"Unknown tool '{tool}' chosen by agent")

    final = ask(
        f"Answer the user query based directly on the gathered tool observation.\n"
        f"USER REQUEST: {query}\n"
        f"TOOL USED: {tool} with input '{value}'\n"
        f"OBSERVATION: {obs}\n"
        f"FINAL ANSWER:"
    )

    return final, [{'tool': tool, 'input': value, 'observation': obs[:2500]}]
