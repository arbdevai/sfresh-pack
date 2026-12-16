#!/usr/bin/env python3
"""S Fresh Pack icon pipeline — SVG master first, PNG rendered from SVG.

Source of truth: tools/apps.json (name, packages, gradient colors, glyph).
Glyph geometry: tools/glyphs.py (hand-authored pure vector paths only).

Outputs (all generated, never hand-edited):
  icons-src/<drawable>.svg          pure-vector master, viewBox 0 0 512 512
  app/src/main/res/drawable-nodpi/<drawable>.png   512x512 rendered FROM the
                                    SVG via cairosvg (no upscale, no raster
                                    source). Android icon packs cannot use
                                    raw .svg; VectorDrawable cannot express
                                    gradients/<use>/clip used here, so PNG
                                    nodpi from the SVG master is the format.
  app/src/main/res/xml/appfilter.xml + app/src/main/assets/appfilter.xml
  app/src/main/res/xml/drawable.xml  + app/src/main/assets/drawable.xml
  app/src/main/assets/icons.txt     preview list for the dashboard
  docs/contact-sheet.png            visual QA sheet (mapped + unmapped sim)

Design system (variant A, user pick 2026-12-16):
  canvas 512, tile squircle (superellipse) inset 8px, saturated diagonal
  gradient, thick white glyph in a centered 232px box, flat long shadow
  diagonal down-right (stepped <use> copies, clipped to tile), glossy top
  highlight. iconmask is the SAME squircle; iconback tiles are the same
  tile without glyph; scale 0.8 applies only to unmapped icons under
  masking launchers — mapped icons are full tiles and must not be masked
  again (that would double-crop).

Requires: cairosvg, Pillow.  pip install cairosvg pillow
"""
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from glyphs import GLYPHS
from redraw_meta import PRIORITY, ACTIVITY
REDRAW = {}
for _m in ("redraw_a", "redraw_b", "redraw_c", "redraw_d"):
    try:
        _mod = __import__(_m)
        REDRAW.update(getattr(_mod, _m.upper()))
    except ImportError:
        pass
PRIORITY_META = {d: (n, c, pkgs) for d, n, c, pkgs in PRIORITY}

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CANVAS = 512
INSET = 8
GLYPH_BOX = 232  # legacy generic glyph box
REDRAW_BOX = 308  # redrawn brand glyphs bigger for recognition (~60%)
SCALE = 0.8

BACK_GRADIENTS = [
    ("#38BDF8", "#2563EB"), ("#A78BFA", "#7C3AED"), ("#34D399", "#059669"),
    ("#FBBF24", "#F97316"), ("#F472B6", "#DB2777"), ("#94A3B8", "#475569"),
]


def squircle_path(inset=INSET, size=CANVAS, n=4.6, points=96):
    """Superellipse path = squircle with consistent radius on every icon."""
    c = size / 2
    a = c - inset
    pts = []
    for i in range(points):
        t = 2 * math.pi * i / points
        ct, st = math.cos(t), math.sin(t)
        x = c + a * math.copysign(abs(ct) ** (2 / n), ct)
        y = c + a * math.copysign(abs(st) ** (2 / n), st)
        pts.append(f"{x:.1f},{y:.1f}")
    return "M" + " L".join(pts) + " Z"


TILE = squircle_path()


def tile_svg(c1, c2, glyph=None, highlight=True, glyph_svg=None):
    """One pure-vector icon: gradient tile + long shadow + highlight + glyph."""
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CANVAS} {CANVAS}" '
        f'width="{CANVAS}" height="{CANVAS}">',
        "<defs>",
        f'<linearGradient id="g" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/>'
        "</linearGradient>",
        f'<clipPath id="tile"><path d="{TILE}"/></clipPath>',
    ]
    if glyph or glyph_svg:
        box = REDRAW_BOX if glyph_svg else GLYPH_BOX
        off = (CANVAS - box) / 2
        s = box / 100
        parts.append(
            f'<g id="glyph" transform="translate({off} {off}) scale({s})">'
            f"{glyph_svg or GLYPHS[glyph]}</g>")
    parts.append("</defs>")
    parts.append(f'<path d="{TILE}" fill="url(#g)"/>')
    parts.append('<g clip-path="url(#tile)">')
    if glyph or glyph_svg:
        # Flat long shadow: stepped copies of the same vector glyph,
        # diagonal down-right, clipped to the tile. No blur filter.
        for i in range(1, 15):
            d = i * 7
            parts.append(
                f'<g color="#000000" opacity="0.055" transform="translate({d} {d})">'
                '<use href="#glyph"/></g>')
    if highlight:
        parts.append(
            '<ellipse cx="256" cy="40" rx="330" ry="170" fill="#FFFFFF" opacity="0.16"/>'
            f'<path d="{TILE}" fill="none" stroke="#FFFFFF" stroke-width="3" opacity="0.28"/>')
    parts.append("</g>")
    if glyph or glyph_svg:
        parts.append('<g color="#FFFFFF"><use href="#glyph"/></g>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def mask_svg():
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CANVAS} {CANVAS}" '
            f'width="{CANVAS}" height="{CANVAS}">'
            f'<path d="{TILE}" fill="#000000"/></svg>\n')


