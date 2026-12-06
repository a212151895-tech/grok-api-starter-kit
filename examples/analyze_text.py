"""Summarize or rewrite a text file with Grok.

Usage:
    python examples/analyze_text.py notes.txt --task summarize
    python examples/analyze_text.py notes.txt --task rewrite
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from grok_cli import chat_once, config  # noqa: E402

TASKS = {
    "summarize": "Summarize the following text in at most five bullet points:\n\n",
    "rewrite": "Rewrite the following text to be clearer and more concise, keeping all facts:\n\n",
}

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("file")
    parser.add_argument("--task", choices=TASKS, default="summarize")
    args = parser.parse_args()

    with open(args.file, encoding="utf-8") as fh:
        text = fh.read()

    api_key, base, model = config()
    print(chat_once(api_key, base, model, TASKS[args.task] + text))
