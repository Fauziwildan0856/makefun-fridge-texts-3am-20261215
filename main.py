#!/usr/bin/env python3
"""Entry for make.fun bounty: The Fridge Texts at 3AM.

Writes a single short text message — the fridge texting its owner at
3 a.m. with a door-open log and a cover charge — to entry.txt in the
grader output directory.
"""

import os

ENTRY = (
    "3:07 a.m. door log: 11 opens since midnight, 4 long enough to cool "
    "the kitchen. You're not hungry, you're bored — admission's $1 a peek."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")

    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)

    with open(entry_path, "r", encoding="utf-8") as handle:
        written = handle.read()

    assert written == ENTRY, "entry.txt does not match the intended entry"
    assert 1 <= len(written) <= 160, (
        f"entry length {len(written)} is outside the 1-160 character gate"
    )
    # The gate counts characters, but the file must also round-trip as
    # clean UTF-8 with no stray trailing newline eating into the budget.
    assert not written.endswith("\n"), "entry.txt must not end with a newline"
    assert written.encode("utf-8").decode("utf-8") == written


if __name__ == "__main__":
    main()
