#!/usr/bin/env python3
"""Minimal terminal chatbot for any OpenAI-compatible LLM API.

Works with OpenAI, Groq, or a local server (e.g. Ollama's OpenAI-compatible
endpoint) — just point BASE_URL / MODEL / API_KEY at your provider. Keeps the
conversation history so the model has context.

Setup:
    cp .env.example .env      # then fill in your values
    pip install -r requirements.txt
    python chatbot.py
"""
import os
import sys

import requests

BASE_URL = os.getenv("LLM_BASE_URL", "https://api.openai.com/v1")
MODEL = os.getenv("LLM_MODEL", "gpt-4o-mini")
API_KEY = os.getenv("LLM_API_KEY", "")

SYSTEM_PROMPT = "You are a concise, helpful assistant."


def load_dotenv():
    """Tiny .env loader so we avoid an extra dependency."""
    if os.path.exists(".env"):
        for line in open(".env"):
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                key, value = line.split("=", 1)
                os.environ.setdefault(key.strip(), value.strip())


def chat(messages):
    response = requests.post(
        f"{BASE_URL}/chat/completions",
        headers={"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"},
        json={"model": MODEL, "messages": messages},
        timeout=60,
    )
    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"]


def main():
    load_dotenv()
    global BASE_URL, MODEL, API_KEY
    BASE_URL = os.getenv("LLM_BASE_URL", BASE_URL)
    MODEL = os.getenv("LLM_MODEL", MODEL)
    API_KEY = os.getenv("LLM_API_KEY", API_KEY)

    if not API_KEY:
        print("Set LLM_API_KEY (see .env.example).")
        sys.exit(1)

    print(f"Chatbot ready (model: {MODEL}). Type 'exit' to quit.\n")
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    while True:
        try:
            user = input("you > ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if user.lower() in {"exit", "quit"}:
            break
        if not user:
            continue
        messages.append({"role": "user", "content": user})
        try:
            reply = chat(messages)
        except requests.RequestException as exc:
            print(f"[error] {exc}")
            continue
        messages.append({"role": "assistant", "content": reply})
        print(f"bot > {reply}\n")


if __name__ == "__main__":
    main()
