#!/usr/bin/env python3
"""Validate a mascot sticker pack folder. No paid APIs; Pillow only.

Usage:
    python3 validate_pack.py <folder> [--platform whatsapp|gif|generic]

Checks per PNG/GIF/WebP file: format, dimensions, transparent corners
(PNG/WebP), frame count (GIF/WebP), and size against the platform limit.
Prints PASS/FAIL per file and exits non-zero if anything fails.
"""
import argparse
import os
import sys

from PIL import Image

LIMITS = {
    # platform: (max_bytes, exact_size_or_None)
    "whatsapp": (500 * 1024, (512, 512)),
    "gif": (2 * 1024 * 1024, None),
    "generic": (2 * 1024 * 1024, None),
}


def check(path, platform):
    max_bytes, exact = LIMITS[platform]
    problems = []
    size = os.path.getsize(path)
    if size > max_bytes:
        problems.append(f"size {size} > {max_bytes}")
    try:
        im = Image.open(path)
    except Exception as exc:  # unreadable file is a failure, not a crash
        return [f"unreadable: {exc}"]
    if exact and path.lower().endswith(".webp") and im.size != exact:
        problems.append(f"dimensions {im.size} != {exact}")
    frames = getattr(im, "n_frames", 1)
    if path.lower().endswith((".gif", ".webp")) and frames < 2:
        problems.append(f"animated file has {frames} frame(s)")
    if path.lower().endswith((".png", ".webp")):
        rgba = im.convert("RGBA")
        corners = [
            rgba.getpixel((2, 2))[3],
            rgba.getpixel((rgba.width - 3, 2))[3],
            rgba.getpixel((2, rgba.height - 3))[3],
            rgba.getpixel((rgba.width - 3, rgba.height - 3))[3],
        ]
        if any(a != 0 for a in corners):
            problems.append(f"corners not transparent: alpha={corners}")
    return problems


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("folder")
    parser.add_argument("--platform", default="generic", choices=sorted(LIMITS))
    args = parser.parse_args()

    files = sorted(
        os.path.join(args.folder, name)
        for name in os.listdir(args.folder)
        if name.lower().endswith((".png", ".gif", ".webp"))
    )
    if not files:
        print(f"FAIL: no PNG/GIF/WebP files in {args.folder}")
        return 1
    failed = 0
    for path in files:
        problems = check(path, args.platform)
        label = os.path.basename(path)
        if problems:
            failed += 1
            print(f"FAIL {label}: " + "; ".join(problems))
        else:
            print(f"PASS {label}")
    print(f"{'FAIL' if failed else 'PASS'}: files={len(files)} failed={failed}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
