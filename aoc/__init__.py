import argparse
import subprocess
import sys
from pathlib import Path

EDITIONS_DIR = Path(__file__).resolve().parent.parent / 'editions'


def latest_year() -> int:
    years = [int(path.name) for path in EDITIONS_DIR.iterdir() if path.name.isdigit()]

    if not years:
        sys.exit(f'No editions found in {EDITIONS_DIR}')

    return max(years)


def main() -> None:
    parser = argparse.ArgumentParser(
        prog='aoc',
        description='Run an Advent of Code solution with its input.txt',
    )
    parser.add_argument('args', type=int, nargs='+', metavar='[YEAR] DAY')
    parsed = parser.parse_args()

    match parsed.args:
        case [day]:
            year = latest_year()
        case [year, day]:
            pass
        case _:
            parser.error('expected: aoc [YEAR] DAY')

    day_dir = EDITIONS_DIR / str(year) / f'day{day:02d}'
    solution = day_dir / 'solution.py'
    input_file = day_dir / 'input.txt'

    if not solution.is_file():
        sys.exit(f'Solution not found: {solution}')

    if not input_file.is_file():
        sys.exit(f'Input not found: {input_file}')

    print(f'Running {year} day {day}...', flush=True)

    with input_file.open() as stdin:
        result = subprocess.run([sys.executable, solution], stdin=stdin, check=False)

    sys.exit(result.returncode)
