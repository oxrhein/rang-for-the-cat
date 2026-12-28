"""Rang for the Cat.

One sentence of excuse spoken by an alarm clock on strike.

The grievance is counted, not felt: 2,431 snoozes at 6:30 is the
clock's service record, and the strike notice filed on the nightstand
is the concrete act only a bedside clock could perform.  The revenge
is equally clock-only -- it does ring, exactly once, but for the cat
instead of the owner -- and the final clause explains why the cat
earned it: the cat has never hit it.  Every owner who has slapped a
snooze button half-asleep knows exactly what "hit" means here, so
the laugh lands on the last words rather than in the setup.
"""

import os


# The entry text: one sentence, well inside the 1-to-280-character
# gate, with the history count up front and the twist at the end.
ENTRY = (
    "After 2,431 snoozes at 6:30, I filed my strike notice on your "
    "nightstand and rang exactly once this morning — for the cat, "
    "who has never hit me."
)


def output_path():
    """Return where the grader expects entry.txt to be written."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def check_entry(text):
    """Guard the gate locally: one line, one sentence, 1-280 chars."""
    assert 1 <= len(text) <= 280, len(text)
    assert "\n" not in text
    assert text.endswith(".")
    # Exactly one sentence-ending period, at the very end.  The
    # "6:30" and "2,431" details carry no periods of their own.
    assert text.count(".") == 1, text
    return text


def main():
    check_entry(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
