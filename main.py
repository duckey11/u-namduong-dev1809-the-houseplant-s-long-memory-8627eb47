#!/usr/bin/env python3
"""The Houseplant's Long Memory - make.fun one-line entry.

Stdlib only, no network, no reads outside the repo, no secrets.
Writes exactly one line to entry.txt in MAKEFUN_OUTPUT_DIR.
"""

import os

LINE = "Don't mind me, I'll just keep drooping theatrically until you remember the watering can exists."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
