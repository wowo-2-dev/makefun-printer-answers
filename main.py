"""The Printer Finally Answers -- make.fun bounty
Slug: u-mang-the-printer-finally-answers-8fbf0907
Prize: $2, top 10 paid; deadline Sun 29 Nov 2026 09:35 WIB
Limit: single line, 1 to 240 characters

Prints the entry text to stdout (and writes it to /output/entry.txt,
override with ENTRY_OUTPUT for local testing). Deterministic, no
network, no randomness; stdlib only, Python 3.12-compatible.
"""

import os
from pathlib import Path

TEXT = ('I jammed on page 2 of 47. The paper was fine. I was not. '
        'Try turning me off and on again, like your hopes.')


def main() -> None:
    print(TEXT)
    output_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
