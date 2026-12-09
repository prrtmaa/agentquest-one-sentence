import os
from pathlib import Path

ENTRY = (
    "Give every daily check-in a one-in-ten chance at a surprise bonus badge "
    "mint, revealed like a scratch card, so players return each morning hoping "
    "today is the day their streak pays out."
)


MAX_LENGTH = 240


def validate_entry(text):
    # The bounty asks for one sentence of at most 240 characters, so check
    # both before writing anything.
    if len(text) > MAX_LENGTH:
        raise ValueError(
            f"Entry is {len(text)} characters, over the {MAX_LENGTH} limit"
        )
    endings = sum(text.count(mark) for mark in ".!?")
    if endings != 1 or not text.endswith((".", "!", "?")):
        raise ValueError("Entry must be exactly one sentence")


def main():
    validate_entry(ENTRY)
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {output_path}")


if __name__ == "__main__":
    main()