def upon_svg():
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CANVAS} {CANVAS}" '
            f'width="{CANVAS}" height="{CANVAS}">'
            f'<defs><clipPath id="tile"><path d="{TILE}"/></clipPath></defs>'
            '<g clip-path="url(#tile)">'
            '<ellipse cx="256" cy="40" rx="330" ry="170" fill="#FFFFFF" opacity="0.14"/>'
            f'<path d="{TILE}" fill="none" stroke="#FFFFFF" stroke-width="3" opacity="0.25"/>'
            "</g></svg>\n")


def render_png(svg_text, out_path):
    import cairosvg
    cairosvg.svg2png(bytestring=svg_text.encode(), write_to=out_path,
                     output_width=CANVAS, output_height=CANVAS)
    # Lossless re-save; quantize only if a single icon is unusually heavy.
    from PIL import Image
    im = Image.open(out_path)
    assert im.size == (CANVAS, CANVAS), (out_path, im.size)
    if os.path.getsize(out_path) > 45000:
        im.quantize(colors=256, method=Image.FASTOCTREE).save(out_path, optimize=True)
    else:
        im.save(out_path, optimize=True)


def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
             .replace('"', "&quot;"))


def main():
    data = json.load(open(os.path.join(ROOT, "tools/apps.json")))
    apps = data["apps"]
    by_drawable = {a["drawable"]: a for a in apps}
    for drawable, (name, colors, pkgs) in PRIORITY_META.items():
        if drawable in by_drawable:
            by_drawable[drawable]["colors"] = list(colors)
            for pkg in pkgs:
                if pkg not in by_drawable[drawable]["packages"]:
                    by_drawable[drawable]["packages"].append(pkg)
        else:
            apps.append({"drawable": drawable, "name": name,
                         "colors": list(colors), "glyph": "grid",
                         "packages": pkgs, "category": "Prioritas",
                         "source": "redraw-wave-unverified-package"})
    # Only redrawn icons are mapped; the rest fall through to masking of
    # the original icon instead of showing a confusing generic glyph.
    mapped = [a for a in apps if a["drawable"] in REDRAW]
    src_dir = os.path.join(ROOT, "icons-src")
    png_dir = os.path.join(ROOT, "app/src/main/res/drawable-nodpi")
    os.makedirs(src_dir, exist_ok=True)
    os.makedirs(png_dir, exist_ok=True)

    total = 0
    for app in apps:
        svg = tile_svg(app["colors"][0], app["colors"][1], app["glyph"],
                       glyph_svg=REDRAW.get(app["drawable"]))
        open(os.path.join(src_dir, app["drawable"] + ".svg"), "w").write(svg)
        render_png(svg, os.path.join(png_dir, app["drawable"] + ".png"))
        total += os.path.getsize(os.path.join(png_dir, app["drawable"] + ".png"))

    # Masking assets: iconback x6, iconmask, iconupon (same tile geometry).
    backs = []
    for i, (c1, c2) in enumerate(BACK_GRADIENTS, 1):
        name = f"iconback_{i}"
        svg = tile_svg(c1, c2, glyph=None)
        open(os.path.join(src_dir, name + ".svg"), "w").write(svg)
        render_png(svg, os.path.join(png_dir, name + ".png"))
        backs.append(name)
    for name, svg in (("iconmask", mask_svg()), ("iconupon", upon_svg())):
        open(os.path.join(src_dir, name + ".svg"), "w").write(svg)
        render_png(svg, os.path.join(png_dir, name + ".png"))

    # appfilter.xml — generated from apps.json, package-level mapping
    # (activity unverified for all wave-1 entries; launchers fall back to
    # package lookup, proven in SLauncher parser audit).
    lines = ['<?xml version="1.0" encoding="utf-8"?>', "<resources>",
             f'    <scale factor="{SCALE}"/>']
    for b in backs:
        lines.append(f'    <iconback img="{b}"/>')
    lines.append('    <iconmask img="iconmask"/>')
    lines.append('    <iconupon img="iconupon"/>')
    for app in mapped:
        for pkg in app["packages"]:
            # Activity class is unverified in wave 1. Two entries per package:
            # the conventional ComponentInfo form for ADW/Nova/Lawnchair, and
            # a plain package entry that SLauncher's parser stores as a
            # package-level key (its lookup falls back component -> package,
            # proven in IconPackManager.java). The plain entry is what makes
            # the mapping work today without inventing an activity.
            comp = ACTIVITY.get(pkg, f"{pkg}/{pkg}.MainActivity")
            lines.append(
                f'    <item component="ComponentInfo{{{comp}}}" '
                f'drawable="{app["drawable"]}"/>')
            lines.append(
                f'    <item component="{pkg}" drawable="{app["drawable"]}"/>')
    for gen in data["generic"]:
        lines.append(
            f'    <item component="{gen["component"]}" drawable="{gen["drawable"]}"/>')
    lines.append("</resources>")
    appfilter = "\n".join(lines) + "\n"

    # drawable.xml — categorized catalog for pickers/dashboard.
    cats = {}
    for app in mapped:
        cats.setdefault(app["category"], []).append(app)
    dlines = ['<?xml version="1.0" encoding="utf-8"?>', "<resources>"]
    for cat in sorted(cats):
        dlines.append(f'    <category title="{esc(cat)}"/>')
        for app in cats[cat]:
            dlines.append(f'    <item drawable="{app["drawable"]}"/>')
    dlines.append("</resources>")
    drawable_xml = "\n".join(dlines) + "\n"

    for rel, content in (
            ("app/src/main/res/xml/appfilter.xml", appfilter),
            ("app/src/main/assets/appfilter.xml", appfilter),
            ("app/src/main/res/xml/drawable.xml", drawable_xml),
            ("app/src/main/assets/drawable.xml", drawable_xml)):
        p = os.path.join(ROOT, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w").write(content)

    with open(os.path.join(ROOT, "app/src/main/assets/icons.txt"), "w") as f:
        for app in mapped:
            f.write(f'{app["drawable"]}\t{app["name"]}\t{app["category"]}\n')

    print(f"{len(apps)} icons, PNG total {total} bytes, "
          f"avg {total // len(apps)} bytes/icon at {CANVAS}x{CANVAS}")
    contact_sheet(mapped, png_dir)


def contact_sheet(apps, png_dir):
    """Visual QA: large row, small grid (launcher size), unmapped simulation."""
    from PIL import Image, ImageDraw
    os.makedirs(os.path.join(ROOT, "docs"), exist_ok=True)
    sample = apps[:8]
    W = 8 * 176
    rows = (len(apps) + 13) // 14
    sheet = Image.new("RGB", (W, 188 + rows * 96 + 220), (24, 24, 28))
    # Large (168px)
    for i, app in enumerate(sample):
        im = Image.open(os.path.join(png_dir, app["drawable"] + ".png")).convert("RGBA").resize((168, 168))
        sheet.paste(im, (i * 176 + 4, 4), im)
    # Small grid: every icon at 88px (launcher-like)
    cols = 14
    for i, app in enumerate(apps):
        im = Image.open(os.path.join(png_dir, app["drawable"] + ".png")).convert("RGBA").resize((88, 88))
        x, y = (i % cols) * 96 + 8, 188 + (i // cols) * 96
        if y + 88 <= sheet.height - 220:
            sheet.paste(im, (x, y), im)
    # Unmapped simulation: iconback + fake original (white disc glyph) scaled
    # 0.8 + iconmask clip + iconupon, next to a mapped icon for comparison.
    y0 = sheet.height - 210
    back = Image.open(os.path.join(png_dir, "iconback_1.png")).convert("RGBA").resize((192, 192))
    upon = Image.open(os.path.join(png_dir, "iconupon.png")).convert("RGBA").resize((192, 192))
    mask = Image.open(os.path.join(png_dir, "iconmask.png")).convert("RGBA").resize((192, 192)).split()[3]
    fake = Image.new("RGBA", (192, 192), (0, 0, 0, 0))
    d = ImageDraw.Draw(fake)
    d.ellipse([36, 36, 156, 156], fill=(245, 245, 245, 255))
    d.ellipse([76, 76, 116, 116], fill=(220, 38, 38, 255))
    comp = back.copy()
    scaled = fake.resize((int(192 * SCALE), int(192 * SCALE)))
    comp.alpha_composite(scaled, ((192 - scaled.width) // 2, (192 - scaled.height) // 2))
    comp.putalpha(mask)
    comp.alpha_composite(upon)
    sheet.paste(comp, (8, y0), comp)
    mapped = Image.open(os.path.join(png_dir, "whatsapp.png")).convert("RGBA").resize((192, 192))
    sheet.paste(mapped, (216, y0), mapped)
    sheet.save(os.path.join(ROOT, "docs/contact-sheet.png"))
    print("contact sheet docs/contact-sheet.png", sheet.size)


if __name__ == "__main__":
    main()
