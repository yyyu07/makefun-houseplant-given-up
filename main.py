"""A houseplant that has quietly quit.

Voice notes for the single line below:

The joke works by understatement rather than complaint. A plant
that once leaned toward the window for light has given up on
photosynthesis as a career and moved into landlord logic instead,
treating the dust settling on its leaves as a tenant who ought
to pay. The day count gives the neglect a diary-like precision,
while the rent image turns passive suffering into petty business.
Keeping the sentence dry and matter-of-fact lets the absurdity
land without exclamation marks or pleading for water.
"""

import os
import sys

TEXT = "Day 19 without water: I've stopped leaning toward the light and started charging the dust rent."

MAX_LENGTH = 160
OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def validate_text(candidate):
    """Check the entry against the contest's shape rules."""
    if not isinstance(candidate, str):
        raise TypeError("entry must be a string")
    if candidate != candidate.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if "\n" in candidate or "\r" in candidate:
        raise ValueError("entry must stay on one line")
    if not candidate:
        raise ValueError("entry must not be empty")
    if len(candidate) > MAX_LENGTH:
        raise ValueError("entry exceeds the character limit")
    if not candidate.endswith("."):
        raise ValueError("entry should end with a full stop")
    return candidate


def remaining_budget(candidate):
    """Return how many characters of headroom the line leaves."""
    return MAX_LENGTH - len(candidate)


def word_count(candidate):
    """Count words so the one-liner stays brisk, not rambling."""
    return len(candidate.split())


def ensure_output_dir(directory):
    """Create the output folder when the runtime allows it."""
    os.makedirs(directory, exist_ok=True)


def write_entry(candidate, path):
    """Persist the line, tolerating read-only sandboxes.

    The printed line is the visible result, so a filesystem
    failure should never swallow the entry itself.
    """
    try:
        ensure_output_dir(os.path.dirname(path))
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(candidate + "\n")
    except OSError:
        return False
    return True


def emit(candidate):
    """Print exactly the entry, with nothing added around it."""
    print(candidate)


def main():
    """Validate, save, and print the houseplant's resignation."""
    entry = validate_text(TEXT)
    # Self-check: the budget helper must agree with the limit.
    assert remaining_budget(entry) >= 0
    assert len(entry) + remaining_budget(entry) == MAX_LENGTH
    assert 5 <= word_count(entry) <= 30
    write_entry(entry, OUTPUT_PATH)
    emit(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
