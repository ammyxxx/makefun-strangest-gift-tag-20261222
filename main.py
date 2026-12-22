import os
from pathlib import Path

ENTRY = "For Grandma: Keep the gift receipt—and yes, I already taped a $5 bill to the back so you won't panic."


def main():
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
