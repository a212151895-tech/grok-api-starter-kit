#!/usr/bin/env python3
"""Grok API starter CLI — chat and image generation with zero dependencies.

Usage:
    python grok_cli.py chat "your prompt" [--stream] [--model MODEL]
    python grok_cli.py image "your prompt" [--out FILE]

Configuration comes from environment variables or a local .env file:
    XAI_API_KEY   (required)
    XAI_BASE_URL  (default https://api.x.ai/v1)
    XAI_MODEL     (default grok-4.3)
"""

import argparse
import base64
import json
import os
import sys
import urllib.error
import urllib.request


def load_env(path=".env"):
    """Load KEY=VALUE pairs from a .env file into os.environ (if unset)."""
    if not os.path.exists(path):
        return
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, _, value = line.partition("=")
            os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def config():
    load_env()
    api_key = os.environ.get("XAI_API_KEY", "")
    if not api_key:
        sys.exit("Error: XAI_API_KEY is not set. Copy .env.example to .env and add your key.")
    base = os.environ.get("XAI_BASE_URL", "https://api.x.ai/v1").rstrip("/")
    model = os.environ.get("XAI_MODEL", "grok-4.3")
    return api_key, base, model


def post_json(url, api_key, payload):
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    return urllib.request.urlopen(req)


def chat_once(api_key, base, model, prompt):
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt},
        ],
    }
    with post_json(f"{base}/chat/completions", api_key, payload) as resp:
        data = json.load(resp)
    return data["choices"][0]["message"]["content"]


def chat_stream(api_key, base, model, prompt):
    payload = {
        "model": model,
        "stream": True,
        "messages": [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt},
        ],
    }
    with post_json(f"{base}/chat/completions", api_key, payload) as resp:
        for raw in resp:
            line = raw.decode("utf-8").strip()
            if not line.startswith("data:"):
                continue
            chunk = line[len("data:"):].strip()
            if chunk == "[DONE]":
                break
            delta = json.loads(chunk)["choices"][0].get("delta", {})
            text = delta.get("content") or ""
            sys.stdout.write(text)
            sys.stdout.flush()
    print()


def generate_image(api_key, base, prompt, out_path):
    payload = {"model": "grok-imagine-image", "prompt": prompt}
    with post_json(f"{base}/images/generations", api_key, payload) as resp:
        data = json.load(resp)
    item = data["data"][0]
    if item.get("b64_json"):
        raw = base64.b64decode(item["b64_json"])
    else:  # fall back to downloading the returned URL
        with urllib.request.urlopen(item["url"]) as resp:
            raw = resp.read()
    with open(out_path, "wb") as fh:
        fh.write(raw)
    return out_path


def main(argv=None):
    parser = argparse.ArgumentParser(description="Grok API starter CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    p_chat = sub.add_parser("chat", help="Send a chat prompt")
    p_chat.add_argument("prompt")
    p_chat.add_argument("--model", default=None)
    p_chat.add_argument("--stream", action="store_true")

    p_img = sub.add_parser("image", help="Generate an image")
    p_img.add_argument("prompt")
    p_img.add_argument("--out", default="output.png")

    args = parser.parse_args(argv)
    api_key, base, default_model = config()
    try:
        if args.command == "chat":
            model = args.model or default_model
            if args.stream:
                chat_stream(api_key, base, model, args.prompt)
            else:
                print(chat_once(api_key, base, model, args.prompt))
        elif args.command == "image":
            path = generate_image(api_key, base, args.prompt, args.out)
            print(f"Saved image to {path}")
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", "replace")
        sys.exit(f"API error {exc.code}: {body}")
    except urllib.error.URLError as exc:
        sys.exit(f"Network error: {exc.reason}")


if __name__ == "__main__":
    main()
