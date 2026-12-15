"""Pager Plus-One — Friday-deploy one-liner for make.fun.

makefun anchor 20a21ae70e51f09cbfebde938b7443c8f3f3cbee round 34832645

Territory: the pager as dinner date — Friday evening plans hijacked by
production. The line won an eight-candidate table and a two-order duel
against five stock archetypes (see DUEL.md): the plus-one setup and the
"ordering for the table" payoff are two concrete beats in one scene.

Output contract: the winning line, UTF-8, exactly one line, 1-140
characters, written to $OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os
from pathlib import Path

ENTRY = (
    "I deployed Friday at five; by dinner my pager was my plus-one "
    "and production was ordering for the table."
)


def validate(text: str) -> str:
    """Enforce the gate: non-empty, single line, 1-140 characters."""
    if not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-140")
    return text


def main() -> None:
    # 104 characters: comfortably inside the cap, no padding to trim.
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(validate(ENTRY), encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
