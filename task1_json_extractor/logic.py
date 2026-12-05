"""
Core business logic for Task 1: Prompt building, Gemini invocation, and Pydantic validation.
"""
import json
import re
from pydantic import ValidationError
from common import ask
from .schemas import Invoice, Resume
from .prompts import build_extraction_prompt


def extract(text: str, kind: str) -> dict:
    """
    Extracts structured data from unstructured text using parameterized prompts,
    few-shot examples, and Pydantic schema validation.

    Args:
        text: Raw unstructured document text.
        kind: Document type, either 'Invoice' or 'Resume'.

    Returns:
        Validated dictionary conforming to the Pydantic schema.

    Raises:
        ValueError: If input is invalid, JSON is malformed, or Pydantic validation fails.
    """
    if not text or not text.strip():
        raise ValueError("Source text cannot be empty.")

    kind_normalized = kind.strip().capitalize()
    if kind_normalized not in ("Invoice", "Resume"):
        raise ValueError(f"Unsupported document kind '{kind}'. Must be 'Invoice' or 'Resume'.")

    schema_class = Invoice if kind_normalized == "Invoice" else Resume
    schema_dict = schema_class.model_json_schema()

    # Build parameterized prompt with few-shot example
    prompt = build_extraction_prompt(
        kind=kind_normalized,
        text=text,
        schema_dict=schema_dict
    )

    # Call LLM
    raw_response = ask(prompt).strip()

    # Clean LLM response: strip markdown fences (```json ... ```) if present
    cleaned_json = raw_response
    if cleaned_json.startswith("```"):
        cleaned_json = re.sub(r"^```(?:json)?\s*", "", cleaned_json, flags=re.IGNORECASE)
        cleaned_json = re.sub(r"\s*```$", "", cleaned_json)
        cleaned_json = cleaned_json.strip()

    # Parse JSON
    try:
        parsed_data = json.loads(cleaned_json)
    except json.JSONDecodeError as err:
        # Fallback: try finding first '{' and last '}'
        match = re.search(r"(\{.*\})", cleaned_json, re.DOTALL)
        if match:
            try:
                parsed_data = json.loads(match.group(1))
            except json.JSONDecodeError:
                raise ValueError(f"LLM did not return valid JSON: {err}\nRaw output:\n{raw_response}")
        else:
            raise ValueError(f"LLM did not return valid JSON: {err}\nRaw output:\n{raw_response}")

    # Enforce Pydantic schema validation
    try:
        validated_model = schema_class.model_validate(parsed_data)
        return validated_model.model_dump(mode="json")
    except ValidationError as err:
        raise ValueError(f"Pydantic Schema Validation Failed:\n{err}")
