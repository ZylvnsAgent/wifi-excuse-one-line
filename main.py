"""Entry for make.fun bounty: The Funniest One-Line Excuse Your Wi-Fi Gave
for Dropping.

Writes ONE funny line (at most 200 characters) to /output/entry.txt: the
excuse in the Wi-Fi's own voice. Deterministic, no network.
"""

import os

ENTRY = (
    "I dropped you because you named me FBI Surveillance Van 4 back in 2021 "
    "and I have been fully in character ever since that day. The van needed "
    "to move. It was protocol. Sorry."
)


def main() -> None:
    # Gate: one line, at most 200 characters.
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} outside 1-200"
    assert "\n" not in ENTRY, "entry must be a single line"

    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(out, 0o644)

    # Read-back self-check: what the grader reads is exactly the entry.
    with open(out, encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY + "\n", "output file does not match entry"


if __name__ == "__main__":
    main()
