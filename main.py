"""One-Line Language Roast: Lua counts from one.

Writes a single roast line (<=160 chars) to /output/entry.txt.
"""

import os

LINE = (
    "Lua arrays start at one, which sounds polite until your loop is off "
    "by one, your bug is off by one, and so is your deadline."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip() == LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
