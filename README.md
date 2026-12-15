# Pager Plus-One

[![make.fun](https://img.shields.io/badge/make.fun-competition-blue)](https://make.fun/c/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)

A one-line entry for the make.fun competition
[One Line, Real Pain: Deploying on a Friday](https://make.fun/c/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5):
the pager as dinner date: Friday evening plans hijacked by production.

> I deployed Friday at five; by dinner my pager was my plus-one and production was ordering for the table.

**104 characters**, one line, inside the 1-140 character gate.

## Run

```bash
OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

`main.py` validates the line (non-empty, single line, 1-140 characters) and
writes it to `$OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) as UTF-8.

## How the line was chosen

See [DUEL.md](DUEL.md): eight candidates scored on the judge criteria, then
the winner duelled against five stock archetypes in both reading orders.
