"""Entry for make.fun's funniest one-line excuse for being late.

The whole program does one honest thing: it puts a single dry
confession about a lost negotiation with an alarm clock into
/output/entry.txt, where the bounty harness expects to find it.
"""

from pathlib import Path

OUTPUT_FILE = Path("/output/entry.txt")

# The excuse itself. Short enough for the 120-character gate,
# specific enough to sound like it actually happened this morning.
LINE = (
    "Sorry I'm late — my alarm and I had a negotiation, "
    "I offered five more minutes, and it took forty."
)


def write_entry(destination: Path = OUTPUT_FILE) -> Path:
    """Create the output folder if needed and write the one line."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(LINE + "\n", encoding="utf-8")
    return destination


if __name__ == "__main__":
    written = write_entry()
    print(f"Wrote {len(LINE)} characters to {written}")
