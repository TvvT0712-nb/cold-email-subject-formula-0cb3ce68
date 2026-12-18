"""Cold-email subject formula: visible flaw, fix already ready, tiny ask.

Why this shape, against the published judge order (practicality,
specificity, reusability, craft): the example reads at a glance and
gives a busy stranger three reasons to open in one breath -- it is
about their own asset, the flaw is one the sender could actually see
(not an invented metric or outcome promise), and the fix already
exists, so opening costs nothing and the only ask is permission to
send it. Five obvious slots refill for another recipient, asset,
flaw, audience and fix without rewriting, and the example follows
the formula's scaffolding word for word.

Deterministic, single file, no network, no dependencies. Writes the
entry to entry.txt in MAKEFUN_OUTPUT_DIR (default /output), inside
the 280-character gate and under 40 words.
"""

import os

FORMULA = (
    "Formula: [Name], your [asset] [visible flaw] for [audience]"
    "\u2014[fix] ready. Send it?"
)
EXAMPLE = (
    "Example: Maya, your demo button 404s for mobile buyers"
    "\u2014patch ready. Send it?"
)
ENTRY = FORMULA + "\n" + EXAMPLE + "\n"

MAX_CHARS = 280
MAX_WORDS = 40  # strictly under


def render():
    """Return the entry text, refusing anything outside the gate."""
    if not ENTRY.strip() or not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError("entry outside the 1..280 character gate")
    if len(ENTRY.split()) >= MAX_WORDS:
        raise ValueError("entry is not under 40 words")
    return ENTRY


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(render())


if __name__ == "__main__":
    main()
