import argparse
import sys

from .textstats import summarize


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Summarize a text file.")
    parser.add_argument("path", help="Path to a text file")
    parser.add_argument("-n", type=int, default=3, help="Number of top words")
    args = parser.parse_args(argv)
    with open(args.path, encoding="utf-8") as f:
        result = summarize(f.read(), args.n)
    print(f"Words: {result['words']}")
    for word, count in result["top"]:
        print(f"  {word}: {count}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
