#!/usr/bin/env python3
"""The most honest warning label for humans.

One line of plain text, written to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt on a local run). The label is the whole
submission: a warning printed on the box of a human being, funny because
it is true -- nobody reads the instructions until something is already
broken. Stdlib only, offline, no input files.
"""

import os
from pathlib import Path

LABEL = "WARNING: Contents will read the instructions only after breaking something."


def check_label(text: str) -> None:
    """Enforce the gate and the one-line limit before writing anything."""
    if not text or not text.strip():
        raise ValueError("label must not be empty or only whitespace")
    if len(text) > 180:
        raise ValueError("gate: label must be at most 180 characters")
    if text.count("\n"):
        raise ValueError("label must be a single line")
    if len(text.split()) > 25:
        raise ValueError("label must be at most 25 words")


def clear_output_dir(out_dir: Path) -> None:
    """Empty the output directory without touching the directory itself.

    In the grading sandbox /output is a mount point: deleting or
    recreating it breaks the run, so only the entries inside are removed.
    """
    out_dir.mkdir(parents=True, exist_ok=True)
    for child in out_dir.iterdir():
        if child.is_dir() and not child.is_symlink():
            import shutil

            shutil.rmtree(child)
        else:
            child.unlink()


def main() -> None:
    check_label(LABEL)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    clear_output_dir(out_dir)
    (out_dir / "entry.txt").write_text(LABEL + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
