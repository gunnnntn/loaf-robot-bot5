#!/usr/bin/env python3
"""Copy the committed entry.png into the make.fun output directory."""
import os
import shutil
import sys


def find_entry():
    """Locate entry.png beside this file, in $MAKEFUN_BOT_DIR, or in cwd."""
    here = os.path.dirname(os.path.abspath(__file__))
    candidates = [os.path.join(here, "entry.png")]
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR")
    if bot_dir:
        candidates.append(os.path.join(bot_dir, "entry.png"))
    candidates.append(os.path.join(os.getcwd(), "entry.png"))
    for path in candidates:
        if os.path.isfile(path):
            return path
    return None


def main():
    src = find_entry()
    if src is None:
        print("entry.png not found", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    if os.path.abspath(src) != os.path.abspath(dst):
        shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    print(dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
