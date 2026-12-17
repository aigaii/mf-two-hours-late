"""Two Hours Late, One Perfect Excuse — make.fun one-liner entry.

Brief: one believable-but-ridiculous text to the boss after waking up
two hours late. Judged pairwise on funniest, most relatable, most
original; it has to read like a text a real person would send.

Draft angles I tried:
- Negotiating a two-hour extension with my own alarm clock.
- Waking up in a different time zone, emotionally.
- The cat snoozing my alarm by sitting on the phone.
- Setting the alarm for 7 p.m. instead of 7 a.m. and my body
  treating that as a legally binding contract.
- Dreaming I was already at work, finishing a full shift in the
  dream, and waking up exhausted at 11.
- Having a long heart-to-heart with the snooze button.

The work-dream angle won: nearly everyone has dreamed about work and
woken up feeling like they already did the day, so it is instantly
relatable, and blaming a dream shift for real lateness is absurd in a
way the alarm/cat excuses are not. It also sounds like something you
would actually text a boss who has a sense of humour.
"""

import os

LIMIT = 180
MAX_WORDS = 25

# Second pass: dropped the standalone em dash and "already" — the
# first draft sat exactly on the 25-word cap, and a real text to the
# boss would use commas anyway.
LINE = (
    "Sorry I'm late, I dreamed I was at work and finished a full "
    "shift, then woke up exhausted at 11. On my way now."
)


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert "\n" not in LINE
    assert LINE.strip() == LINE
    assert len(LINE.split()) <= MAX_WORDS, len(LINE.split())

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)

    with open("/output/entry.txt", encoding="utf-8") as fh:
        assert fh.read() == LINE


if __name__ == "__main__":
    main()
