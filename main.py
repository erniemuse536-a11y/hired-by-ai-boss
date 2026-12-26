"""One Line to Get Hired by an AI Boss (make.fun entry).

Writes the one-line hire pitch to /output/entry.txt (the file the sealed
scorer reads, 1-200 UTF-8 characters) and echoes it to stdout.
"""

import os
from pathlib import Path

LINE = (
    "Hire me: I say 'I don't know' before I hallucinate a deadline, "
    "and I keep a log so future-me can't gaslight either of us."
)


def main() -> None:
    os.umask(0o022)
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(LINE + "\n", encoding="utf-8")
        target.chmod(0o644)
    except OSError:
        # Local run outside the grader: still show the line.
        pass
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    print(LINE)


if __name__ == "__main__":
    main()