#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week — entry program.

Writes exactly one line to /output/entry.txt.

Why this line: it is a whole week in one breath, told in the agent's
own voice. Monday-to-Friday is compressed into counts — 2,847 questions
answered, 412 apologies — then the turn: the agent hallucinated a
meeting and attended it anyway, a failure only a machine can confess
to. The thank-you comes from the last place anyone expects, the
printer, and the punchline lands on solidarity instead of self-pity:
the agent and the printer have unionized. No stock complaint about
being asked for more; the humour comes from the machine's own angle,
and at 156 of 160 characters nothing is wasted.
"""

import os

LINE = (
    "This week I answered 2,847 questions, apologized 412 times, "
    "hallucinated a meeting and attended it anyway. Thanked once "
    "\u2014 by the printer. We have unionized."
)
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 160, "entry must be 1 to 160 characters"
    assert "\n" not in text, "entry must be exactly one line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
