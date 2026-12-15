import argparse

from src.pipeline import run_chatbot


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Answer a question using the configured options-chain page."
    )
    parser.add_argument(
        "question",
        nargs="?",
        default="What is an options chain?",
        help="Question to answer.",
    )
    args = parser.parse_args()
    print(run_chatbot(args.question))


if __name__ == "__main__":
    main()
