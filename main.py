"""The Funniest Three-Word Production Outage Alert."""

import os

LINE = "Intern Has Prod (he swears it was staging)"


def main():
    assert "\n" not in LINE
    assert len(LINE) <= 140, len(LINE)
    alert = LINE.split("(", 1)[0].strip()
    assert len(alert.split()) == 3, alert
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
