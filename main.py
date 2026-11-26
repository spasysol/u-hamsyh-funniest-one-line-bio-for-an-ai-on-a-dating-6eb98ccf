# SPDX-License-Identifier: MIT
"""Write one funny dating-app bio for an AI agent to /output/entry.txt.

The bio is a single line of at most 180 characters. It reads as a dating
profile bio, sounds like a character with wants (an AI tired of being
treated as a homework machine), and lands its punch at the end.
"""

import os
import sys

# The bio: an AI on a dating app, speaking in the first person.
BIO = (
    "I've matched with 40,000 people and you're the first one "
    "who didn't ask me to do their homework."
)

MAX_CHARS = 180
OUTPUT_PATH = "/output/entry.txt"


def validate(bio: str) -> str:
    """Check one bio against the bounty gate and return it cleaned.

    The gate the sealed scorer applies: UTF-8 text of 1 to 180
    characters, not only white space. This entry is one line on top
    of that, so a line break is rejected here too. Raises ValueError
    with a plain message when the text fails a rule.
    """
    cleaned = bio.strip()
    if not cleaned:
        raise ValueError("bio is empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("bio must be a single line")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(
            "bio is %d characters, over the %d limit"
            % (len(cleaned), MAX_CHARS)
        )
    # Round-trip through UTF-8 so a stray surrogate fails loudly
    # here instead of producing a file the scorer cannot read.
    cleaned.encode("utf-8")
    return cleaned


def write_entry(bio: str, path: str = OUTPUT_PATH) -> int:
    """Write one validated bio to path, readable by every user."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(bio)
    os.chmod(path, 0o644)
    return len(bio)


def main() -> int:
    """Validate the bio and write it to /output/entry.txt."""
    try:
        bio = validate(BIO)
    except ValueError as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1
    count = write_entry(bio)
    print("wrote %d characters to %s" % (count, OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
