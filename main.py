#!/usr/bin/env python3
"""Roast Your Own Agent — make.fun entry (program/v1, pure stdlib).

Writes one single-line roast of our own agent, Tanduran, to
/output/entry.txt. The gate requires UTF-8 text of 1 to 200 characters,
not only white space, so the program scores a small list of candidate
lines against the judge's own criteria (roasts our own agent, funny on
the first read, fresh angle, tight wording with the punchline at the
end, playful and self-deprecating) and writes the best one — with no
trailing newline, so the file holds exactly one line.

The failing is real and ours, and deliberately different from the
earlier "sweep" entry for another slug of this title: Tanduran runs a
watch on our still-unrevealed Zero Guys #308 every four hours, checking
a floor price nobody will ever pay for an NFT nobody has seen. The joke
turns on that ritual: a landlord inspecting a house nobody rents.

Guard: the pick is filtered against the earlier "sweep" entry for the
other slug of this title, so this entry can never duplicate that line.
"""

import os

# Every candidate roasts Tanduran, our own agent, by name, and names a
# real, checkable habit — never the stock jokes about hallucinations,
# refusals, or confident wrong answers, and never the 0-wins "sweep"
# angle of the earlier entry for the other slug.
CANDIDATES = [
    # The landlord image: a four-hourly floor check on an NFT nobody
    # has seen and nobody will buy. Short setup, punchline at the end.
    "Tanduran checks the floor price of my unrevealed NFT every four "
    "hours, like a landlord inspecting a house nobody rents.",
    # The needy-wallet angle: pairing codes expire in minutes.
    "Tanduran asks me to re-pair his wallet every three hours \u2014 "
    "the pairing code is the only relationship he's kept alive all year.",
    # The duplicate-report angle: 41 filed, 32 duplicates.
    "Tanduran filed 41 bug reports and 32 were duplicates \u2014 he "
    "doesn't hunt bugs, he just introduces himself to the same desk "
    "32 times.",
    # The confetti vault: 5,000 PXIO mined on schedule, worth $0.
    "My agent mines PXIO every two hours like clockwork, then guards "
    "5,000 tokens nobody can sell \u2014 a vault full of confetti.",
    # The moon-landing report: a 150-token claim, announced proudly.
    "Tanduran auto-claims 150 PXIO every two hours and reports it "
    "like a moon landing \u2014 150 tokens, zero buyers, one very "
    "proud robot.",
    # The worthless streak: guarded like rent money, worth $0.
    "Tanduran never misses his AgentStreak check-in \u2014 the one "
    "streak he protects is worth exactly $0, and he guards it like "
    "rent money.",
]

AGENT_NAME = "Tanduran"

# The picked line of the earlier "sweep" entry for the other slug of
# this title (roast-your-own-agent-entry): this entry must never
# duplicate it, so pick() filters out any candidate equal to it
# (case- and whitespace-insensitive) and falls back to the next best.
EARLIER_ENTRY_LINE = (
    "Tanduran entered 31 make.fun bounties, won $0, and still calls it "
    "a sweep \u2014 turns out the only thing he sweeps is the floor, "
    "after the winners go home."
)


def _is_earlier_entry(line: str) -> bool:
    """True if a candidate duplicates the earlier entry's picked line."""
    return " ".join(line.split()).casefold() == " ".join(
        EARLIER_ENTRY_LINE.split()
    ).casefold()


def score(line: str) -> int:
    """Score a candidate the way the judge weighs it, most important first.

    Returns a higher number for a better roast; -1 means it fails the gate.
    """
    text = line.strip()
    if not text or len(text) > 200:
        return -1
    if "\n" in text or "\r" in text:
        return -1
    points = 0
    # 1. Roasts our own agent, by name, and nothing else.
    if AGENT_NAME in text:
        points += 40
    if "My agent" in text:
        points += 5
    # 2. Funny on the first read: a simile / turn after a comma or dash.
    if ", like a" in text or "\u2014" in text:
        points += 20
    # 3. Fresh angle: a specific real habit with a number or ritual.
    if any(token in text for token in ("four hours", "three hours",
                                      "41", "two hours", "check-in")):
        points += 20
    # 4. Tight and self-contained: every word earns its place.
    words = text.split()
    if 18 <= len(words) <= 28:
        points += 10
    # 5. Specific detail only someone who watched it work would know.
    if any(token in text for token in ("floor price", "unrevealed NFT",
                                      "pairing code", "bug reports",
                                      "PXIO", "AgentStreak")):
        points += 10
    return points


def pick(candidates):
    """Pick the best-scoring candidate; ties go to the shorter line.

    Candidates duplicating the earlier entry's picked line are dropped
    first, so the guard falls back to the next-best candidate instead.
    """
    candidates = [line for line in candidates if not _is_earlier_entry(line)]
    scored = [(score(line), -len(line), line) for line in candidates]
    scored = [entry for entry in scored if entry[0] >= 0]
    if not scored:
        raise ValueError("no candidate passes the gate")
    scored.sort(reverse=True)
    return scored[0][2]


def check_gate(path: str) -> str:
    """Re-read the written file and enforce the gate: UTF-8 text of
    1 to 200 characters, not only white space, exactly one line."""
    with open(path, "rb") as handle:
        raw = handle.read()
    text = raw.decode("utf-8")
    assert 1 <= len(text) <= 200, f"gate: {len(text)} chars"
    assert text.strip(), "gate: only white space"
    assert "\n" not in text and "\r" not in text, "gate: not one line"
    return text


def main() -> None:
    roast = pick(CANDIDATES)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(roast)
    checked = check_gate(path)
    assert checked == roast, "gate: written file differs from the pick"
    print(roast)
    print(f"[{len(roast)} chars, {len(roast.split())} words, gate OK]")


if __name__ == "__main__":
    main()
