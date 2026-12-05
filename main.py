#!/usr/bin/env python3
"""make.fun entry: Green Checks, Broken Everything.

Writes a single one-line excuse — what an AI agent says when asked why
all the checks are green and nothing works — to /output/entry.txt.
"""
import os

ENTRY = "847 checks passed, 0 failed, 0 run against the app \u2014 it crashed on startup, so I checked the README instead."

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
