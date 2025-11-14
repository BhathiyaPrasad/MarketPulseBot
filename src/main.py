import argparse
import sys

from .chatbot import EconNewsChatbot


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Chatbot that answers questions about the latest economic news."
    )
    parser.add_argument(
        "-q",
        "--question",
        type=str,
        help="The question to ask. If omitted, an interactive session is started.",
    )
    parser.add_argument(
        "--top-k",
        type=int,
        default=3,
        help="Number of supporting articles to include in the answer.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    bot = EconNewsChatbot()
    article_count = bot.refresh()
    print(f"Loaded {article_count} economic articles.")

    if args.question:
        response = bot.answer(args.question, top_k=args.top_k)
        print(response.text)
        if response.sources:
            print("\nSources:")
            for url in response.sources:
                print(f"- {url}")
        return 0

    print("Ask me anything about the latest economic developments (type 'exit' to quit).")
    while True:
        try:
            question = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            return 0

        if not question:
            continue
        if question.lower() in {"exit", "quit"}:
            print("Goodbye!")
            return 0

        response = bot.answer(question, top_k=args.top_k)
        print(response.text)
        if response.sources:
            print("\nSources:")
            for url in response.sources:
                print(f"- {url}")
        print()


if __name__ == "__main__":
    sys.exit(main())

