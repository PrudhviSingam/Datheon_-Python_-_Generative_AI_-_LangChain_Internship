import os
import time
import re
from dotenv import load_dotenv
from google import genai

load_dotenv(override=True)

_client_instance = None


def client():
    global _client_instance
    if _client_instance is None:
        key = os.getenv('GEMINI_API_KEY')
        if not key:
            raise RuntimeError(
                'Missing GEMINI_API_KEY. Copy .env.example to .env and add your key, '
                'or configure Streamlit Cloud Secrets.'
            )
        key = key.strip().strip('"\'')
        # Configure client with 30-second timeout (30,000 ms) to prevent socket hangs
        _client_instance = genai.Client(
            api_key=key,
            http_options={"timeout": 30000}
        )
    return _client_instance


def model():
    load_dotenv(override=True)
    return os.getenv('GEMINI_MODEL', 'gemini-flash-latest')


def ask(prompt: str, max_retries: int = 4) -> str:
    """
    Sends prompt to Gemini API with automatic handling for:
    - Multi-model fallback if daily quota is reached on one model
    - 30s connection timeout (prevents infinite hanging)
    - 429 Rate Limits (reads exact retryDelay and waits)
    - 503 High Demand / Server Spikes (exponential backoff)
    - WinError 10054 / Stale socket drops (re-establishing fresh TLS client)
    """
    global _client_instance
    load_dotenv(override=True)

    primary_model = model()
    # Verified active models supporting generateContent from check_models.py
    available_pool = [
        "gemini-flash-latest",
        "gemini-3.7-flash",
        "gemini-3.5-flash",
        "gemini-flash-lite-latest",
        "gemini-2.5-flash-lite",
        "gemini-3.8-flash"
    ]
    candidate_models = [primary_model]
    for alt in available_pool:
        if alt not in candidate_models:
            candidate_models.append(alt)

    last_error = None

    for target_model in candidate_models:
        for attempt in range(1, max_retries + 1):
            try:
                print(f"[Gemini API] Contacting {target_model}...", end="", flush=True)
                c = client()
                response = c.models.generate_content(model=target_model, contents=prompt)
                print(" Done.", flush=True)
                return response.text or ''
            except Exception as err:
                print(" Failed.", flush=True)
                last_error = err
                err_str = str(err)

                # Check for 404 (Model deprecated or not available)
                if "404" in err_str or "NOT_FOUND" in err_str:
                    print(f"⚠️ Model '{target_model}' not found or deprecated. Trying next model...")
                    break

                # Check for 429 Rate Limit
                if "429" in err_str or "RESOURCE_EXHAUSTED" in err_str:
                    wait_time = 12.0  # Default safe RPM delay
                    match = re.search(r"retry in (\d+(?:\.\d+)?)s", err_str, re.IGNORECASE)
                    if not match:
                        match = re.search(r"retryDelay':\s*'(\d+)s'", err_str, re.IGNORECASE)
                    if match:
                        wait_time = float(match.group(1)) + 1.0

                    # If wait_time > 60s, it's a Daily Quota Limit, switch to another model!
                    if wait_time > 60:
                        print(f"⚠️ Daily quota exhausted for '{target_model}'. Switching to next model...")
                        break

                    print(
                        f"⏳ [Rate Limit - 5 RPM] Waiting {wait_time:.1f}s "
                        f"before retry (Attempt {attempt}/{max_retries})..."
                    )
                    time.sleep(wait_time)
                    continue

                # Check for 503 High Demand / Server Overload Spikes
                if "503" in err_str or "UNAVAILABLE" in err_str:
                    wait_time = 3.0 * attempt
                    print(
                        f"⚠️ [Server High Demand - 503] Retrying in {wait_time:.1f}s "
                        f"(Attempt {attempt}/{max_retries})..."
                    )
                    time.sleep(wait_time)
                    continue

                # Check for Timeout or Socket / Connection Drops (WinError 10054)
                _client_instance = None
                if attempt < max_retries:
                    retry_wait = 2.0 * attempt
                    print(f"⚠️ [Connection Reset / Timeout] Reconnecting in {retry_wait:.1f}s...")
                    time.sleep(retry_wait)
                else:
                    break

    if last_error is not None:
        raise last_error
    raise RuntimeError("Failed to connect to Gemini API with any available model.")
