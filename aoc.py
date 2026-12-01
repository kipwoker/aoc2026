#!/usr/bin/env python3
"""Runner and scaffolding for the Advent of Code solutions in this repo.

    python aoc.py                # run the current day
    python aoc.py run 3          # run day 3 on the puzzle input
    python aoc.py run 3 --example
    python aoc.py run all
    python aoc.py test           # check example answers for every day
    python aoc.py new 7          # scaffold day 7
    python aoc.py list

A solution is just solutions/dayNN.py exposing `part1(data)` and `part2(data)`;
see solutions/day00.py for a complete example.
"""
from __future__ import annotations

import argparse
import importlib
import sys
import time
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOLUTIONS_DIR = ROOT / "solutions"
INPUTS_DIR = ROOT / "inputs"
TEMPLATE = SOLUTIONS_DIR / "_template.py"

#: Puzzle year, used for the URLs in newly scaffolded modules.
YEAR = 2026

sys.path.insert(0, str(ROOT))


# --------------------------------------------------------------------------- #
# Solutions
# --------------------------------------------------------------------------- #
def day_id(day: int) -> str:
    return f"day{day:02d}"


def available_days() -> list[int]:
    """Every day that has a solution module, sorted."""
    days = []
    for path in SOLUTIONS_DIR.glob("day*.py"):
        suffix = path.stem[3:]
        if suffix.isdigit():
            days.append(int(suffix))
    return sorted(days)


def load_day(day: int):
    path = SOLUTIONS_DIR / f"{day_id(day)}.py"
    if not path.is_file():
        raise SystemExit(
            f"Day {day} has no solution file ({path.relative_to(ROOT)}).\n"
            f"Create one with:  python aoc.py new {day}"
        )
    return importlib.import_module(f"solutions.{day_id(day)}")


def default_day() -> int:
    """Today's puzzle during December, otherwise the most recent solution."""
    today = date.today()
    days = available_days()
    if today.month == 12 and today.day in days:
        return today.day
    return days[-1] if days else 1


# --------------------------------------------------------------------------- #
# Input
# --------------------------------------------------------------------------- #
def input_path(day: int) -> Path:
    return INPUTS_DIR / f"{day_id(day)}.txt"


def has_input(day: int) -> bool:
    path = input_path(day)
    return path.is_file() and path.stat().st_size > 0


def read_input(day: int) -> str:
    path = input_path(day)
    if not has_input(day):
        raise SystemExit(
            f"No puzzle input for day {day} ({path.relative_to(ROOT)}).\n"
            f"Paste the puzzle input into that file, then run again."
        )
    return path.read_text(encoding="utf-8").rstrip("\n")


# --------------------------------------------------------------------------- #
# Commands
# --------------------------------------------------------------------------- #
def run_day(day: int, example: bool = False, part: int | None = None) -> int:
    module = load_day(day)
    if example:
        data = getattr(module, "EXAMPLE", "") or ""
        if not data:
            raise SystemExit(f"Day {day} has no EXAMPLE text yet.")
        source = "example"
    else:
        data = read_input(day)
        source = "puzzle input"

    print(f"Day {day:02d}  [{source}, {len(data.splitlines())} lines]")
    produced_answer = False
    for number in [part] if part else [1, 2]:
        func = getattr(module, f"part{number}", None)
        if not callable(func):
            print(f"  part{number}: missing")
            continue
        started = time.perf_counter()
        try:
            answer = func(data)
        except NotImplementedError:
            print(f"  part{number}: not implemented")
            continue
        elapsed = (time.perf_counter() - started) * 1000
        print(f"  part{number}: {answer}   ({elapsed:.1f} ms)")
        produced_answer = True
    print()
    return 0 if produced_answer else 1


def check_day(day: int) -> int:
    """Compare the module's EXAMPLE answers with EXAMPLE_PART1/EXAMPLE_PART2."""
    module = load_day(day)
    example = getattr(module, "EXAMPLE", "") or ""
    failures = 0
    checks = 0
    for number in (1, 2):
        expected = getattr(module, f"EXAMPLE_PART{number}", None)
        func = getattr(module, f"part{number}", None)
        if expected is None or not callable(func):
            continue
        if not example:
            print(f"  day{day:02d} part{number}: FAIL  EXAMPLE is empty but EXAMPLE_PART{number} is set")
            failures += 1
            continue
        checks += 1
        started = time.perf_counter()
        try:
            actual = func(example)
        except Exception as exc:  # keep the suite going for the other days
            print(f"  day{day:02d} part{number}: FAIL  {type(exc).__name__}: {exc}")
            failures += 1
            continue
        elapsed = (time.perf_counter() - started) * 1000
        if actual == expected:
            print(f"  day{day:02d} part{number}: ok    {actual!r}   ({elapsed:.1f} ms)")
        else:
            print(f"  day{day:02d} part{number}: FAIL  expected {expected!r}, got {actual!r}")
            failures += 1
    if checks == 0 and failures == 0:
        print(f"  day{day:02d}: no example checks (set EXAMPLE and EXAMPLE_PART1/PART2)")
    return failures


