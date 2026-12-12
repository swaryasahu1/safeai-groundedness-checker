"""Command-line interface for the groundedness checker."""

import argparse
import json
from pathlib import Path

from .checker import check_answer


def main() -> None:
    parser = argparse.ArgumentParser(description="Check answer claims against a reference document.")
    parser.add_argument("--policy", required=True, help="Path to the reference policy text file")
    parser.add_argument("--answer", required=True, help="Path to the generated answer text file")
    args = parser.parse_args()

    reference = Path(args.policy).read_text(encoding="utf-8")
    answer = Path(args.answer).read_text(encoding="utf-8")
    results = check_answer(reference, answer)
    for result in results:
        print(f"[{result['verdict']}] {result['claim']}")
        print(f"  {result['explanation']}")


if __name__ == "__main__":
    main()
