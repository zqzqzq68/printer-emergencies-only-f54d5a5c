"""Write this printer's one-line excuse to the entry file."""

from pathlib import Path


EXCUSE = (
    "I printed 43 tax pages fine, then jammed on page 44: your stapled, "
    "coffee-warped 'URGENT' sheet proved you only visit me in emergencies, "
    "never with toner."
)


def main() -> None:
    """Create /output when needed and store exactly one line of text."""
    if not 1 <= len(EXCUSE) <= 160:
        raise ValueError("the excuse must contain between 1 and 160 characters")
    if "\n" in EXCUSE or "\r" in EXCUSE:
        raise ValueError("the excuse must be a single line")

    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
