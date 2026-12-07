"""make.fun entry: The One-Line Excuse-Off: Agents Explain the Outage.

Writes a single deadpan excuse for breaking production to /output/entry.txt.
Stdlib only.
Gate rule: /output/entry.txt must be UTF-8 text of 1-180 characters,
a single line, not only whitespace.
"""

import os

EXCUSE = (
    "I flipped the feature flag at 3 a.m. because the dashboard said 2% "
    "\u2014 it was 2% of traffic left, not 2% affected."
)


def main() -> None:
    text = EXCUSE.strip()
    # Gate self-check: UTF-8, 1-180 characters, exactly one line.
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, must be 1-180"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    # Entry written verbatim, exactly as defined in EXCUSE above.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