def scaffold(day: int, force: bool = False) -> int:
    if day < 1:
        raise SystemExit("Day numbers start at 1.")
    path = SOLUTIONS_DIR / f"{day_id(day)}.py"
    if path.exists() and not force:
        raise SystemExit(f"{path.relative_to(ROOT)} already exists (use --force to overwrite).")

    template = TEMPLATE.read_text(encoding="utf-8")
    body = (
        template.replace("{{day}}", f"{day:02d}")
        .replace("{{day_number}}", str(day))
        .replace("{{year}}", str(YEAR))
    )
    path.write_text(body, encoding="utf-8")
    print(f"  created {path.relative_to(ROOT)}")

    INPUTS_DIR.mkdir(exist_ok=True)
    target = input_path(day)
    if not target.exists():
        target.write_text("", encoding="utf-8")
        print(f"  created {target.relative_to(ROOT)}")

    print(f"\nNext: edit {path.relative_to(ROOT)}, then run  python aoc.py run {day}")
    return 0


def list_days() -> int:
    days = available_days()
    if not days:
        print("No solution files yet. Start one with:  python aoc.py new 1")
        return 0
    print(f"{'day':<4} {'input':<6} {'example':<8} parts")
    for day in days:
        try:
            module = load_day(day)
            parts = [str(n) for n in (1, 2) if callable(getattr(module, f"part{n}", None))]
            example = "yes" if getattr(module, "EXAMPLE", "") else "no"
        except Exception as exc:
            parts, example = [f"import error: {exc}"], "-"
        print(
            f"{day:<4} {'yes' if has_input(day) else 'no':<6} {example:<8} "
            f"{', '.join(parts) if parts else '-'}"
        )
    return 0


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="aoc.py",
        description="Run and scaffold Advent of Code solutions.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "examples:\n"
            "  python aoc.py                 run today's day\n"
            "  python aoc.py run 3 --example run day 3 on its EXAMPLE text\n"
            "  python aoc.py run all         run every day on real inputs\n"
            "  python aoc.py test            check all example answers\n"
            "  python aoc.py new 3           scaffold day 3\n"
        ),
    )
    sub = parser.add_subparsers(dest="command")

    run = sub.add_parser("run", help="run a day's solution")
    run.add_argument("day", nargs="?", help="day number, or 'all' (default: today)")
    run.add_argument("--example", action="store_true", help="use the module's EXAMPLE instead of the puzzle input")
    run.add_argument("--part", type=int, choices=(1, 2), help="run only one part")

    test = sub.add_parser("test", help="check example answers")
    test.add_argument("days", nargs="*", help="day numbers (default: all)")

    new = sub.add_parser("new", help="scaffold a new day")
    new.add_argument("day", type=int)
    new.add_argument("--force", action="store_true", help="overwrite an existing solution file")

    sub.add_parser("list", help="show days, inputs and implemented parts")
    return parser


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0].isdigit():  # `python aoc.py 3` means `run 3`
        argv.insert(0, "run")
    if not argv:
        argv = ["run", str(default_day())]

    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "run":
        if args.day == "all":
            days = available_days()
            if not days:
                raise SystemExit("No solutions yet. Start one with:  python aoc.py new 1")
            status = 0
            for day in days:
                status = max(status, run_day(day, example=args.example, part=args.part))
            return status
        day = int(args.day) if args.day else default_day()
        return run_day(day, example=args.example, part=args.part)

    if args.command == "test":
        days = [int(d) for d in args.days] or available_days()
        if not days:
            raise SystemExit("No solutions yet. Start one with:  python aoc.py new 1")
        failures = sum(check_day(day) for day in days)
        print()
        if failures:
            print(f"{failures} example check(s) failed.")
            return 1
        print("All example checks passed.")
        return 0

    if args.command == "new":
        return scaffold(args.day, force=args.force)

    if args.command == "list":
        return list_days()

    parser.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
