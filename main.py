"""Write the funniest deadline excuse, in one line, to /output/entry.txt.

The excuse is a wrong-attachment confession: the file sent at 11:59pm was
47 pages of grocery lists instead of the report. One line, no setup it does
not need. Deterministic: the same single line on every run. The line follows
the winning shape from the 2026-11-27 winners analysis: first-person voice,
two specific numbers (11:59pm, 47 pages), a named concrete detail (grocery
lists), and the twist in the final clause.
"""

import os
from pathlib import Path

EXCUSE = "I hit send at 11:59pm, but I'd attached 47 pages of my grocery lists instead of the report."

MAX_CHARS = 120
ENTRY_FILENAME = "entry.txt"


def main() -> None:
    text = EXCUSE
    if not 1 <= len(text) <= MAX_CHARS or not text.strip():
        raise SystemExit(f"excuse is {len(text)} chars, gate needs 1-{MAX_CHARS} non-blank")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / ENTRY_FILENAME).write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
