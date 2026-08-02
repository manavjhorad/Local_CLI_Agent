from ai_client import call_ollama, get_history_summary

SYSTEM_PROMPT = (
    "You are a content categorization expert. "
    "When given any text, respond with ONLY a comma-separated list of relevant tags. "
    "Generate between 3 and 8 tags. Tags should be lowercase, single or double words. "
    "Example output: technology, machine learning, python, data science, automation"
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


def run_tagger():
    print("\n" + "=" * 60)
    print("  MODE: Smart Content Tagger")
    print("  Powered by local Ollama")
    print("=" * 60)

    while True:
        text = _collect_input()

        if text is None:
            print("\n  Cancelled. Returning to menu...\n")
            break

        print("\n  AI is thinking...\n")

        try:
            tags_raw = call_ollama(text, system_prompt=SYSTEM_PROMPT)
            tags = [t.strip() for t in tags_raw.split(",") if t.strip()]

            print("\n  Tags:")
            print("-" * 60)
            for tag in tags:
                print(f"  \U0001f3f7  {tag}")
            print("-" * 60)
            print(f"\n  [{get_history_summary()}]")
        except RuntimeError as e:
            print(f"\n  [ERROR] Could not get tags: {e}\n")

        print("\n" + "-" * 60)
        print("  What would you like to do next?")
        print("  [1] Tag another text")
        print("  [2] Switch to a different mode")
        print("  [3] Return to main menu")
        print("-" * 60)
        choice = input("  Enter choice (1/2/3): ").strip()

        if choice == "1":
            continue
        else:
            break
