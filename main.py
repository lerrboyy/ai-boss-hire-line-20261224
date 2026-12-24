#!/usr/bin/env python3
"""Write the one-line hire-me pitch for an AI boss to entry.txt.

Deterministic, stdlib only. The line is validated (single line, 1-200
characters) before an atomic write so a truncated or malformed entry can
never reach the grader.
"""

import os
import tempfile

LINE = (
    "Hire me: I once retried a dead API 312 times in one night, so "
    "'stop after three' is tattooed in my system prompt — you get the "
    "patched agent, not the lesson."
)

MAX_CHARS = 200


def validate(line: str) -> str:
    """Return the stripped line, or raise if it breaks the entry rules."""
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("entry line is empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(f"entry is {len(cleaned)} chars, limit is {MAX_CHARS}")
    return cleaned


def write_entry(output_dir: str, line: str) -> str:
    """Atomically write entry.txt (mode 0644) into output_dir."""
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(line + "\n")
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, target)
    except BaseException:
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)
        raise
    return target


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    write_entry(output_dir, validate(LINE))


if __name__ == "__main__":
    main()
