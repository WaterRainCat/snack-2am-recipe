#!/usr/bin/env python3
"""Write the 2 A.M. three-ingredient snack recipe to entry.txt.

Standard library only, deterministic. The output directory is taken from
MAKEFUN_OUTPUT_DIR when set (local testing), otherwise /output.
"""

import os
import sys
import tempfile
from pathlib import Path

ENTRY = """The 2 A.M. Potato-Chip Omelette
Serves 1 \u00b7 5 minutes \u00b7 one pan

Exactly 3 ingredients:
- 2 eggs
- 40 g salted potato chips (2 handfuls)
- 1 slice cheddar (about 20 g), torn

1. Crack eggs into a mug, crush chips in, stir with a fork, and rest 1 minute. The chips supply the potato, salt, and oil \u2014 nothing else needed.
2. Tip into a cold small nonstick pan, spread flat, scatter cheddar over, cover, and cook on low 3\u20134 minutes, until just set with crisp edges.
3. Slide onto a plate: soft potato layers, salty crunch at the rim, melted-cheese pull. Eat at once, standing at the counter.
"""

MAX_CHARS = 600
REQUIRED = ("2 eggs", "40 g salted potato chips", "1 slice cheddar")


def check(text):
    if not text.strip():
        raise ValueError("entry is blank")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    for ch in text:
        if (ord(ch) < 0x20 and ch != "\n") or ord(ch) == 0x7F:
            raise ValueError(f"control character U+{ord(ch):04X} not allowed")
    text.encode("utf-8")
    missing = [item for item in REQUIRED if item not in text]
    if missing:
        raise ValueError(f"recipe is missing ingredients: {missing}")


def main():
    check(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    # Atomic write: temp file in the same directory, then rename over.
    fd, tmp_name = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(ENTRY)
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, target)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise
    os.chmod(target, 0o644)
    written = target.read_text(encoding="utf-8")
    if written != ENTRY:
        raise RuntimeError("read-back mismatch")
    check(written)
    print(f"wrote {target} ({len(written)} characters, {len(written.split())} words)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
