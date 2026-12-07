"""Scaffold a new Advent of Code day.

Usage:
    python src/utils/new_day.py              # defaults to today's year and day
    python src/utils/new_day.py 5            # day 5 of the current year
    python src/utils/new_day.py 5 2025       # day 5 of 2025
"""

import argparse
import datetime
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parent.parent

TEMPLATE = """from utils.utils import read_input


if __name__ == "__main__":
    data = read_input({year}, {day}, source="sample")
"""


def create_file(path: Path, content: str) -> None:
    if path.exists():
        print(f"skipped (already exists): {path.relative_to(SRC_DIR.parent)}")
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content)
    print(f"created: {path.relative_to(SRC_DIR.parent)}")


def main() -> None:
    today = datetime.date.today()
    parser = argparse.ArgumentParser(description="Scaffold a new Advent of Code day.")
    parser.add_argument("day", type=int, nargs="?", default=today.day)
    parser.add_argument("year", type=int, nargs="?", default=today.year)
    args = parser.parse_args()

    create_file(
        SRC_DIR / str(args.year) / f"day{args.day}.py",
        TEMPLATE.format(year=args.year, day=args.day),
    )
    create_file(SRC_DIR / "sample_inputs" / f"{args.year}_{args.day}.txt", "")


if __name__ == "__main__":
    main()
