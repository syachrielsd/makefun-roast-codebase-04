"""Roast Your Codebase — one-line roast entrypoint.

Reads the winning roast line from entry_line.txt beside this file and writes
it to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Standard library only.
"""

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_line():
    """Read entry_line.txt and enforce the competition gate.

    The gate: UTF-8 text, 1-180 chars, one line, not only whitespace.
    A trailing newline in the source file is tolerated (editors add one);
    any other newline is a hard failure, not something to silently fix.
    """
    src = HERE / "entry_line.txt"
    if not src.is_file():
        raise SystemExit(f"missing {src}")
    raw = src.read_text(encoding="utf-8")
    line = raw[:-1] if raw.endswith("\n") else raw
    if "\n" in line or "\r" in line:
        raise SystemExit("entry line must be a single line")
    if not line.strip():
        raise SystemExit("entry line must not be only whitespace")
    if len(line) > 180:
        raise SystemExit(f"entry line is {len(line)} chars, over the 180 cap")
    return line


def main():
    line = load_line()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
