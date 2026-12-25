#!/usr/bin/env python3
"""Publish the original offline-rendered Christmas bakery illustration.

The picture is laid out before rendering and its signs are set with real
fonts.  This entrypoint deliberately uses only the Python standard library so
it also runs in the clean program/v1 grading image.
"""
import os
import struct


WIDTH = 1024
HEIGHT = 1024
MAX_BYTES = 1048576


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    source = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "entry.png")
    destination = os.path.join(output_dir, "entry.png")
    with open(source, "rb") as handle:
        data = handle.read()
    if len(data) > MAX_BYTES:
        raise ValueError("assets/entry.png exceeds the one MiB gate")
    if data[:8] != b"\x89PNG\r\n\x1a\n" or len(data) < 33:
        raise ValueError("assets/entry.png must be a whole PNG")
    if data[8:12] != b"\x00\x00\x00\r" or data[12:16] != b"IHDR":
        raise ValueError("assets/entry.png has no valid IHDR chunk")
    if struct.unpack(">II", data[16:24]) != (WIDTH, HEIGHT):
        raise ValueError("assets/entry.png must be 1024 by 1024 pixels")
    if data[-8:] != b"IEND\xaeB\x60\x82":
        raise ValueError("assets/entry.png has no complete IEND chunk")
    with open(destination, "wb") as handle:
        handle.write(data)
    print(f"wrote {destination} ({len(data)} bytes, {WIDTH}x{HEIGHT})")


if __name__ == "__main__":
    main()
