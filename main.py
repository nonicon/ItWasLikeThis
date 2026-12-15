"""It Was Like This - a golden retriever denying everything.

It writes the finished editorial cartoon (entry.png, shipped beside this
file) to the output directory as entry.png. Standard library only, so
it runs unchanged under the grader's ``python3 -P -s /bot/main.py``.
"""

import os
import shutil
import struct
import sys


def png_dimensions(data):
    """Return (width, height) parsed from a PNG IHDR chunk."""
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("shipped artwork is not a PNG")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    with open(source, "rb") as handle:
        data = handle.read()

    width, height = png_dimensions(data)
    if (width, height) != (1024, 1024):
        raise ValueError(f"unexpected artwork size: {width}x{height}")
    if len(data) > 1048576:
        raise ValueError("artwork exceeds the 1 MiB gate")

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    # Clean only the contents, never the directory itself: under the
    # grader /output is a mount point and removing it would fail.
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)

    destination = os.path.join(output_dir, "entry.png")
    with open(destination, "wb") as handle:
        handle.write(data)
    print(f"wrote {destination} ({len(data)} bytes, {width}x{height})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
