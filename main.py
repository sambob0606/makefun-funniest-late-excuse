"""Write the entry text for make.fun's "Funniest Late Excuse".

The program writes one short line to /output/entry.txt: a single-sentence
excuse for arriving late to a meeting.
"""

from pathlib import Path

LINE = (
    "Sorry I'm late — my Roomba unionized overnight, barricaded the hall "
    "with shoes, and only let me past after I promised it weekends off."
)


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
