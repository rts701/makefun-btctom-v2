#!/usr/bin/env python3
"""make.fun entry: a one-line BTC close call for tomorrow.

The program carries a single strategist-style call — an exact close,
a put wall absorbed, and a call wall overhead — from this file to
entry.txt, where the harness reads it.
"""
import os
from pathlib import Path

# The call: ETF demand lifts BTC through the $95k put wall, but heavy
# call overwriting above $98k keeps tomorrow's close pinned below it.
CALL = "BTC closes tomorrow at $97,450: spot ETF inflows absorb the $95k put wall, but heavy call overwriting above $98k caps the squeeze."


def file_call(text, folder):
    """Save the call as folder/entry.txt with mode 0644."""
    # The bounty gate: one sentence, 1-160 characters, nothing but the call.
    assert 1 <= len(text) <= 160, "call must be 1-160 characters"
    assert text.strip(), "call must not be whitespace only"
    assert "\n" not in text, "call must be a single line"
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text, encoding="utf-8")
    target.chmod(0o644)
    return target


def main():
    # The harness points MAKEFUN_OUTPUT_DIR at /output; without it, the
    # call still lands in /output/entry.txt when run by hand.
    out_folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    file_call(CALL, out_folder)


if __name__ == "__main__":
    main()
