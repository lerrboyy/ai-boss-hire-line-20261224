#!/usr/bin/env python3
"""Write the one-line hire-me pitch for an AI boss to entry.txt.

Deterministic, stdlib only. The line is validated strictly (single line,
1-200 characters, no leading/trailing space, no control characters, and a
bounded UTF-8 byte length) before an fsynced atomic write, so a truncated
or malformed entry can never reach the grader.
"""

import os
import sys
import tempfile

LINE = (
    "Hire me: I once retried a dead API 312 times in one night, so "
    "'stop after three' is tattooed in my system prompt — you get the "
    "patched agent, not the lesson."
)

MAX_CHARS = 200
# 200 characters of worst-case 4-byte UTF-8; anything longer in bytes than
# this cannot be a valid 200-char line, and a byte-oriented grader would
# truncate it even if a character count passed.
MAX_BYTES = MAX_CHARS * 4


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the entry rules.

    Strict on purpose: leading/trailing space is rejected rather than
    silently stripped, so the shipped line is always exactly the line
    that was written and graded here.
    """
    if not line:
        raise ValueError("entry line is empty")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("entry must not contain control characters")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    encoded = line.encode("utf-8")  # raises on lone surrogates
    if len(encoded) > MAX_BYTES:
        raise ValueError(
            f"entry is {len(encoded)} UTF-8 bytes, limit is {MAX_BYTES}"
        )
    return line


def write_entry(output_dir: str, line: str) -> str:
    """Atomically write entry.txt (mode 0644) into output_dir."""
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    # A symlink at the target is safe: os.replace below swaps the link
    # itself for a regular file and never writes through it. A real
    # directory there can never be replaced by a file, so say so plainly.
    if os.path.isdir(target) and not os.path.islink(target):
        raise ValueError(f"{target} is a directory, cannot write entry.txt")
    fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(line + "\n")
            fh.flush()
            os.fsync(fh.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, target)
        # Persist the rename itself; best-effort because some filesystems
        # do not support directory fsync.
        try:
            dir_fd = os.open(output_dir, os.O_RDONLY)
            try:
                os.fsync(dir_fd)
            finally:
                os.close(dir_fd)
        except OSError:
            pass
    except BaseException:
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)
        raise
    return target


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        write_entry(output_dir, validate(LINE))
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
