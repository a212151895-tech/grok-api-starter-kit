"""Streaming chat example — tokens are printed as they arrive."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from grok_cli import chat_stream, config  # noqa: E402

if __name__ == "__main__":
    api_key, base, model = config()
    chat_stream(api_key, base, model, "Tell me a very short story about a cat who learns to swim.")
