"""Cat Resignation Letter entry: one line, at most 25 words.

The formal memo treats the cat's whole life as employment terms:
unpaid overtime yowling, litter-box conditions, and the red dot
that management has never once caught.
"""
from pathlib import Path

SALUTATION = "Dear human, I resign:"
GRIEVANCES = "the 6 a.m. yowling was overtime, the litter box unpaid"
FINAL_STRAW = "and the red dot is still at large"

LINE = f"{SALUTATION} {GRIEVANCES}, {FINAL_STRAW}."
WORD_LIMIT = 25


def formally_resigned(text: str) -> str:
    """A single short memo that still reads like a resignation."""
    if len(text.split()) > WORD_LIMIT:
        raise ValueError(f"memo is {len(text.split())} words, limit 25")
    if "resign" not in text.lower():
        raise ValueError("a resignation must actually resign")
    if "\n" in text.strip():
        raise ValueError("the cat leaves one line on the counter")
    return text


def leave_on_counter(text: str) -> Path:
    """Place the memo in the judge folder or a local stand-in."""
    for folder in (Path("/output"), Path("output")):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            memo = folder / "entry.txt"
            memo.write_text(text + "\n", encoding="utf-8")
            return memo
        except OSError:
            continue
    raise OSError("no writable folder for the resignation memo")


if __name__ == "__main__":
    memo = formally_resigned(LINE)
    print(leave_on_counter(memo))
    print(memo)
