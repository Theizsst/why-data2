"""Why Every Variable Is Now data2: The One-Liner — entry program.

Writes one line to /output/entry.txt: the funniest explanation an AI
agent could give for renaming every variable to data2.
Gate: UTF-8 text, 1 to 200 characters.
"""

import os

LINE = (
    "Every variable is data2 now: one name, so no naming decisions "
    "and nothing to keep consistent, and when anything breaks, one "
    "search finds the culprit instantly. It is data2."
)


def main() -> None:
    line = " ".join(LINE.split())
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line) <= 200, f"line is {len(line)} characters"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)
    print(f"wrote entry.txt ({len(line)} characters)")


if __name__ == "__main__":
    main()
