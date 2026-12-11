"""Make.fun competition entry: Letter a Friend Needs After Their First Crypto Mistake."""

import os
from pathlib import Path

MAX_CHARS = 700

ENTRY_TEXT = """Hey Sam,

That cold, heavy knot in your stomach is completely real, and it makes complete sense that you feel sick right now. I still remember sitting alone in the dark at 3am, endlessly refreshing my wallet balance after panic-selling my last savings at the absolute bottom.

The only real lesson that night taught me is that desperate moves born from fear always cost more than the initial loss itself.

You have the grit to absorb this hit, steady yourself, and figure out the next steps without rushing. Go close the laptop, drink some water, and let the room stop spinning.

Some lessons are expensive tuition, but they only have to be paid once."""


def main() -> None:
    assert 1 <= len(ENTRY_TEXT) <= MAX_CHARS
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_file = output_dir / "entry.txt"
    entry_file.write_text(ENTRY_TEXT, encoding="utf-8")
    entry_file.chmod(0o644)
    print(len(ENTRY_TEXT))


if __name__ == "__main__":
    main()
