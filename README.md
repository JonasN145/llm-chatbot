# LLM Chatbot (CLI)

A minimal terminal chatbot that talks to any **OpenAI-compatible** LLM API —
OpenAI, Groq, or a local model via Ollama's OpenAI-compatible endpoint. It keeps
the conversation history so the model has context.

## Setup
```bash
pip install -r requirements.txt
cp .env.example .env      # fill in LLM_BASE_URL / LLM_MODEL / LLM_API_KEY
python chatbot.py
```

## Switching providers
Just change the `.env` values — no code edits:

| Provider | LLM_BASE_URL | Example model |
|---|---|---|
| OpenAI | `https://api.openai.com/v1` | `gpt-4o-mini` |
| Groq | `https://api.groq.com/openai/v1` | `llama-3.1-8b-instant` |
| Ollama (local) | `http://localhost:11434/v1` | `llama3` |

## Security
The API key is read from `.env`, which is **git-ignored** — never commit your key.
