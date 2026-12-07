"""Write the one-line Wi-Fi password punchline to the grader output."""

import os
from pathlib import Path

LINE = "BandwidthIsFineMyCommitmentIsNot"


def output_path() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    base = Path(override) if override else Path("/output")
    return base / "entry.txt"


def main() -> None:
    if not 1 <= len(LINE) <= 120:
        raise ValueError("entry line must fit the 120-character gate")
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
