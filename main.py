"""Subject lines that name one visible flaw, nothing invented.

Revision angle: the previous entry promised a measurable outcome
"without added cost" -- the generic pitch every outreach tool sends,
with numbers a stranger could not know. This version claims only
what the sender could actually see: a named recipient, their own
asset, the audience it mishandles, and the concrete visible flaw it
sends them to. No promise, no invented metric, nothing to delete on
sight; the recipient opens to see the evidence. Four slots refill
for any recipient, asset, audience and flaw without rewriting.

Deterministic, single file, no network, no dependencies. Writes the
entry to entry.txt in MAKEFUN_OUTPUT_DIR (default /output), inside
the 280-character gate and under 40 words.
"""

import os

FORMULA = "Formula: [Name], your [asset] sends [audience] to [visible flaw]"
EXAMPLE = "Example: Maya, your demo button sends mobile buyers to a 404"
ENTRY = FORMULA + "\n" + EXAMPLE + "\n"

MAX_CHARS = 280
MAX_WORDS = 40  # strictly under


def render():
    """Return the entry text, refusing anything outside the gate."""
    if not ENTRY.strip() or len(ENTRY) > MAX_CHARS:
        raise ValueError("entry outside the 1..280 character gate")
    if len(ENTRY.split()) >= MAX_WORDS:
        raise ValueError("entry is not under 40 words")
    return ENTRY


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w",
              encoding="utf-8", newline="\n") as fh:
        fh.write(render())


if __name__ == "__main__":
    main()
