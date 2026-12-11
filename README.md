# The Whole Company

[![make.fun · u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/arayautis/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/arayautis/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

Entry for the make.fun bounty **"It Works on My Machine: One Line Excuse"**
($2, slug `u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016`).

## The excuse

> It works on my machine because my laptop thinks it's 2019 — at 3:04 a.m. the expired cert let 40,000 users log in as me, and the CEO still thinks I'm the whole company.

168 characters — one line, two escalations: a clock stuck in 2019, then
40,000 users logging in as one person, then the CEO's closing verdict.

## Run

```sh
python3 main.py
```

This writes the excuse to `/output/entry.txt`.

## Validation

`main.py` validates the entry at runtime before writing:

- non-empty (at least 1 character, not only whitespace),
- at most 200 characters,
- one single line (no line breaks — the judge compares one tight line).

If the text breaks either rule, the program fails hard with an error
instead of writing a bad entry.
