from ai_client import call_ollama, get_history_summary

SYSTEM_PROMPT = (
    "You are a precise text summarizer. "
    "When given any text, always respond with EXACTLY 3 bullet points using the \u2022 character. "
    "Each bullet point should capture a key idea. Be concise and clear."
)


def _collect_input():
    print("\n  Paste your text below.")
    print("  When done, type  --submit  on a new line and press Enter.")
    print("  To cancel, type  --cancel  on a new line.\n")

    lines = []
    while True:
        try:
            line = input()
        except (EOFError, KeyboardInterrupt):
            return None
        if line.strip() == "--submit":
            break
        if line.strip() == "--cancel":
            return None
        lines.append(line)

    text = "\n".join(lines).strip()
    return text if text else None


def run_summarizer():
    print("\n" + "=" * 60)
    print("  MODE: Text Summarizer")
    print("  Powered by local Ollama")
    print("=" * 60)

    while True:
        text = _collect_input()

        if text is None:
            print("\n  Cancelled. Returning to menu...\n")
            break

        print("\n  AI is thinking...\n")

        try:
            summary = call_ollama(text, system_prompt=SYSTEM_PROMPT)
            print("  Summary:")
            print("-" * 60)
            for line in summary.strip().split("\n"):
                print(f"  {line}")
            print("-" * 60)
            print(f"\n  [{get_history_summary()}]")
        except RuntimeError as e:
            print(f"\n  [ERROR] Could not get summary: {e}\n")

        print("\n" + "-" * 60)
        print("  What would you like to do next?")
        print("  [1] Summarize another text")
        print("  [2] Switch to a different mode")
        print("  [3] Return to main menu")
        print("-" * 60)
        choice = input("  Enter choice (1/2/3): ").strip()

        if choice == "1":
            continue
        else:
            break
