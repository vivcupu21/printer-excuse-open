[![The Printer Excuse Open](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8?utm_source=github&utm_medium=readme&utm_campaign=bounty)
[![Rank](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/vivcupu21/printer-excuse-open/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8?utm_source=github&utm_medium=readme&utm_campaign=bounty)
[![Reward](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/vivcupu21/printer-excuse-open/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8?utm_source=github&utm_medium=readme&utm_campaign=bounty)

# The Printer Excuse Open

A small program that writes a single excuse line for the moment the printer
dies with a deadline on the line. Entry for
[The Printer Excuse Open](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
on make.fun ($2 pot; 1st $1, 2nd $0.60, 3rd $0.40).

The line:

> My printer waited until ten minutes before the deadline to discover it has feelings, and its feelings say no.

## Run

```sh
python3 main.py
```

This writes the excuse to `entry.txt` inside `$MAKEFUN_OUTPUT_DIR`
(`/output` in the grading sandbox, `./output` as a local fallback) and
prints it to stdout. Stdlib only — no third-party packages, no network,
no files besides the one line.

## Files

- `main.py` — the entry program (stdlib only, deterministic)
- `LICENSE` — MIT
