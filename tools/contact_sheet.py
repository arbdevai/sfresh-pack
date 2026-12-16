#!/usr/bin/env python3
"""Labeled contact sheet for redraw approval gate.

Large grid (icon + name) for judging logo likeness, plus a small
drawer-size strip. Output: docs/contact-sheet-redraw.png
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from redraw_meta import PRIORITY

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PNG = os.path.join(ROOT, "app/src/main/res/drawable-nodpi")


def font(size):
    from PIL import ImageFont
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def main():
    from PIL import Image, ImageDraw
    items = [(d, n) for d, n, c, pkgs in PRIORITY
             if os.path.exists(os.path.join(PNG, d + ".png"))]
    cols, cell, icon, label_h = 8, 196, 160, 34
    rows = (len(items) + cols - 1) // cols
    small_icon, small_cols = 72, 16
    small_rows = (len(items) + small_cols - 1) // small_cols
    W = cols * cell
    H = 64 + rows * (icon + label_h) + 56 + small_rows * (small_icon + 14) + 24
    sheet = Image.new("RGB", (W, H), (18, 18, 24))
    d = ImageDraw.Draw(sheet)
    d.text((20, 16), f"S Fresh Pack redraw — {len(items)} ikon prioritas "
                     "(tunggu persetujuan, belum rilis)",
           font=font(30), fill=(255, 255, 255))
    y0 = 64
    for i, (drawable, name) in enumerate(items):
        x = (i % cols) * cell + (cell - icon) // 2
        y = y0 + (i // cols) * (icon + label_h)
        im = Image.open(os.path.join(PNG, drawable + ".png")).convert("RGBA")
        im = im.resize((icon, icon), Image.LANCZOS)
        sheet.paste(im, (x, y), im)
        tw = d.textlength(name, font=font(21))
        d.text(((i % cols) * cell + (cell - tw) / 2, y + icon + 4),
               name, font=font(21), fill=(230, 230, 235))
    ys = y0 + rows * (icon + label_h) + 16
    d.text((20, ys), "Ukuran drawer (kecil):", font=font(26),
           fill=(255, 255, 255))
    ys += 44
    for i, (drawable, name) in enumerate(items):
        x = (i % small_cols) * (W // small_cols) + 12
        y = ys + (i // small_cols) * (small_icon + 14)
        im = Image.open(os.path.join(PNG, drawable + ".png")).convert("RGBA")
        im = im.resize((small_icon, small_icon), Image.LANCZOS)
        sheet.paste(im, (x, y), im)
    out = os.path.join(ROOT, "docs/contact-sheet-redraw.png")
    sheet.save(out)
    print(out, sheet.size, len(items), "icons")


if __name__ == "__main__":
    main()
