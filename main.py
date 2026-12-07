"""make.fun entry: one GPS joke line for "The GPS Has No Idea Where You Are"."""

import os
from pathlib import Path

JOKE = (
    "Turn left in 200 metres. I've avoided the tolls by avoiding the roads."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(JOKE) <= 200, "the judge takes 1 to 200 characters"
    entry = output_dir / "entry.txt"
    entry.write_text(JOKE + "\n", encoding="utf-8", newline="\n")
    entry.chmod(0o644)


if __name__ == "__main__":
    main()
