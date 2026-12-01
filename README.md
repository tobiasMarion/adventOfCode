# Advent of Code

My solutions to [Advent of Code](https://adventofcode.com/).

## Structure

```
editions/
└── <year>/
    └── day<NN>/
        ├── solution.py
        └── input.txt   # not committed
```

## Running

```sh
python editions/2026/day01/solution.py < editions/2026/day01/input.txt
```

## Code quality

Type checking with [Pyright](https://github.com/microsoft/pyright) (strict) and linting/formatting with [Ruff](https://docs.astral.sh/ruff/):

```sh
uv sync
uv run ruff format .
uv run ruff check .
uv run pyright
```

## Inputs

Puzzle inputs are not included in this repository, [as requested by the Advent of Code author](https://adventofcode.com/about#faq_copying). Grab yours from the site and save it as `input.txt` in the day's folder.
