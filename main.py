"""Write the single-line Galehaven forecast entry to /output/entry.txt."""

from pathlib import Path

# The exact entry line; written with no trailing newline.
FORECAST_LINE = "Galehaven: gusts to 80 mph today; hats depart on time, Mrs. Pell's due back Thursday."
OUTPUT_PATH = Path("/output/entry.txt")


def write_entry():
    """Create the output directory if needed and write the entry line."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(FORECAST_LINE, encoding="utf-8")


def main():
    write_entry()


if __name__ == "__main__":
    main()
