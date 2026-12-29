"""Cat Who Definitely Didn't Touch the Sofa - entry program.

Copies the chosen image (entry.jpg, a 1024x1024 JPEG) to
/output/entry.png and self-checks the house gate: a whole JPEG,
1024x1024 pixels, at most 1 MiB. The output keeps the .png name the
house expects; the gate reads the file's content, and JPEG is one of
the two formats it accepts.
"""

import os
import shutil
import struct

IMAGE = "entry.jpg"
MAX_BYTES = 1048576


def jpeg_size(path):
    """Return (width, height) of a JPEG by scanning for its SOF marker."""
    with open(path, "rb") as fh:
        data = fh.read()
    assert data[:2] == b"\xff\xd8", "not a JPEG"
    pos = 2
    while pos < len(data) - 1:
        assert data[pos] == 0xFF, "bad JPEG marker"
        marker = data[pos + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[pos + 5:pos + 9])
            return width, height
        length = struct.unpack(">H", data[pos + 2:pos + 4])[0]
        pos += 2 + length
    raise ValueError("no SOF marker found")


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), IMAGE)
    path = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, path)
    size = os.path.getsize(path)
    width, height = jpeg_size(path)
    assert (width, height) == (1024, 1024), f"bad dimensions {width}x{height}"
    assert size <= MAX_BYTES, f"too large: {size} bytes"
    print(f"wrote {path} ({width}x{height}, {size} bytes)")


if __name__ == "__main__":
    main()
