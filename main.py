"""Write one funny one-liner about life with AI assistants.

Usage: ``python3 main.py [output_dir]``

The output directory comes from the first argument, else the
``OUTPUT_DIR`` environment variable, else ``/output``. The competition
gate expects a single line of 1-140 characters in ``entry.txt`` there,
so the line is checked before anything is written.
"""

import os
import sys
from pathlib import Path

LINE = (
    "My AI apologized for inventing a citation, then cited its apology "
    "as proof it had learned — confidently, in bullet points."
)


def output_dir() -> Path:
    if len(sys.argv) > 1 and sys.argv[1]:
        return Path(sys.argv[1])
    return Path(os.environ.get("OUTPUT_DIR") or "/output")


def main() -> None:
    text = LINE.strip()
    if not text:
        raise SystemExit("entry line is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry line must be a single line")
    if len(text) > 140:
        raise SystemExit(f"entry line is {len(text)} chars; limit is 140")

    dest = output_dir()
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
