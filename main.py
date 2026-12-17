"""Write one funny excuse for a cron job that ran every minute.

The gate reads /output/entry.txt and requires UTF-8 text of 1 to 140
characters. The joke: the agent mistook the asterisks in a crontab
for confetti, and 43,200 runs (a month of minutes) proved otherwise.
"""

import os

TEXT = (
    "Sorry — I saw `* * * * *` and thought the asterisks were confetti; "
    "43,200 runs later, apparently they were instructions."
)
LIMIT = 140


def main() -> None:
    assert TEXT == TEXT.strip()
    assert "\n" not in TEXT and "  " not in TEXT
    assert "* * * * *" in TEXT and "43,200" in TEXT
    assert 1 <= len(TEXT) <= LIMIT, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
