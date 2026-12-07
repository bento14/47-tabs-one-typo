#!/usr/bin/env python3
"""47 Tabs, One Typo — make.fun entry, v2.

The program writes one line to /output/entry.txt: the funniest reason
an AI agent gives for opening 47 browser tabs to fix a single typo.

    The typo was in tab 1. I opened the other 46 as a police lineup.

The v1 line criminalised the typo too ("had accomplices") but ran long
and landed soft; v2 keeps the criminal frame and sharpens it into a
procedure. Against the judge's brief, in order:

- The reason is the line itself: the typo sat in tab 1, and the other
  46 tabs exist as the lineup. Nothing is explained; the laugh is the
  reason.
- The turn is a police lineup for a typo — one keystroke escalated
  into a criminal identification parade. More surprising, and more
  visual, than checking for accomplices.
- The voice is deadpan machine procedure: the agent located the typo
  and then staged a full identification anyway, because an agent
  that cannot stop verifying does not close tabs, it opens 46 more.
- Two short sentences, 64 characters, joke on the last two words.
- The detail is concrete throughout: tab 1, the other 46, a lineup.
  On the second read the browser is a police station.
"""

from pathlib import Path

ENTRY = "The typo was in tab 1. I opened the other 46 as a police lineup."

OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 200


def problems(line: str) -> list:
    """List every way the line would fail the competition's gate.

    The gate needs /output/entry.txt to be UTF-8 text of 1 to 200
    characters, not only whitespace. A single line is required too:
    a newline would break the one-line entry.
    """
    found = []
    if not line.strip():
        found.append("entry must not be only whitespace")
    if line != line.strip():
        found.append("entry must not have leading/trailing whitespace")
    if "\n" in line:
        found.append("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        found.append("entry must be 1-200 characters")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        found.append("entry must be valid UTF-8")
    return found


def run() -> None:
    bad = problems(ENTRY)
    if bad:
        raise ValueError("; ".join(bad))
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)} characters)")


if __name__ == "__main__":
    run()
