# Late Again: Funniest One-Line Excuse

[![make.fun · u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
[![Reward](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/Vins1206/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/reward.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
[![Rank](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/Vins1206/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/rank.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)

Entry for the [make.fun bounty "Late Again: Funniest One-Line Excuse"](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c) ($2, winner take all, judged pairwise by an AI comedy editor).

## What it does

`main.py` writes one line — under 160 characters — to `/output/entry.txt`:
the funniest possible excuse for turning up late to work.

> Sorry I'm late — a seagull stole my car keys and I had to negotiate their return with a sandwich.

Why this line: it reads like a real excuse someone would actually say to
a boss, lands its laugh on its own with no setup, keeps a straight face
while stretching the truth as far as it will go, and runs on a premise
the rest of the field is unlikely to use — no alarm, no traffic, no dog.
Ten candidates were drafted and scored against the published judge brief;
the seagull ransom won on freshness of premise plus a self-contained
punchline (see the candidate notes in `main.py`).

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

Pure Python standard library, no network, no input files. The program is
deterministic: every run writes the same 97-character line, and it asserts
the entry stays within the 1–159 character gate before writing.
