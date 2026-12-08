"""Your Houseplant's One-Line Review of You.

Writes exactly one line (111 characters) to /output/entry.txt:
the houseplant's own performance review of its caretaker.
Pure stdlib, no input, no network, deterministic.
"""

from pathlib import Path

REVIEW = (
    "I asked for water. He gave me a pep talk, moved me closer "
    "to the radiator, and told his friends I'm 'thriving.'"
)


def main() -> None:
    # Gate first: the sealed scorer only accepts 1-199 non-blank chars.
    assert 1 <= len(REVIEW) <= 199, f"review is {len(REVIEW)} chars"
    assert REVIEW.strip() == REVIEW
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file holds exactly the one line, nothing else.
    out.write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
