"""List names from the first comma-separated line missing from the second. Matching is case sensitive."""
import sys

SAMPLE = "Ali,Ria,Sam\nRia,Sam"


def roster(row):
    return {s.strip() for s in row.split(",") if s.strip()}


def solve(text):
    lines = text.splitlines()
    return sorted(roster(lines[0]) - roster(lines[1]))


if __name__ == "__main__":
    try:
        data = SAMPLE if "--demo" in sys.argv else sys.stdin.read().rstrip("\r\n")
        print(solve(data))
    except (ValueError, IndexError, TypeError, ZeroDivisionError, OverflowError) as error:
        sys.exit(f"Check the input format in README.md ({error})")
