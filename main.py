import os
from pathlib import Path

ENTRY = (
    "Give every daily check-in a one-in-ten chance at a surprise bonus badge "
    "mint, revealed like a scratch card, so players return each morning hoping "
    "today is the day their streak pays out."
)


def main():
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {output_path}")


if __name__ == "__main__":
    main()
