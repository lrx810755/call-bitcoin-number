"""One-line make.fun entry for "Call the Bitcoin number".

Running this script drops the entry line into entry.txt and nothing else:
no trailing newline, so the file holds exactly the line below.
"""

import os
from pathlib import Path

# The entry line runs 190 characters (190 bytes in UTF-8); the brief allows 1-280.
# It is kept in two halves so the source stays easy to scan.
ENTRY_HEAD = "Bitcoin: $39,800 at 00:00 UTC on 8 December 2026, because the liquidation cascade "
ENTRY_TAIL = "that dragged it from $59,000 to $43,000 in three days keeps unwinding leveraged longs below the $42,000 low."
ENTRY_LINE = ENTRY_HEAD + ENTRY_TAIL

# Verified by running this script: entry.txt holds exactly 190 bytes, no newline.
# The call pairs one definite number and date with a single causal driver,
# as the brief requires; whether the number turns out right is never scored.


def main():
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    entry_path = target_dir / "entry.txt"
    entry_path.write_text(ENTRY_LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
