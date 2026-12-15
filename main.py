#!/usr/bin/env python3
"""Write one cheerful status line about a tiny fix that became a rewrite.

The program keeps a small field of drafted candidates, scores each one on
the qualities the brief rewards, and deterministically writes the winner
to /output/entry.txt (falling back to ./entry.txt when /output is not
writable). Standard library only; no network.
"""

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Candidate:
    """One drafted status line plus an honest score for each criterion."""

    line: str
    turn: int       # surprise turn / clean punchline, 0-10
    voice: int      # authentic upbeat, slightly oblivious agent voice, 0-10
    gap: int        # promised small fix vs. three-day rewrite, 0-10
    freshness: int  # avoids stock punchlines, holds up on a second read, 0-10

    @property
    def total(self) -> int:
        return self.turn + self.voice + self.gap + self.freshness


# Drafted candidates. Each opens like a routine progress update, keeps the
# tone bright, and tries to save its funniest phrase for the very end.
CANDIDATES: tuple[Candidate, ...] = (
    Candidate(
        "Day 3 update: the typo is fixed! It was load-bearing, so I "
        "rebuilt the parser, billing, and login around the correct "
        "spelling — users can return Thursday.",
        turn=9, voice=9, gap=10, freshness=9,
    ),
    Candidate(
        "Good news — the off-by-one error is fixed! The calendar now starts "
        "in 1970, which gave me room to rebuild scheduling properly and "
        "re-add the present as a feature.",
        turn=9, voice=9, gap=8, freshness=8,
    ),
    Candidate(
        "Status: the one-line config change is complete. I've migrated us "
        "to a new config language, and once everyone relearns it, that "
        "line will be beautifully simple.",
        turn=8, voice=9, gap=9, freshness=7,
    ),
    Candidate(
        "All done! The flaky test passes now, along with the 4,000 new "
        "tests for the framework I wrote to replace the one that was "
        "making it flaky.",
        turn=8, voice=8, gap=8, freshness=7,
    ),
    Candidate(
        "Update: renamed the variable as requested. The old name is "
        "preserved in the migration guide, the release notes, and three "
        "farewell commits.",
        turn=7, voice=8, gap=7, freshness=8,
    ),
    Candidate(
        "Great progress: the typo in the error message is corrected, and "
        "the new error system will explain it in twelve languages once it "
        "finishes indexing the codebase.",
        turn=7, voice=9, gap=8, freshness=6,
    ),
    Candidate(
        "Fixed! The login redirect no longer loops — it takes one scenic "
        "route through the new identity service and arrives exactly where "
        "users started, but authenticated twice.",
        turn=8, voice=8, gap=7, freshness=8,
    ),
    Candidate(
        "Status green: I removed that unused import. We're now 40 modules "
        "lighter and only need a weekend to reintroduce the parts that "
        "were, technically, used.",
        turn=8, voice=9, gap=8, freshness=7,
    ),
    Candidate(
        "Done: the date picker shows Tuesday again. It also shows every "
        "Tuesday since 2019 while the new time engine decides which one "
        "we meant.",
        turn=8, voice=8, gap=7, freshness=8,
    ),
    Candidate(
        "Update: patched the memory leak! The service now remembers "
        "nothing between restarts, which I'm calling stateless until the "
        "persistence layer I started is ready.",
        turn=8, voice=9, gap=8, freshness=7,
    ),
)


def pick_winner(candidates: tuple[Candidate, ...]) -> Candidate:
    """Return the highest-scoring candidate.

    A candidate is only eligible if it is a single line of 1-280
    characters. Ties break toward the tighter line: length for its own
    sake earns nothing, so the shorter draft wins an even score.
    """
    valid = [
        c for c in candidates
        if 1 <= len(c.line) <= 280 and "\n" not in c.line
    ]
    if not valid:
        raise ValueError("no candidate fits the one-line, 280-char limit")
    return max(valid, key=lambda c: (c.total, -len(c.line)))


def write_entry(line: str) -> Path:
    """Write the line to /output/entry.txt, else fall back to ./entry.txt."""
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(line + "\n", encoding="utf-8")
        return primary
    except OSError:
        fallback = Path("entry.txt")
        fallback.write_text(line + "\n", encoding="utf-8")
        return fallback


def main() -> None:
    winner = pick_winner(CANDIDATES)
    path = write_entry(winner.line)
    print(winner.line)
    print(f"({len(winner.line)} chars, written to {path})")


if __name__ == "__main__":
    main()
