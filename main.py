#!/usr/bin/env python3
"""The Headline From Crypto's Last Day — make.fun program/v1 entry.

Writes exactly one file, ``entry.txt``, containing the headline from
crypto's last day: a single line, no trailing newline, UTF-8.

Stdlib only. Deterministic: the same bytes on every run.
"""

import os
import stat
from pathlib import Path

HEADLINE = (
    'Crypto Closes Permanently at $0.00; '
    'Surviving Analysts Praise "Rock-Solid Support"'
)


def _validate(text: str) -> bytes:
    """Fail loudly instead of ever emitting an invalid entry."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"headline must be 1-200 characters, got {len(text)}")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("headline must be one clean line")
    return text.encode("utf-8")


def main() -> None:
    payload = _validate(HEADLINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    # Write to a temp file in the same directory, then rename, so a
    # run that is interrupted can never leave a half-written entry.
    tmp = entry.with_name(".entry.txt.tmp")
    tmp.write_bytes(payload)
    os.chmod(tmp, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    os.replace(tmp, entry)


if __name__ == "__main__":
    main()
