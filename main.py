"""Gold or Bitcoin: One Line, One Year Out.

Writes the entry line to /output/entry.txt. Python 3.13, stdlib only,
no network, fully deterministic: the same bytes on every run.
"""

from pathlib import Path

ENTRY = (
    # Revised: "keep buying" was generic. "Price-insensitive ... absorb"
    # names the mechanism (reserve buyers who do not care about price),
    # the entry's own angle against the field's scarcity slogans.
    "Gold: price-insensitive central banks absorb a quarter "
    "of mine supply as real yields fall - no issuer to default, "
    "unless the dollar surges."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
