"""Copy the contest entry line from line.txt into the output directory.

The entry text lives in line.txt beside this file, so its path is built
from ``__file__`` rather than the current working directory — the grader
may run main.py from anywhere. The output directory is resolved by
output_directory(): $MAKEFUN_OUTPUT_DIR when set, otherwise ``/output``.

The program is deterministic — the same line.txt always yields the same
entry.txt bytes — and every file it leaves behind is world-readable
(mode 0644).

Run it with:

    MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path


def output_directory() -> Path:
    """Resolve the destination directory: $MAKEFUN_OUTPUT_DIR, else /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    # Locate line.txt next to this script, never against the caller's CWD:
    # the grader may run main.py from a different working directory.
    line_path = Path(__file__).resolve().parent / "line.txt"
    entry_text = line_path.read_text(encoding="utf-8")

    # Resolve the destination via output_directory(), then create it on
    # demand so a fresh output tree works on the first run.
    out_dir = output_directory()
    out_dir.mkdir(parents=True, exist_ok=True)

    # Copy the entry verbatim so entry.txt is byte-identical to line.txt,
    # then fix the permission bits: write_text honours the caller's umask,
    # which may strip world-read, so chmod to 0644 explicitly.
    entry_file = out_dir / "entry.txt"
    entry_file.write_text(entry_text, encoding="utf-8")
    entry_file.chmod(0o644)


if __name__ == "__main__":
    main()
