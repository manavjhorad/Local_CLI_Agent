# AI CLI Tool v2 — Ollama Edition

A command-line AI assistant powered by a local Ollama model with three modes and conversation memory.

## Modes

- **Summarizer** — Paste any text and get a three-bullet summary.
- **Chatbot** — Interactive Q&A with conversation memory.
- **Tagger** — Auto-generate content tags.

## Setup

### 1. Start Ollama and download a model

Install Ollama from [ollama.com](https://ollama.com), then run:

```bash
ollama pull llama3.2
ollama serve
```

The app uses `llama3.2` by default. No API key, `.env` file, or Python package installation is required.

### 2. Run

```bash
python3 main.py
```

## Direct mode launch

```bash
python3 main.py --mode summarize
python3 main.py --mode chat
python3 main.py --mode tag
```

## Persistent chatbot memory

Chatbot memories are stored locally in `.ai_cli_memory.json` and are loaded in
future sessions. This file is excluded from Git and is created with private
file permissions. In chatbot mode, use:

```text
--remember My preferred programming language is Python
--memory
--edit-memory 1 My preferred programming language is JavaScript
--forget 1
--clear-memory
```

## Requirements

- Python 3.10+
- Ollama running locally
- A downloaded Ollama model (default: `llama3.2`)
