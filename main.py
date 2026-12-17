"""Write the cold-email subject-line formula entry to the output directory.

The judged artifact is a single reusable fill-in subject-line formula plus
one filled example, under 40 words in total and inside the competition's
280-character gate. The formula names the recipient, hooks on a concrete
trigger at their company, promises a measurable outcome, and removes the
obvious added cost -- the four things a busy stranger scans for before
deleting. Four obvious slots let any outreach team refill it for another
recipient, offer, or sender without rewriting.

Single file, deterministic, no network, no inputs, no dependencies.
"""

import os

ENTRY = (
    "Formula: [Name], [trigger]\u2014[measurable outcome] without [added cost]?\n"
    "Example: Maya, 3 new Austin clinics\u2014fill 12 cancelled slots/week "
    "without extra hires?\n"
)


def output_dir():
    """The grader hands over an output directory; default to /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def check(entry):
    """Fail loudly rather than ship an entry outside the gate."""
    if not 1 <= len(entry) <= 280:
        raise ValueError("entry outside 1..280 characters")
    if len(entry.split()) >= 40:
        raise ValueError("entry is not under 40 words")
    if not entry.strip():
        raise ValueError("entry is only white space")
    return entry


def main():
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(check(ENTRY))


if __name__ == "__main__":
    main()
