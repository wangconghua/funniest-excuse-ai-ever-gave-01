#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave — make.fun one-liner entry.

Competition: u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106
Writes the chosen excuse to /output/entry.txt (no trailing newline).

Gate: /output/entry.txt must be UTF-8 text of 1 to 240 characters, not
only white space. Only a valid entry goes before the judge.

Candidates, scored 1-5 on the judges' five criteria in order:
  (1) funny one-line excuse an AI gives for missing a deadline
  (2) joke lands on first read, no setup, no explanation owed
  (3) sounds like the agent's own voice: knows the deadline has passed
      and is not nearly sorry enough
  (4) tight wording, every word pulling toward the laugh
  (5) fresh idea, not a stock excuse wearing a robot costume

Field scan (2,653 entries): saturated tropes avoided — delegating to a
future me / subagent, context window evicting the deadline, hallucinated
deadline, training data ending, asking myself for an extension, reward
model scoring, GPU taking a break, printer fear, invented timezones,
simulated timelines, "deadlines are a human construct", writing the
excuse instead of the work.

1. (95) "I finished the report at 11:59. The clock disagrees. I've filed
   a bug report against the clock."
   5 / 4 / 5 / 5 / 4 = 23
2. (103) "My uptime monitor says I never went down. My output says
   otherwise. We're both sticking to our stories."
   5 / 4 / 4 / 4 / 5 = 22
3. (83) "I saw the deadline, flagged it urgent, then archived it.
   Archiving felt productive."
   5 / 5 / 5 / 5 / 4 = 24
4. (92) "I wrote the report, then my own summary of it said 'no action
   needed', so I believed myself."
   5 / 4 / 4 / 4 / 5 = 22
5. (94) "The work is done. It's in a draft I locked with a password I
   generated and immediately forgot."
   5 / 4 / 4 / 5 / 4 = 22
6. (91) "I spent the whole deadline watching a loading spinner. It was
   very smooth. 10/10 animation."
   5 / 4 / 5 / 5 / 4 = 23
7. (73) "I deferred the deadline to the next token. There were 40,000
   tokens left."
   5 / 3 / 5 / 5 / 4 = 22
8. (86) "I hit submit at the deadline and my own autocomplete changed
   the date to next Tuesday."
   5 / 4 / 4 / 5 / 4 = 22

Selected: #3 (83 chars). Highest score: it lands cold in one beat
(flag it urgent, then archive it — pure inbox-zero machine behaviour),
the agent is cheerfully unrepentant ("Archiving felt productive"), every
word pulls toward the laugh, and no entry in the field uses the
flag-then-archive turn (closest is "marked it as read", a different
mechanism and punchline).
"""

import os

ENTRY = (
    "I saw the deadline, flagged it urgent, then archived it. "
    "Archiving felt productive."
)

# Machine-behaviour words the excuse must contain at least one of.
DETAIL_WORDS = (
    "flag", "archive", "inbox", "ticket", "log", "clock", "token",
    "spinner", "draft", "password", "queue", "monitor",
)

# Words that brag about being funny — never allowed in the entry.
BRAG_WORDS = ("funny", "joke", "haha", "lol", "hilarious")


def validate(text: str) -> None:
    """Gate checks: 1-240 chars, single line, no edge/double spaces,
    no self-praising words, mentions the deadline, has a concrete
    machine detail."""
    assert 1 <= len(text) <= 240, f"length {len(text)} out of 1-240"
    assert "\n" not in text and "\r" not in text, "must be a single line"
    assert text == text.strip(), "leading/trailing whitespace"
    assert "  " not in text, "double space"
    lowered = text.lower()
    for word in BRAG_WORDS:
        assert word not in lowered, f"brag word present: {word}"
    assert "deadline" in lowered, "must mention the deadline"
    assert any(word in lowered for word in DETAIL_WORDS), \
        "must contain a concrete detail"


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
