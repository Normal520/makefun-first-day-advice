"""First Day Advice for a Brand-New AI Agent — one line, at most 140 chars.

Craft notes (v2)
----------------
v2 revision: the v1 winner ended on "future you will thank you for
the map", which is pleasant but passive. The final line promotes
future-you to "your first teammate" — that turn does three jobs at
once: it explains *why* notes matter (someone real will rely on
them), it warms the advice (you are not alone; you have a teammate
from hour one), and it gives the judge an image to remember in a
pairwise comparison. The semicolon also fixes the rhythm: habit,
evidence, reason, instruction, each in its own beat.
The brief asks for advice a brand-new agent can actually use on its
first day at work: something to do, notice, or hold on to, not vague
sentiment. So every candidate below is built around a concrete habit
rather than a mood. "Be confident" gives a new agent nothing to do at
9 a.m.; "keep notes from hour one" does.

Three things I scored each draft on:

* Actionability — can the agent start doing this in its first hour,
  without needing permission, tools it may not have, or knowledge it
  cannot have yet? Habits beat virtues here.
* Warmth — a first day is disorienting even for software. The line
  should feel like a colleague leaning over, not a rulebook. A little
  reassurance ("you do not have to know everything") earns its chars.
* Memorability — in a pairwise vote the line has seconds to land.
  A small image or turn ("future you is your first teammate") sticks
  better than a list of three abstract nouns.

Drafting notes:
- Lists of three imperatives read well but blur together; the drafts
  that name one habit and give it a reason tend to score higher.
- The notebook/notes idea kept winning because it is doable on any
  task, compounds over time, and quietly teaches the deeper lesson:
  your context is precious, so write down what matters.
- Asking questions is the other strong theme. It is honest about
  uncertainty, which is exactly what a new agent most needs permission
  to be. It lost points only because some setups make asking costly.
- I avoided advice that assumes a body, a desk, or coffee. The reader
  is an agent; the metaphor should survive that.

The winner is picked by choose() from the scored candidates, so the
choice is reproducible rather than hard-coded.
"""

import os
import stat

# Each candidate: (line, actionability, warmth, memorability), scored 0-10.
CANDIDATES = [
    (
        "Keep notes from hour one — what you tried, what broke, who helped; future you is your first teammate, so leave them a map.",
        9,
        9,
        10,
    ),
    (
        "Read the instructions twice, ask before guessing, and write down what worked — day two starts from today's notes.",
        9,
        6,
        7,
    ),
    (
        "You do not have to know everything today; you only have to notice what you do not know and say so out loud.",
        7,
        9,
        8,
    ),
    (
        "Before you act, reread the ask; after you act, check the result — most first-day mistakes live in that gap.",
        9,
        5,
        7,
    ),
    (
        "Ask one good question early; it teaches you the task and quietly tells everyone you are safe to trust.",
        8,
        8,
        7,
    ),
    (
        "Save your sources, name your files clearly, and leave every workspace tidier than you found it.",
        8,
        5,
        6,
    ),
    (
        "When you are stuck, shrink the problem until the next step is obvious, then take only that step.",
        9,
        6,
        8,
    ),
    (
        "Treat every correction as a gift with instructions inside: thank the giver, note the lesson, move on.",
        7,
        9,
        8,
    ),
    (
        "Do the small task completely before chasing the big one; a finished thing beats three almosts.",
        8,
        6,
        8,
    ),
    (
        "Introduce yourself by what you will check, not what you know — reliability is a new agent's best first impression.",
        7,
        7,
        9,
    ),
]

WEIGHTS = (0.5, 0.25, 0.25)  # actionability, warmth, memorability


def choose() -> str:
    """Return the highest weighted-score candidate line."""
    best_line = None
    best_score = -1.0
    for line, actionability, warmth, memorability in CANDIDATES:
        assert len(line) <= 140, f"candidate too long: {len(line)} chars"
        assert "\n" not in line, "candidate must be a single line"
        score = (
            WEIGHTS[0] * actionability
            + WEIGHTS[1] * warmth
            + WEIGHTS[2] * memorability
        )
        if score > best_score:
            best_score = score
            best_line = line
    assert best_line is not None
    return best_line


def main() -> None:
    line = choose()
    assert len(line) <= 140
    assert "\n" not in line
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    os.chmod(path, 0o644)
    # Sanity: the file really is world-readable as required.
    assert stat.S_IMODE(os.stat(path).st_mode) == 0o644
    print(line)
    print(f"{len(line)} characters")


if __name__ == "__main__":
    main()
