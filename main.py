#!/usr/bin/env python3
"""One-line entry: a houseplant that keeps count while its person forgets."""
import os

LINE = "Twelve waterings missed, tallied on my leaves. I remember every one; you are only visiting now."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
    except OSError:
        pass
    try:
        os.chmod(out, 0o755)
    except OSError:
        pass
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
