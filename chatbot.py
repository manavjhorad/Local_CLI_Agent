from ai_client import call_ollama, get_history_summary, clear_history
from memory_store import (
    clear_persistent_memory,
    edit_memory,
    forget_memory,
    get_memory_context,
    list_memories,
    remember,
)

SYSTEM_PROMPT = (
    "You are a helpful, friendly AI assistant. "
    "Answer questions clearly and concisely. "
    "Remember the conversation history and refer back to it when relevant."
)


def run_chatbot():
    print("\n" + "=" * 60)
    print("  MODE: Interactive Chatbot")
    print("  Type  --quit  to return to main menu")
    print("  Type  --clear  to clear conversation memory")
    print("  Type  --history  to see memory status")
    print("  Type  --remember <fact>  to save a fact across sessions")
    print("  Type  --memory  to view saved facts")
    print("  Type  --edit-memory <number> <new fact>  to edit a fact")
    print("  Type  --forget <number>  to remove a fact")
    print("  Type  --clear-memory  to remove all saved facts")
    print("=" * 60 + "\n")

    while True:
        try:
            user_input = input("  You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n  Returning to menu...\n")
            break

        if not user_input:
            continue

        if user_input.lower() == "--quit":
            print("\n  Returning to main menu...\n")
            break

        if user_input.lower() == "--clear":
            clear_history()
            print("\n  Memory cleared. Starting fresh.\n")
            continue

        if user_input.lower() == "--history":
            print(f"\n  [{get_history_summary()}]\n")
            continue

        if user_input.lower().startswith("--remember"):
            try:
                text = user_input[len("--remember"):].strip()
                number = remember(text)
                print(f"\n  Saved as persistent memory #{number}.\n")
            except (RuntimeError, ValueError) as error:
                print(f"\n  [ERROR] {error}\n")
            continue

        if user_input.lower() == "--memory":
            try:
                memories = list_memories()
                if memories:
                    print("\n  Persistent memories:")
                    for number, item in enumerate(memories, start=1):
                        print(f"  [{number}] {item['text']}")
                    print()
                else:
                    print("\n  No persistent memories saved yet.\n")
            except RuntimeError as error:
                print(f"\n  [ERROR] {error}\n")
            continue

        if user_input.lower().startswith("--edit-memory"):
            try:
                _, number, text = user_input.split(maxsplit=2)
                edit_memory(int(number), text)
                print(f"\n  Updated persistent memory #{number}.\n")
            except (RuntimeError, ValueError) as error:
                print(f"\n  [ERROR] Use: --edit-memory <number> <new fact>. {error}\n")
            continue

        if user_input.lower().startswith("--forget"):
            try:
                _, number = user_input.split(maxsplit=1)
                removed = forget_memory(int(number))
                print(f"\n  Forgot: {removed}\n")
            except (RuntimeError, ValueError) as error:
                print(f"\n  [ERROR] Use: --forget <number>. {error}\n")
            continue

        if user_input.lower() == "--clear-memory":
            confirmation = input("  Delete all persistent memories? (y/N): ").strip().lower()
            if confirmation == "y":
                try:
                    clear_persistent_memory()
                    print("\n  All persistent memories removed.\n")
                except RuntimeError as error:
                    print(f"\n  [ERROR] {error}\n")
            else:
                print("\n  Persistent memories kept.\n")
            continue

        print("\n  AI is thinking...\n")

        try:
            reply = call_ollama(user_input, system_prompt=SYSTEM_PROMPT + get_memory_context())
            print(f"  AI: {reply}\n")
            print(f"  [{get_history_summary()}]\n")
        except RuntimeError as e:
            print(f"\n  {e}\n")
