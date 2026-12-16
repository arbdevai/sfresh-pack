#!/usr/bin/env python3
"""Audit S Fresh Pack icon masters + outputs. Fails (exit 1) on:
- SVG master containing <text>, <image>, data:image, font-family, emoji or
  any non-ASCII glyph character (masters must be pure vector geometry)
- SVG master without the uniform viewBox 0 0 512 512
- PNG output not exactly 512x512, or missing for a mapped drawable
- appfilter drawable that does not exist as PNG
- AndroidManifest declaring any uses-permission beyond the in-app
  update pair (INTERNET + REQUEST_INSTALL_PACKAGES, since v1.2.0)
Run: python3 tools/audit_icons.py   (needs Pillow for PNG size check)
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FORBIDDEN = ["<text", "<image", "data:image", "font-family", "base64"]


def main():
    errors = []
    src = os.path.join(ROOT, "icons-src")
    png_dir = os.path.join(ROOT, "app/src/main/res/drawable-nodpi")
    svgs = sorted(f for f in os.listdir(src) if f.endswith(".svg")) if os.path.isdir(src) else []
    if not svgs:
        errors.append("no SVG masters in icons-src/")
    for f in svgs:
        text = open(os.path.join(src, f), encoding="utf-8").read()
        low = text.lower()
        for bad in FORBIDDEN:
            if bad in low:
                errors.append(f"{f}: forbidden {bad}")
        if 'viewBox="0 0 512 512"' not in text:
            errors.append(f"{f}: viewBox not uniform 0 0 512 512")
        non_ascii = [ch for ch in text if ord(ch) > 127]
        if non_ascii:
            errors.append(f"{f}: non-ASCII characters {non_ascii[:5]} (emoji/font glyph?)")
        if "<path" not in text and "<circle" not in text and "<rect" not in text:
            errors.append(f"{f}: no vector geometry")

    data = json.load(open(os.path.join(ROOT, "tools/apps.json")))
    try:
        from PIL import Image
        have_pil = True
    except ImportError:
        have_pil = False
        print("WARN Pillow missing, PNG dimension check skipped")
    for app in data["apps"]:
        png = os.path.join(png_dir, app["drawable"] + ".png")
        svg = os.path.join(src, app["drawable"] + ".svg")
        if not os.path.exists(svg):
            errors.append(f'{app["drawable"]}: SVG master missing')
        if not os.path.exists(png):
            errors.append(f'{app["drawable"]}: PNG missing')
        elif have_pil and Image.open(png).size != (512, 512):
            errors.append(f'{app["drawable"]}: PNG not 512x512')

    appfilter = os.path.join(ROOT, "app/src/main/res/xml/appfilter.xml")
    if os.path.exists(appfilter):
        for name in sorted(set(re.findall(r'drawable="([^"]+)"',
                                           open(appfilter).read()))):
            if not os.path.exists(os.path.join(png_dir, name + ".png")):
                errors.append(f"appfilter drawable {name} has no PNG")
        for name in sorted(set(re.findall(r'img="([^"]+)"',
                                           open(appfilter).read()))):
            if not os.path.exists(os.path.join(png_dir, name + ".png")):
                errors.append(f"appfilter img {name} has no PNG")

    manifest = os.path.join(ROOT, "app/src/main/AndroidManifest.xml")
    if os.path.exists(manifest):
        declared = set(re.findall(
            r'<uses-permission[^>]*android:name="([^"]+)"',
            open(manifest).read()))
        allowed = {"android.permission.INTERNET",
                   "android.permission.REQUEST_INSTALL_PACKAGES"}
        if declared != allowed:
            errors.append(
                f"AndroidManifest permissions {sorted(declared)} != "
                f"in-app-update allowlist {sorted(allowed)}")

    if errors:
        print("AUDIT FAILED")
        for e in errors:
            print(" -", e)
        return 1
    print(f"AUDIT OK: {len(svgs)} SVG masters pure vector, "
          f"{len(data['apps'])} icons 512x512, "
          f"permissions = in-app update only")
    return 0


if __name__ == "__main__":
    sys.exit(main())
