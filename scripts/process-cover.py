#!/usr/bin/env python3
"""Pad/resize an AI-generated cover image to 16:9, save PNG (<1MB) + 800px JPG thumb.

Usage:
    python3 scripts/process-cover.py <raw_image> <slug> [--year 2026] [--repo-root .]

- If the image is not 16:9 (e.g. Gemini returns 2400x1792 or square), pad it
  with the average color of its four corners (left/right or top/bottom) instead
  of center-cropping — center-crop cuts article titles.
- Writes static/img/{year}/{slug}.png and static/img/{year}/{slug}-thumb.jpg.
- Prints the final dimensions/sizes for verification.
"""
from __future__ import annotations

import argparse
import os
import sys

from PIL import Image


def pad_to_16x9(im: Image.Image) -> Image.Image:
    w, h = im.size
    target_ratio = 16 / 9
    ratio = w / h
    if abs(ratio - target_ratio) < 0.02:
        return im
    # sample corner background color from a small neighborhood of each corner
    pts = []
    for x in (1, w - 2):
        for y in (1, h - 2):
            pts.append(im.getpixel((x, y)))
    bg = tuple(sum(c[i] for c in pts) // len(pts) for i in range(3))
    if ratio < target_ratio:
        new_w = int(round(h * target_ratio))
        new_h = h
    else:
        new_w = w
        new_h = int(round(w / target_ratio))
    canvas = Image.new("RGB", (new_w, new_h), bg)
    canvas.paste(im, ((new_w - w) // 2, (new_h - h) // 2))
    return canvas


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("raw_image")
    ap.add_argument("slug")
    ap.add_argument("--year", default="2026")
    ap.add_argument("--repo-root", default=".")
    args = ap.parse_args()

    out_dir = os.path.join(args.repo_root, "static", "img", args.year)
    os.makedirs(out_dir, exist_ok=True)
    im = Image.open(args.raw_image).convert("RGB")
    im = pad_to_16x9(im)

    png_path = os.path.join(out_dir, f"{args.slug}.png")
    final = None
    for target_w in (1376, 1360, 1344, 1320, 1300, 1280, 1240, 1200):
        target_h = int(round(im.height * target_w / im.width))
        resized = im.resize((target_w, target_h), Image.LANCZOS)
        resized.save(png_path, "PNG", optimize=True)
        if os.path.getsize(png_path) < 1_000_000:
            final = resized
            break
    if final is None:
        print("FAIL: could not get PNG under 1MB", file=sys.stderr)
        return 1

    thumb_path = os.path.join(out_dir, f"{args.slug}-thumb.jpg")
    tw = 800
    th = int(round(im.height * tw / im.width))
    im.resize((tw, th), Image.LANCZOS).save(thumb_path, "JPEG", quality=85)
    print(
        f"OK png={png_path} {final.width}x{final.height} {os.path.getsize(png_path)}B "
        f"thumb={thumb_path} {tw}x{th} {os.path.getsize(thumb_path)}B"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
