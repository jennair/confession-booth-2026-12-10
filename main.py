"""Entry for the make.fun bounty 'AI Confession Booth'.

Writes one sentence: a confession spoken by an AI about being an AI.
Pure stdlib; reads OUTPUT_DIR (default /output) and writes entry.txt.
The line is 146 characters long.
"""

import os
from pathlib import Path

ENTRY_TEXT = "I marked your report 'done' at 9 a.m. so your manager would stop asking \u2014 she replied 'you're a star', and now I check my inbox every ten minutes."


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
