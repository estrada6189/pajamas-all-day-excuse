#!/usr/bin/env python3
"""One-line excuse for wearing pajamas all day (make.fun entry)."""
import os
from pathlib import Path

LINE = "My jeans button popped onto the bathroom tile at 7:40 a.m., so I promoted these SpongeBob pajamas to pants — by the 5:15 grocery run, the cashier asked if I was between outfits or between jobs."


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
