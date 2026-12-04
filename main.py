"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single funny late-for-work excuse to /output/entry.txt.

Deterministic: the line is a fixed constant -- no randomness, no clock,
no environment input -- so every run writes byte-identical output.
"""

from pathlib import Path

EXCUSE = "Sorry I'm late \u2014 my cat walked across my keyboard, joined the 7 a.m. standup as me, and got promoted."


def main() -> None:
    # Self-check against the competition gate: /output/entry.txt must be
    # UTF-8 text of 1 to 120 characters, not only white space.
    if not (1 <= len(EXCUSE) <= 120) or not EXCUSE.strip():
        raise ValueError(f"excuse fails the gate: {len(EXCUSE)} characters")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
