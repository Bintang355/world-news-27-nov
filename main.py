"""Copy the entry image to /output/entry.png.

The image is the front page this repository ships as entry.png: a
newspaper-style summary of the world's news of Friday 27 November 2026.
The program takes no input and makes no network request: it copies the
file byte for byte to the output directory (MAKEFUN_OUTPUT_DIR when set,
else /output) as entry.png, so both runs write identical bytes.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "entry.png")
    if not os.path.isfile(src):
        raise ValueError(f"entry image missing: {src}")
    if os.path.getsize(src) > 1048576:
        raise ValueError(f"entry image exceeds 1 MiB: {os.path.getsize(src)} bytes")
    with open(src, "rb") as f:
        if f.read(8) != b"\x89PNG\r\n\x1a\n":
            raise ValueError("entry image is not a PNG file")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(f"copied {os.path.getsize(dst)} bytes to {dst}")


if __name__ == "__main__":
    main()
