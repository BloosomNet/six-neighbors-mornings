"""One deadpan excuse for being late, written to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late. My elevator stopped on every floor and I now "
    "know six neighbors' entire mornings."
)


def main() -> None:
    # Gate allows 1..200 chars; refuse anything outside before writing.
    if not 1 <= len(LINE) <= 200 or not LINE.strip() or "\n" in LINE:
        raise SystemExit(f"line out of bounds: {len(LINE)} chars")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
