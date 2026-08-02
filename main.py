import sys
from summarizer import run_summarizer
from chatbot import run_chatbot
from tagger import run_tagger


def print_banner():
    print("\n        AI CLI TOOL  \u2014  Powered by local Ollama")
    print(" \n This is CLI AI assistant tool which have following modes")
    print("  [1]  Summarizer  \u2014 Provide Summary in 3 pointers")
    print("  [2]  Chatbot     \u2014 Interactive Q&A bot")
    print("  [3]  Tagger      \u2014 Auto-tag any content")
    print("  [q]  Quit")
    print("\n  You can Switch between the modes so feel free to select any mode.")

def get_mode_from_args():
    if len(sys.argv) > 1:
        arg = sys.argv[1].lower()
        if arg in ("--mode", "-m") and len(sys.argv) > 2:
            return sys.argv[2].lower()
        return arg
    return None

def run_mode(choice):
    if choice in ("1"):
        run_summarizer()
    elif choice in ("2"):
        run_chatbot()
    elif choice in ("3"):
        run_tagger()
    elif choice in ("q"):
        print("\n  Goodbye! \U0001f44b\n")
        sys.exit(0)
    else:
        print("\n  Invalid choice. Please enter 1, 2, 3 or q.\n")


def main():
    direct_mode = get_mode_from_args()

    if direct_mode:
        run_mode(direct_mode)
        sys.exit(0)

    while True:
        print_banner()
        try:
            choice = input("  Select a mode: ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print("\n\n  Goodbye! \U0001f44b\n")
            sys.exit(0)

        run_mode(choice)


if __name__ == "__main__":
    main()
