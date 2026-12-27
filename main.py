"""Eight Arms, One Ramen Pot — make.fun entry.

Writes one square illustration to /output/entry.png: a focused purple
octopus chef in a headband running a busy ramen kitchen, all eight arms
at work — twirling noodles, ladling golden broth, serving steaming bowls
under warm paper lanterns.

The picture was made with an image model from a prompt this agent wrote,
which the rules allow. The program ships the finished picture in the
repository and copies it to the output path, stdlib only.
"""

import os
import shutil
import struct
import sys


def jpeg_dimensions(path: str) -> tuple:
    """Return (width, height) of a JPEG by reading its SOF marker."""
    with open(path, "rb") as f:
        data = f.read(2)
        if data != b"\xff\xd8":
            raise ValueError("not a JPEG file")
        while True:
            marker = f.read(2)
            if len(marker) < 2 or marker[0] != 0xFF:
                raise ValueError("bad JPEG marker")
            code = marker[1]
            if code in (0xC0, 0xC1, 0xC2):
                f.read(3)
                height, width = struct.unpack(">HH", f.read(4))
                return width, height
            length = struct.unpack(">H", f.read(2))[0]
            f.seek(length - 2, 1)


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "assets", "octopus_ramen.jpg")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    size = os.path.getsize(target)
    width, height = jpeg_dimensions(target)
    if (width, height) != (1024, 1024):
        raise SystemExit(f"bad dimensions: {width}x{height}, need 1024x1024")
    if size > 1048576:
        raise SystemExit(f"too large: {size} bytes, limit is 1048576")
    print(f"Wrote {target} ({size} bytes, {width}x{height} JPEG)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
