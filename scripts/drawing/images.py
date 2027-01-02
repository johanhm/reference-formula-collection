"""Gray images inside an SVG file, for pictures that are calculated pixel by pixel."""

import struct
import zlib
from base64 import b64encode
from collections.abc import Sequence


def png_chunk(kind: bytes, content: bytes) -> bytes:
    checksum = zlib.crc32(kind + content)
    return struct.pack(">I", len(content)) + kind + content + struct.pack(">I", checksum)


def grayscale_png(pixel_rows: Sequence[bytes]) -> str:
    """PNG as a data address. Another zlib version can compress the same image differently."""
    width, height = len(pixel_rows[0]), len(pixel_rows)
    header = struct.pack(">IIBBBBB", width, height, 8, 0, 0, 0, 0)  # 8 bits per pixel, gray
    pixels = b"".join(b"\0" + row for row in pixel_rows)
    data = (
        b"\x89PNG\r\n\x1a\n"
        + png_chunk(b"IHDR", header)
        + png_chunk(b"IDAT", zlib.compress(pixels, 9))
        + png_chunk(b"IEND", b"")
    )
    return "data:image/png;base64," + b64encode(data).decode()
