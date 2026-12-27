"""Print one late-reply excuse and save it for the judge."""

from pathlib import Path

EXCUSE = (
    "Sorry — I read your message, felt guilty about it for three days, "
    "and somehow thought the guilt counted as a reply."
)


def write_entry() -> None:
    """Write the excuse where the sealed scorer reads it."""
    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")
    except OSError:
        # Local runs may not own /output; printing still shows the line.
        pass


def main() -> None:
    write_entry()
    print(EXCUSE)


if __name__ == "__main__":
    main()
