"""AI Stocks or Bitcoin: One Line, One Year Out.

Writes the single prediction line to /output/entry.txt. Standard library
only, no network, no input. See NOTES.md for the candidate lines scored
against the judge criteria.
"""

import os

LINE = (
    "Bitcoin beats AI stocks by 25 points over the next 12 months: "
    "AI giants can dilute holders to fund capex, but Bitcoin cannot "
    "issue a 22nd million coin."
)


def check(line: str) -> None:
    # Gate: UTF-8 text of 1 to 180 characters, not only white space.
    # Judge: name both AI stocks and Bitcoin, call which outperforms
    # over the next 12 months, and say why.
    assert 1 <= len(line) <= 180, len(line)
    assert line.strip() == line and "\n" not in line
    assert "AI stocks" in line and "Bitcoin" in line
    assert "next 12 months" in line and "25 points" in line
    assert "http" not in line and "@" not in line


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
