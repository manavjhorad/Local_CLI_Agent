import json
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

MODEL_ID = "llama3.2"
OLLAMA_URL = "http://localhost:11434"
_conversation_history = []


def _send_chat_request(messages, temperature):
    payload = json.dumps({
        "model": MODEL_ID,
        "messages": messages,
        "stream": False,
        "options": {"temperature": temperature},
    }).encode("utf-8")
    request = Request(
        f"{OLLAMA_URL}/api/chat",
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urlopen(request, timeout=120) as response:
        return json.loads(response.read().decode("utf-8"))


def call_ollama(user_message, system_prompt=None, temperature=0.7):
    """Send one non-streaming chat request to the locally running Ollama server."""
    messages = []
    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})
    messages.extend(_conversation_history)
    messages.append({"role": "user", "content": user_message})

    try:
        response = _send_chat_request(messages, temperature)
        reply = response["message"]["content"].strip()
        if not reply:
            raise ValueError("Ollama returned an empty response.")
    except URLError as error:
        raise RuntimeError(
            f"Could not reach Ollama at {OLLAMA_URL}. Start it with `ollama serve` "
            f"(or open the Ollama app), then download the model with `ollama pull {MODEL_ID}`. "
            f"Details: {error.reason}"
        ) from error
    except HTTPError as error:
        details = error.read().decode("utf-8", errors="replace")
        raise RuntimeError(
            f"Ollama rejected the request (HTTP {error.code}): {details}. "
            f"Confirm the model is installed with `ollama pull {MODEL_ID}`."
        ) from error
    except (KeyError, ValueError, json.JSONDecodeError) as error:
        raise RuntimeError(f"Unexpected response from Ollama: {error}") from error

    _conversation_history.append({"role": "user", "content": user_message})
    _conversation_history.append({"role": "assistant", "content": reply})
    return reply


def get_history_summary():
    if not _conversation_history:
        return "No history yet."
    return f"{len(_conversation_history) // 2} exchange(s) in memory this session."


def clear_history():
    _conversation_history.clear()
