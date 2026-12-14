#!/usr/bin/env python3
"""One Line, Real Laughs: Life With AI Assistants.

Writes one funny line about daily life with an AI assistant to
/output/entry.txt, capped at 140 characters.

Deterministic: the line is a constant, there is no randomness, no
clock, no network and no input. Two runs produce byte-identical output.
Stdlib only. The output directory is /output (overridable with
MAKEFUN_OUTPUT_DIR for local testing only).
"""

import os
from pathlib import Path

LINE = (
    "I hired my AI assistant to make me productive; now it writes my "
    "to-do list, my excuses, and the apology for ignoring both."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # The grader reads outputs as another user: files 0644.
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
