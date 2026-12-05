import os
import sys
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from common import client

c = client()
print("Listing all available models for this API key:")
try:
    for m in c.models.list():
        name = getattr(m, 'name', '') or str(m)
        supported = getattr(m, 'supported_actions', []) or getattr(m, 'supported_generation_methods', [])
        print(f"Model: {name} | Actions: {supported}")
except Exception as e:
    print(f"Error listing models: {e}")
