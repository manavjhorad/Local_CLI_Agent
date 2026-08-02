"""Local persistent memory for the chatbot.
The stoe is intentionally simple JSON so the user can also inspect it outside
the app."""

import json
import os
from datetime import datetime, timezone
from pathlib import Path


MEMORY_FILE = Path(__file__).with_name(".ai_cli_memory.json")


def _load():
    if not MEMORY_FILE.exists():
        return []
    try:
        data = json.loads(MEMORY_FILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise RuntimeError(f"Could not read persistent memory: {error}") from error

    if not isinstance(data, list):
        raise RuntimeError("Persistent memory has an invalid format.")
    return [item for item in data if isinstance(item, dict) and isinstance(item.get("text"), str)]


def _save(items):
    temporary_file = MEMORY_FILE.with_suffix(".tmp")
    try:
        temporary_file.write_text(json.dumps(items, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        os.replace(temporary_file, MEMORY_FILE)
        os.chmod(MEMORY_FILE, 0o600)
    except OSError as error:
        raise RuntimeError(f"Could not save persistent memory: {error}") from error


def list_memories():
    return _load()


def remember(text):
    text = text.strip()
    if not text:
        raise ValueError("Memory cannot be empty.")

    items = _load()
    items.append({
        "text": text,
        "created_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    })
    _save(items)
    return len(items)


def edit_memory(number, text):
    items = _load()
    index = number - 1
    text = text.strip()
    if not 0 <= index < len(items):
        raise ValueError(f"No memory found with number {number}.")
    if not text:
        raise ValueError("Memory cannot be empty.")

    items[index]["text"] = text
    items[index]["updated_at"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    _save(items)


def forget_memory(number):
    items = _load()
    index = number - 1
    if not 0 <= index < len(items):
        raise ValueError(f"No memory found with number {number}.")
    removed = items.pop(index)
    _save(items)
    return removed["text"]


def clear_persistent_memory():
    _save([])


def get_memory_context():
    items = _load()
    if not items:
        return ""
    memory_lines = "\n".join(f"- {item['text']}" for item in items)
    return (
        "\n\nPersistent user memory (use this only when relevant; do not claim "
        "to know anything beyond these notes):\n"
        f"{memory_lines}"
    )
