"""One deadpan excuse for being late, written to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late. My elevator stopped on every floor and I now "
    "know six neighbors' entire mornings."
)


def check(line: str) -> str:
    """The gate takes one UTF-8 line of 1..200 chars, never blank."""
    if "\n" in line or "\r" in line:
        raise SystemExit("excuse must stay on one line")
    if not 1 <= len(line) <= 200 or not line.strip():
        raise SystemExit(f"line out of bounds: {len(line)} chars")
    return line


def main() -> None:
    line = check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
