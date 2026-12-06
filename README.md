# Grok API Starter Kit

A small, dependency-light Python starter kit for building with the Grok API
(xAI). It talks to the OpenAI-compatible endpoint at `https://api.x.ai/v1`
using only the Python standard library — no SDK install required.

## Features

- **Chat completions** from the command line, with optional streaming output
- **Image generation** via `grok-imagine-image`, saved straight to disk
- **Zero third-party dependencies** (Python 3.9+ standard library only)
- Simple `.env`-style configuration, sensible defaults, clear error messages

## Quick start

1. Get an API key from the [xAI Console](https://console.x.ai) and add credits.
2. Copy the example config and add your key:

   ```bash
   cp .env.example .env
   # edit .env and set XAI_API_KEY=xai-...
   ```

3. Chat with Grok:

   ```bash
   python grok_cli.py chat "Explain quantum tunneling in one paragraph"
   python grok_cli.py chat --stream "Write a haiku about the ocean"
   python grok_cli.py chat --model grok-4.3 "Draft a product description for a leather jacket"
   ```

4. Generate an image:

   ```bash
   python grok_cli.py image "a red door with a christmas wreath, photorealistic" --out door.png
   ```

## Examples

See the [`examples/`](examples/) folder:

- `examples/chat_basic.py` — minimal chat request
- `examples/chat_stream.py` — streaming tokens as they arrive
- `examples/analyze_text.py` — summarize / rewrite helper for long text

## Configuration

| Variable       | Default                 | Description                     |
| -------------- | ----------------------- | ------------------------------- |
| `XAI_API_KEY`  | *(required)*            | Your xAI API key                |
| `XAI_BASE_URL` | `https://api.x.ai/v1`   | API base URL                    |
| `XAI_MODEL`    | `grok-4.3`              | Default chat model              |

## Notes

- API usage is billed per token from your prepaid credits; a key with no
  credits behind it will receive `402 payment_required` errors.
- This project is an unofficial starter kit and is not affiliated with xAI.

## License

MIT
