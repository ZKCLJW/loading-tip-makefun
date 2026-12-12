"""Write one loading-screen tip for surviving everyday adult life."""

import os
from pathlib import Path

TIP = (
    "Tip: if you ignore the laundry chair long enough, it stops being "
    "laundry and becomes your most honest piece of furniture."
)


def main() -> None:
    # Gate: one sentence, at most 25 words and 160 characters.
    assert len(TIP) <= 160 and len(TIP.split()) <= 25
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TIP + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
