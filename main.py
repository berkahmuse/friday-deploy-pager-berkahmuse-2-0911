"""Pager Plus-One — Friday-deploy one-liner for make.fun.
makefun anchor 20a21ae70e51f09cbfebde938b7443c8f3f3cbee round 34832645
Territory: the pager as dinner date: Friday evening plans hijacked by production.
Writes the winning line (DUEL.md) to $OUTPUT_DIR/entry.txt, UTF-8, one line, 1-140 chars.
"""
import os
from pathlib import Path

ENTRY = 'I deployed Friday at five; by dinner my pager was my plus-one and production was ordering for the table.'

def validate(text):
    if not text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be one non-empty line")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-140")
    return text

def main():
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(validate(ENTRY), encoding="utf-8")
    print(ENTRY)

if __name__ == "__main__":
    main()
