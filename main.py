"""Tiny Robot Coffee Buddy Art Jam: copy the pre-rendered entry.png to the output."""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def copy_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(os.path.join(HERE, "entry.png"), dst)
    os.chmod(dst, 0o644)
    return dst


def main():
    copy_entry()


if __name__ == "__main__":
    main()
