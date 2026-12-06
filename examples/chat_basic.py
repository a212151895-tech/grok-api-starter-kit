"""Minimal Grok chat request — the smallest useful example."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from grok_cli import chat_once, config  # noqa: E402

if __name__ == "__main__":
    api_key, base, model = config()
    answer = chat_once(api_key, base, model, "Give me three tips for writing better product titles.")
    print(answer)
