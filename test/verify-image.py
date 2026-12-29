#!/usr/bin/env python3
"""Verify the generated PNG header and confirm it contains visible pixels."""
from pathlib import Path
import argparse
import struct
import zlib


def paeth(a: int, b: int, c: int) -> int:
    p = a + b - c
    pa = abs(p - a)
    pb = abs(p - b)
    pc = abs(p - c)
    if pa <= pb and pa <= pc:
        return a
    if pb <= pc:
        return b
    return c


def decode_png(path: Path):
    data = path.read_bytes()
    assert data.startswith(b'\x89PNG\r\n\x1a\n'), 'invalid PNG signature'
    offset = 8
    width = height = bit_depth = color_type = interlace = None
    compressed = bytearray()
    while offset + 12 <= len(data):
        length = struct.unpack('>I', data[offset:offset + 4])[0]
        kind = data[offset + 4:offset + 8]
        payload = data[offset + 8:offset + 8 + length]
        offset += 12 + length
        if kind == b'IHDR':
            width, height, bit_depth, color_type, _, _, interlace = struct.unpack('>IIBBBBB', payload)
        elif kind == b'IDAT':
            compressed.extend(payload)
        elif kind == b'IEND':
            break
    assert width and height, 'missing IHDR'
    assert bit_depth == 8 and interlace == 0, 'unsupported PNG format'
    assert color_type in (2, 6), f'unsupported PNG color type: {color_type}'
    bpp = 4 if color_type == 6 else 3
    stride = width * bpp
    raw = zlib.decompress(bytes(compressed))
    assert len(raw) == height * (stride + 1), 'unexpected decompressed PNG size'
    previous = bytearray(stride)
    dark_pixels = 0
    for y in range(height):
        start = y * (stride + 1)
        mode = raw[start]
        row = bytearray(raw[start + 1:start + 1 + stride])
        for i in range(stride):
            left = row[i - bpp] if i >= bpp else 0
            up = previous[i]
            upper_left = previous[i - bpp] if i >= bpp else 0
            if mode == 1:
                row[i] = (row[i] + left) & 0xff
            elif mode == 2:
                row[i] = (row[i] + up) & 0xff
            elif mode == 3:
                row[i] = (row[i] + ((left + up) // 2)) & 0xff
            elif mode == 4:
                row[i] = (row[i] + paeth(left, up, upper_left)) & 0xff
            elif mode != 0:
                raise AssertionError(f'unsupported PNG filter: {mode}')
        for x in range(0, stride, bpp):
            if min(row[x:x + 3]) < 245:
                dark_pixels += 1
        previous = row
    return width, height, dark_pixels


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('results', nargs='?', default='test-output/results')
    args = parser.parse_args()
    image = Path(args.results) / 'image.png'
    width, height, dark_pixels = decode_png(image)
    assert width > 300, f'image width too small: {width}'
    assert height > 80, f'image height too small: {height}'
    assert dark_pixels > 100, f'image appears blank: {dark_pixels} dark pixels'
    print(f'image: {width}x{height}, {dark_pixels} visible dark pixels')


if __name__ == '__main__':
    main()
