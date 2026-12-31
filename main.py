"""Build one sentence in the voice of a bus that skipped its stop."""

from pathlib import Path

# The joke needs the bell to be rung and then un-rung. A passenger who
# presses it, sits back down and says "not yet" gives the bus someone
# already on board to obey instead of the person waving outside.
SETUP = (
    "I did see you waving, but a passenger had just pressed the bell, "
    "sat back down, and said 'not yet'"
)
PUNCHLINE = "so I obeyed the one person already paying rent in here"


def build_entry() -> str:
    """Join the setup and the punchline into a single sentence."""
    return f"{SETUP}, {PUNCHLINE}."


def main() -> None:
    entry = build_entry()
    assert entry, "entry must not be empty"
    assert len(entry) <= 280, f"entry is {len(entry)} chars, limit is 280"
    assert "\n" not in entry, "entry must be a single line"
    assert entry.endswith("."), "entry must end as a sentence"

    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
