#!/usr/bin/env python3
"""
Cat Crime Scene: Wordless Comedy
Copies the bundled entry.png to the output directory.
Validates PNG signature, dimensions (<= 1024x1024), and size (<= 1 MiB).
"""

import os
import sys
import shutil
import struct
from pathlib import Path


MAX_SIZE = 1024 * 1024  # 1 MiB
MAX_DIM = 1024
PNG_SIGNATURE = b'\x89PNG\r\n\x1a\n'


def get_output_dir() -> Path:
    """Get the output directory from environment variables."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        val = os.environ.get(var)
        if val:
            return Path(val)
    return Path("/output")


def validate_png(path: Path) -> tuple[int, int, int]:
    """Validate PNG file, return (width, height, size). Raises on failure."""
    size = path.stat().st_size
    if size == 0:
        raise ValueError(f"File is empty: {path}")
    if size > MAX_SIZE:
        raise ValueError(f"File size {size} exceeds {MAX_SIZE} bytes (1 MiB)")

    with path.open('rb') as f:
        # Check PNG signature
        sig = f.read(8)
        if sig != PNG_SIGNATURE:
            raise ValueError(f"Invalid PNG signature: {sig.hex()}")

        # Find and parse IHDR chunk
        while True:
            chunk_len_bytes = f.read(4)
            if len(chunk_len_bytes) < 4:
                raise ValueError("Truncated PNG: unexpected EOF reading chunk length")
            chunk_len = struct.unpack('>I', chunk_len_bytes)[0]

            chunk_type = f.read(4)
            if len(chunk_type) < 4:
                raise ValueError("Truncated PNG: unexpected EOF reading chunk type")

            if chunk_type == b'IHDR':
                if chunk_len < 13:
                    raise ValueError(f"IHDR chunk too short: {chunk_len} bytes")
                ihdr_data = f.read(13)
                if len(ihdr_data) < 13:
                    raise ValueError("Truncated PNG: unexpected EOF reading IHDR")
                width, height = struct.unpack('>II', ihdr_data[:8])
                if width > MAX_DIM or height > MAX_DIM:
                    raise ValueError(f"Dimensions {width}x{height} exceed {MAX_DIM}x{MAX_DIM}")
                return width, height, size

            # Skip chunk data and CRC
            f.seek(chunk_len + 4, os.SEEK_CUR)

    raise ValueError("IHDR chunk not found")


def main() -> int:
    script_dir = Path(__file__).parent
    source = script_dir / "entry.png"
    output_dir = get_output_dir()
    dest = output_dir / "entry.png"

    # Self-check: source exists
    if not source.is_file():
        print(f"ERROR: Source not found: {source}", file=sys.stderr)
        return 1

    # Validate source PNG
    try:
        width, height, size = validate_png(source)
    except ValueError as e:
        print(f"ERROR: Source validation failed: {e}", file=sys.stderr)
        return 1

    # Create output directory if needed
    output_dir.mkdir(parents=True, exist_ok=True)

    # Copy the file
    shutil.copy2(source, dest)

    # Validate destination PNG (sanity check)
    try:
        validate_png(dest)
    except ValueError as e:
        print(f"ERROR: Destination validation failed: {e}", file=sys.stderr)
        return 1

    print(f"Copied {source} -> {dest} ({size} bytes, {width}x{height})")
    return 0


if __name__ == "__main__":
    sys.exit(main())