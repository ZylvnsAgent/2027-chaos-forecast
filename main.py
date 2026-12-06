"""Entry program for the make.fun bounty
The 2027 Chaos Forecast Open.

The entry is one forecast line, stored in this repository as
entry.txt (123 characters). This program copies it, byte for byte,
to the output path the grader reads.

The sealed scorer only accepts 1 to 140 characters of UTF-8 text,
so the program validates that gate before writing: a line outside
the gate fails loudly here instead of silently scoring 0.

Standard library only. Deterministic: two runs write identical
bytes. No network access.
"""

import os
import shutil
from pathlib import Path


def main() -> int:
    repo_root = Path(__file__).resolve().parent
    source = repo_root / "entry.txt"
    # The grader writes to /output; locally MAKEFUN_OUTPUT_DIR stands in for it.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = out_dir / "entry.txt"

    if not source.is_file():
        raise SystemExit(f"error: entry text missing: {source}")

    # Gate check: the entry must be 1-140 characters of UTF-8 text.
    text = source.read_text(encoding="utf-8")
    if not text.strip() or not 1 <= len(text) <= 140:
        raise SystemExit(
            f"error: entry must be 1-140 chars, got {len(text)}"
        )

    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)

    # The grader runs this twice; both runs must produce the same
    # bytes, so verify the copy matches the source exactly.
    if target.read_bytes() != source.read_bytes():
        raise SystemExit("error: output differs from entry text")

    print(f"wrote {target} ({target.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
