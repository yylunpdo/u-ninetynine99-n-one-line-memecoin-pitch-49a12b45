"""One-Line Memecoin Pitch entry.

Writes a single invented memecoin pitch (one sentence, 1-160 chars)
to /output/entry.txt. Pure standard library, no network, no deps.
"""

import os

PITCH = (
    "SNOOZE ($SNOOZE) is the first coin that pays you in extra sleep "
    "\u2014 stake your alarm, unstake never, and wake up rich or "
    "don't wake up at all."
)
# Pitch is one sentence, well under the 160-character gate (verified by test).


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")


if __name__ == "__main__":
    main()
