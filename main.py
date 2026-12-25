"""One-line prediction about everyday life in 2030, at most 180 characters.

Writes the champion line from line.py to /output/entry.txt after
checking the gate rules: 1-180 characters, single line, English,
on subject (everyday life in 2030), with the concrete fridge detail.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from line import LINE

MAX_CHARS = 180  # gate limit from kit/RULES.txt


def check(line: str) -> None:
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    assert "\n" not in line and line.strip() == line
    assert line.isascii(), line
    # One sentence, readable at a glance: bounded word count and a
    # single terminal period, so the prediction stays one line.
    words = line.split()
    assert 15 <= len(words) <= 30, len(words)
    assert line.count(".") == 1 and line.endswith("."), line
    # Punchline must land at the very end, per the judge brief.
    assert line.endswith("up by dessert."), line
    for required in ("In 2030", "fridge", "cake at midnight",
                     "health insurance premium"):
        assert required in line, required
    # Cause before consequence: the midnight cake must appear before
    # the premium rises, or the joke's logic reads backwards.
    assert line.index("cake at midnight") < line.index("premium"), line


def main() -> None:
    check(LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
