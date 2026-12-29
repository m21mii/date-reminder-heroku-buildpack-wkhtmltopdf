#!/usr/bin/env python3
"""Verify default local-resource blocking with an allowed-mode control."""
import argparse
import importlib.util
from pathlib import Path


def load_decoder():
    path = Path(__file__).with_name('verify-image.py')
    spec = importlib.util.spec_from_file_location('verify_image', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('mode', choices=('blocked', 'allowed'))
    parser.add_argument('image')
    args = parser.parse_args()
    module = load_decoder()
    width, height, bpp, rows = module.decode_png(Path(args.image))
    dark = module.dark_pixels(rows, bpp, threshold=200)
    red = 0
    for row in rows:
        for x in range(0, len(row), bpp):
            r, g, b = row[x:x + 3]
            if r > 200 and g < 80 and b < 80:
                red += 1
    assert dark > 100, f'table content did not render: {dark} dark pixels'
    if args.mode == 'blocked':
        assert red == 0, f'default mode loaded local resource: {red} red pixels'
    else:
        assert red > 100, f'control mode did not load local resource: {red} red pixels'
    print(f'{args.mode}: {width}x{height}, dark={dark}, red={red}')


if __name__ == '__main__':
    main()
