# SPDX-License-Identifier: MIT
"""One Line: The Funniest Reason You Are Running Late Today.

Writes a single deadpan excuse to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR if set, otherwise /output).
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late — our doorman retired mid-shift, handed me his "
    "clipboard and whistle, and wouldn't let me leave until "
    "Mrs. Alvarez signed for her three parcels."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
