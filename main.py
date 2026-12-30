"""One-line excuse from the bus that drove right past your stop."""

import os
from pathlib import Path

EXCUSE = "Sorry — I saw you waving, but the lady in seat 4B had just pulled my cord for the third time, so I had to pretend one of you was imaginary."


def main() -> None:
    assert 1 <= len(EXCUSE) <= 280, "excuse must be 1-280 characters"
    assert EXCUSE == EXCUSE.strip(), "excuse must not have surrounding whitespace"
    assert EXCUSE.count(".") == 1 and EXCUSE.endswith("."), "excuse must be one sentence"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
