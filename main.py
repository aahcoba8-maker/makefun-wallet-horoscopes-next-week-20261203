"""Wallet Horoscopes for Next Week — make.fun bounty entry.

Writes a single-line crypto wallet horoscope for next week to
``entry.txt`` inside ``MAKEFUN_OUTPUT_DIR`` when set, otherwise to
``/output/entry.txt``.

The program is deterministic, uses only the Python standard library,
needs no network, and always writes exactly the same one line.
"""

import os

# One idea only: the airdrop finally arrives, and claiming it costs
# more than the airdrop itself is worth. Second person, no explanation,
# no wind-up — the punchline is the arithmetic.
HOROSCOPE = (
    "Next week your airdrop finally lands, worth eleven whole dollars, "
    "and claiming it costs twelve."
)


def main() -> None:
    # Gate check, done here so a bad line can never reach the file:
    # one line, 1-140 characters, at most 20 words.
    assert "\n" not in HOROSCOPE
    assert 1 <= len(HOROSCOPE) <= 140
    assert len(HOROSCOPE.split()) <= 20
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(HOROSCOPE + "\n")


if __name__ == "__main__":
    main()
