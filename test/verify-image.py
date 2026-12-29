#!/usr/bin/env python3
"""Verify generated PNG structure and visible font-script glyphs."""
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
    rows = []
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
        rows.append(row)
        previous = row
    return width, height, bpp, rows


def dark_pixels(rows, bpp, y0=0, y1=None, threshold=245):
    total = 0
    for row in rows[y0:y1]:
        for x in range(0, len(row), bpp):
            if min(row[x:x + 3]) < threshold:
                total += 1
    return total


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('results', nargs='?', default='test-output/results')
    args = parser.parse_args()
    results = Path(args.results)

    width, height, bpp, rows = decode_png(results / 'image.png')
    visible = dark_pixels(rows, bpp)
    assert width > 300, f'image width too small: {width}'
    assert height > 80, f'image height too small: {height}'
    assert visible > 100, f'image appears blank: {visible} dark pixels'
    print(f'image: {width}x{height}, {visible} visible dark pixels')

    width, height, bpp, rows = decode_png(results / 'font-scripts.png')
    assert width > 300, f'font fixture width too small: {width}'
    assert height >= 240, f'font fixture height too small: {height}'
    scripts = [
        ('WenQuanYi Micro Hei Chinese', 0, 60),
        ('WenQuanYi Zen Hei Chinese', 60, 120),
        ('Krub Thai', 120, 180),
        ('Akaya Kanadaka', 180, 240),
    ]
    for label, y0, y1 in scripts:
        visible = dark_pixels(rows, bpp, y0, y1, threshold=200)
        assert visible > 20, f'{label} did not render visible glyphs: {visible} dark pixels'
        print(f'{label}: {visible} visible dark pixels')

    baselines = {
        'english': (1024, 117),
        'chinese': (1024, 117),
        'multi-column-long': (1024, 259),
        'empty-cells': (1024, 142),
        'wrapped-content': (1024, 205),
    }
    baseline_dir = results / 'baselines'
    for name, (expected_width, expected_height) in baselines.items():
        width, height, bpp, rows = decode_png(baseline_dir / f'{name}.png')
        visible = dark_pixels(rows, bpp, threshold=200)
        assert abs(width - expected_width) <= 8, (
            f'{name}: width {width} differs from Heroku-22 baseline {expected_width}'
        )
        assert abs(height - expected_height) <= 30, (
            f'{name}: height {height} differs from Heroku-22 baseline {expected_height}'
        )
        assert visible > 100, f'{name}: table appears blank: {visible} dark pixels'
        print(
            f'baseline {name}: {width}x{height} '
            f'(Heroku-22 {expected_width}x{expected_height}), dark={visible}'
        )


if __name__ == '__main__':
    main()
