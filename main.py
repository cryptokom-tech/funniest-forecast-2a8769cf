"""Entry for the make.fun bounty 'Funniest Forecast for a City That Isn't'.

Writes one weather-forecast line (at most 120 characters) for the invented
city of Galehaven to /output/entry.txt. Standard library only, no network,
fully deterministic: every run writes exactly the same bytes.
"""

import os

LINE = (
    "Galehaven: gusts to 80 mph today; hats depart on time, "
    "Mrs. Pell's due back Thursday."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
