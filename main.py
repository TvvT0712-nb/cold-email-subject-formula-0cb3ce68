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
import re

# Candidate pairs considered for this slot. Each is a complete
# formula-plus-example; the scorer below, not hand-picking, decides
# which one ships, so a future edit that weakens the winner (longer,
# vaguer, missing a slot) loses automatically instead of silently.
CANDIDATES = (
    (
        "Formula: [Name], your [asset] [visible flaw] for [audience]"
        "\u2014[fix] ready. Send it?",
        "Example: Maya, your demo button 404s for mobile buyers"
        "\u2014patch ready. Send it?",
    ),
    (
        "Formula: [Name], your [asset] [visible flaw]"
        "\u2014[fix] ready. Send it?",
        "Example: Maya, your demo button 404s"
        "\u2014patch ready. Send it?",
    ),
    (
        "Formula: [Name], noticed your [asset] [visible flaw] for"
        " [audience]\u2014[fix] ready, want me to send it over?",
        "Example: Maya, noticed your demo button 404s for mobile"
        " buyers\u2014patch ready, want me to send it over?",
    ),
    (
        "Formula: [Name], your [asset] could work better for"
        " [audience]\u2014[fix] ready. Send it?",
        "Example: Maya, your demo button could work better for"
        " mobile buyers\u2014patch ready. Send it?",
    ),
)

SLOT_ORDER = ["[Name]", "[asset]", "[visible flaw]", "[audience]", "[fix]"]
# A flaw a sender could literally see, as opposed to a vague verdict.
OBSERVABLE = ("404s", "breaks", "overlaps", "hides", "stalls", "clips")


def score(pair):
    """Rank a candidate by the judge order, cheapest signal first.

    Reusability: exactly the five refillable slots, in order.
    Practicality: the fix is stated ready and the ask is two words.
    Specificity: the example names an observable flaw and an audience.
    Craft: the whole example fits one glance (<=72 chars, <=13 words)
    and mirrors the formula's scaffolding. Length is only a tiebreak.
    """
    formula, example = pair
    points = 0
    if re.findall(r"\[[^\]]+\]", formula) == SLOT_ORDER:
        points += 40
    if "[" not in example and example.startswith("Example: "):
        points += 10
    if "\u2014" in example and " ready." in example:
        points += 15
    if example.endswith("Send it?"):
        points += 15
    subject = example[len("Example: "):]
    if len(subject) <= 72 and len(subject.split()) <= 13:
        points += 15
    if any(word in subject for word in OBSERVABLE):
        points += 15
    if " for " in subject:
        points += 10
    if "  " in formula + example or "%" in formula + example:
        points -= 25
    return points - len(formula + example) / 1000.0


FORMULA, EXAMPLE = max(CANDIDATES, key=score)
ENTRY = FORMULA + "\n" + EXAMPLE + "\n"

MAX_CHARS = 280
MAX_WORDS = 40  # strictly under


def render():
    """Return the entry text, refusing anything outside the gate.

    Beyond size, this re-checks the shape the scorer promised: two
    labelled lines, the five slots only in the formula and in order,
    no leftover brackets in the example, and no double spaces -- so a
    malformed candidate can never ship even if it somehow scored top.
    """
    if not ENTRY.strip() or not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError("entry outside the 1..280 character gate")
    if len(ENTRY.split()) >= MAX_WORDS:
        raise ValueError("entry is not under 40 words")
    lines = ENTRY.strip().split("\n")
    if len(lines) != 2 or not lines[0].startswith("Formula: "):
        raise ValueError("entry must open with a labelled formula line")
    if not lines[1].startswith("Example: ") or "[" in lines[1]:
        raise ValueError("example must be filled in, with no slots left")
    if re.findall(r"\[[^\]]+\]", lines[0]) != SLOT_ORDER:
        raise ValueError("formula slots missing or out of order")
    if "  " in ENTRY:
        raise ValueError("entry contains a double space")
    return ENTRY


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(render())


if __name__ == "__main__":
    main()
