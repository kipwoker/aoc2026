# Advent of Code 2026 (Python)

One module per puzzle day plus a small runner. Standard library only, no dependencies.

## Layout

```
aoc.py                 runner / scaffolder (the only file you need to remember)
solutions/
  _template.py         template used by `new`
  day00.py             demo day, shows the shape of a solution
  dayNN.py             one per puzzle
inputs/
  dayNN.txt            puzzle input for that day
```

## Quick start

```bash
python aoc.py new 1            # create solutions/day01.py (+ empty inputs/day01.txt)
python aoc.py run 1            # run day 1 on the real input
python aoc.py run 1 --example  # run day 1 on the sample text
python aoc.py test             # check every day's example answers
python aoc.py list             # what exists, which inputs are present, which parts run
python aoc.py                  # run today's day
python aoc.py run all          # run everything on real inputs
```

`python aoc.py 1` also works as shorthand for `run 1`.

## Adding a day

`solutions/day01.py` is all you need to touch:

```python
EXAMPLE = """\
1000
2000
"""

EXAMPLE_PART1 = 3000
EXAMPLE_PART2 = 4000


def part1(data: str):
    return sum(int(line) for line in data.splitlines())


def part2(data: str):
    ...
```

- `part1` / `part2` get the input as one string, trailing newline removed. Use
  `data.splitlines()`, `data.split("\n\n")`, etc.
- `EXAMPLE` is the small sample from the puzzle statement; `EXAMPLE_PART1` /
  `EXAMPLE_PART2` are its known answers. `python aoc.py test` fails if a part
  returns something else, so it catches parser bugs before you read a wrong
  real answer. Leave an expected value as `None` if the sample does not cover
  that part.
- The runner prints each part's answer and how long it took.

## Inputs

`new` creates an empty `inputs/dayNN.txt`; paste the puzzle input in there.
Running a day whose input file is missing or empty stops with a reminder of the
path to fill.

