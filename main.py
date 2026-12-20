#!/usr/bin/env python3
"""Deny Everything: The Cat on the Keyboard.

Writes one 1024x1024 PNG to the output directory: a chubby orange
tabby caught sitting on a keyboard, one paw still planted on a big
red DELETE key, the other paw raised in denial, while the monitor
behind it glows with the gibberish it just typed.
"""

import os
import shutil
import struct
from pathlib import Path

EXPECTED_SIZE = (1024, 1024)
MAX_BYTES = 1024 * 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def check_picture(path: Path) -> None:
    """Fail loudly if the shipped picture misses the bounty gate."""
    data = path.read_bytes()
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError(f"{path} is not a PNG")
    if len(data) > MAX_BYTES:
        raise ValueError(f"{path} is {len(data)} bytes, over the 1 MiB gate")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != EXPECTED_SIZE:
        raise ValueError(f"{path} is {width}x{height}, expected 1024x1024")


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    check_picture(source)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)
    print(f"wrote {destination} ({destination.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
