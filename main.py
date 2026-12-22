"""Strangest Gift Tag entry: one gift-tag line for Grandma.

Writes the final tag text verbatim to ``entry.txt`` under
``$OUTPUT_DIR`` (default ``/output``). Fixed string, no inputs.
"""

import os
from pathlib import Path

ENTRY = "For Grandma: Keep the gift receipt—and yes, I already taped a $5 bill to the back so you won't panic."


def main():
    # OUTPUT_DIR lets local runs redirect output; judging uses /output.
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
