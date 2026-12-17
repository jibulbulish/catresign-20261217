# SPDX-License-Identifier: MIT
"""Cat resignation: the 6 a.m. yowl was never in the contract."""
# Formal memo voice against nap timing is the whole joke, kept polite.
# Litter supervision makes those employment terms instantly recognisable.
# Lap-warming was overtime; the cat kept receipts on every knee.
# Effective this nap is the shortest notice period in HR history.
# The kitchen counter is where this resignation letter gets discovered.
import os
from pathlib import Path
TEXT = (
    "I resign: the 6 a.m. yowling, lap-warming and litter "
    "supervision were never in my contract, effective this nap."
)
def main():
    assert len(TEXT.split()) <= 25 and "\n" not in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
if __name__ == "__main__":
    main()
