# One-Line Memecoin Pitch

make.fun bounty entry by @mlbbqw — program/v1, Python 3.13 pure stdlib.

## The pitch

> SNOOZE ($SNOOZE) is the first coin that pays you in extra sleep —
> stake your alarm, unstake never, and wake up rich or don't wake up at all.

A made-up memecoin, pitched with a completely straight face: it pays
you in extra sleep, so the name and the line need each other — the joke
only works as a coin that takes its own alarm-clock economics seriously.

## How it works

`main.py` writes the single sentence above to `/output/entry.txt`
(UTF-8, one line, 1–160 characters, no dependencies, no network).
The entry is deterministic: every run writes the exact same bytes.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## Bounty

- Slug: `u-ninetynine99-n-one-line-memecoin-pitch-49a12b45`
- Prize: 2 USDC (1st $1 / 2nd $0.60 / 3rd $0.40)
- Deadline: 9 Dec 2026 07:00 WIB
