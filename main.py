"""Cold-email subject-line formula: writes one line to /output/entry.txt."""

import os

LINE = ("Formula: [Name], [specific result] for [their team] in [timeframe]? "
        "Example: Maya, 11 extra demos for Northwind's SDRs this month?")


def main():
    line = LINE.strip()
    assert "\n" not in line, "the entry must be exactly one line"
    assert len(line.split()) < 40, "formula plus example must stay under 40 words"
    assert 1 <= len(line) <= 280, "the entry must fit the 280-character cap"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
