"""Brand-recognizable redraw wave B for S Fresh Pack.

Hand-authored vector glyphs redrawn from visual knowledge of each app's
logo (no copied assets). Every glyph lives in a 0..100 box, mostly within
6..94, as thick white (currentColor) shapes. Cutouts use a single path
with fill-rule="evenodd" so the tile shows through the holes.
"""

from glyphs import S, F, C, R, SW


def _cut(d):
    """Filled path with evenodd cutouts (holes show the tile through)."""
    return f'<path fill-rule="evenodd" fill="currentColor" d="{d}"/>'


REDRAW_B = {
    # Speech-bubble ring with tail at bottom-left + filled handset inside.
    "whatsapp": (
        S("M20 88 L28.7 69.3 A33 33 0 1 1 42 77.5 Z")
        + F("M37 28 C34 28 31 31 31 35 C31 54 46 69 64 69 C68 69 71 66 71 62 "
            "L71 55 C71 52 69 50 66 49 L58 47 C55 46 52 47 50 50 L48 52 "
            "C43 47 39 43 36 37 L38 35 C40 32 40 29 38 28 Z")
    ),
    # Lowercase f: vertical stem hooking right at the top + crossbar.
    "facebook": (
        S("M48 86 L48 32 C48 18 58 12 70 16", w=14)
        + S("M34 44 L64 44", w=14)
    ),
    # Classic map pin, filled, round hole cut + small notch on lower-right edge.
    "maps": _cut(
        "M50 92 C50 92 18 62 18 38 C18 20 32 8 50 8 C68 8 82 20 82 38 "
        "C82 46 79 52 75 58 L66 63 L68 71 C63 80 56 88 50 92 Z "
        "M38 37 A12 12 0 1 0 62 37 A12 12 0 1 0 38 37 Z"
    ),
    # Play triangle with fold cut lines radiating from near the centre
    # to the top-left, bottom-left and tip corners.
    "play_store": _cut(
        "M28 12 L88 50 L28 88 Z "
        "M45.3 41.9 L33.3 16.9 L28.8 19.1 L40.8 44.1 Z "
        "M45.3 58.1 L33.3 83.1 L28.8 80.9 L40.8 55.9 Z "
        "M50 47.5 L82 47.5 L82 52.5 L50 52.5 Z"
    ),
    # Chrome ball: filled disc, annular cut around filled centre,
    # three segment cut lines radiating to the rim.
    "chrome": _cut(
        "M8 50 A42 42 0 1 0 92 50 A42 42 0 1 0 8 50 Z "
        "M23 50 A27 27 0 1 0 77 50 A27 27 0 1 0 23 50 Z "
        "M33 50 A17 17 0 1 0 67 50 A17 17 0 1 0 33 50 Z "
        "M74.8 38.9 L87.3 31.6 L84.5 26.9 L72 34.1 Z "
        "M47.3 77 L52.7 77 L52.7 91.5 L47.3 91.5 Z "
        "M28 34.1 L15.5 26.9 L12.7 31.6 L25.2 38.9 Z"
    ),
    # Envelope block with the Gmail M cut through it.
    "gmail": _cut(
        "M18 22 L82 22 A8 8 0 0 1 90 30 L90 70 A8 8 0 0 1 82 78 "
        "L18 78 A8 8 0 0 1 10 70 L10 30 A8 8 0 0 1 18 22 Z "
        "M16 74 L16 28 L50 52 L84 28 L84 74 L74 74 L74 44 L50 62 "
        "L26 44 L26 74 Z"
    ),
    # Shopping bag with handle arc and letter S cut out of it.
    "shopee": _cut(
        "M22 22 L78 22 L84 82 C84 88 80 92 74 92 L26 92 "
        "C20 92 16 88 16 82 Z "
        "M37 44 L37 35 C37 27 63 27 63 35 L63 44 L55 44 L55 36 "
        "C55 32 45 32 45 36 L45 44 Z "
        "M62 52 C58 46 44 45 40 51 C36 57 42 62 50 64 "
        "C59 66 64 70 61 77 C58 84 43 85 38 78 L45 73 "
        "C48 78 54 78 55 74 C56 70 50 69 44 67 "
        "C36 64 33 56 37 50 C42 42 58 41 64 48 Z"
    ),
    # TikTok note with cyan/red echo offsets behind the white note.
    "tiktok": (
        '<g transform="translate(-4 -3)" color="#25F4EE">'
        + F("M54 72 L54 12 C61 21 70 26 82 27 L82 43 C75 43 70 41 67 37 L67 72 Z")
        + C(40, 70, 19) + "</g>"
        + '<g transform="translate(4 3)" color="#FE2C55">'
        + F("M54 72 L54 12 C61 21 70 26 82 27 L82 43 C75 43 70 41 67 37 L67 72 Z")
        + C(40, 70, 19) + "</g>"
        + F("M54 72 L54 12 C61 21 70 26 82 27 L82 43 C75 43 70 41 67 37 L67 72 Z")
        + C(40, 70, 19)
    ),
    # Script-ish P: bowl up top, stem running below the baseline
    # and curling left at the foot.
    "pinterest": (
        S("M42 78 L42 18 C56 13 72 19 72 33 C72 47 58 53 42 51", w=13)
        + S("M42 76 C40 86 32 90 26 86", w=13)
    ),
    # Clyde-like blob: horn bumps on top, wider base, oval eyes and
    # a smile cut out.
    "discord": _cut(
        "M22 26 C24 16 34 12 42 18 C46 21 54 21 58 18 C66 12 76 16 78 26 "
        "C86 36 90 52 88 68 C87 80 80 86 70 85 C62 84 56 80 50 80 "
        "C44 80 38 84 30 85 C20 86 13 80 12 68 C10 52 14 36 22 26 Z "
        "M30 52 A6 10 0 1 0 42 52 A6 10 0 1 0 30 52 Z "
        "M58 52 A6 10 0 1 0 70 52 A6 10 0 1 0 58 52 Z "
        "M38 66 C44 72 56 72 62 66 L62 71 C56 77 44 77 38 71 Z"
    ),
    # CapCut ribbon X (reference: black sideways hourglass ribbon):
    # filled bowtie with left stem and centre notch.
    "capcut": F(
        "M14 14 L86 14 L86 32 L58 50 L86 68 L86 86 L14 86 L14 68 L42 50 L14 32 Z"
    ),
    # ChatGPT knot (reference: black interlocked knot): six capsules
    # laid along the edges of a hexagon ring.
    "chatgpt": "".join(
        f'<g transform="rotate({a} 50 50)">'
        '<rect x="27" y="9" width="46" height="21" rx="10.5" fill="none" '
        'stroke="currentColor" stroke-width="8.5"/></g>'
        for a in (0, 60, 120, 180, 240, 300)),
    # Four-point sparkle with concave sides.
    "gemini": F(
        "M50 6 C54 30 70 46 94 50 C70 54 54 70 50 94 "
        "C46 70 30 54 6 50 C30 46 46 30 50 6 Z"
    ),
    # Brave lion (reference: orange lion head, white face): shield mane
    # silhouette with face, eyes, nose and chin cut out.
    "brave": _cut(
        "M50 6 L68 14 L84 12 L82 34 L90 48 L82 66 L76 84 L50 96 "
        "L24 84 L18 66 L10 48 L18 34 L16 12 L32 14 Z "
        "M30 34 C36 26 64 26 70 34 C76 44 74 58 64 66 "
        "L50 76 L36 66 C26 58 24 44 30 34 Z "
        "M50 78 L62 84 L50 90 L38 84 Z"
    ) + F("M34 46 L46 43 L41 52 Z") + F("M54 43 L66 46 L59 52 Z")
      + F("M42 58 L58 58 L50 67 Z"),
    # Rounded-square spiral G: outer square winding in to a centre bar.
    "gopay": S("M84 38 L84 16 L16 16 L16 84 L84 84 L84 52 L50 52", w=13),
    # Compact lowercase "im3" as thick stroke letterforms.
    "myim3": (
        C(12, 24, 5.5)
        + S("M12 38 L12 74", w=9)
        + S("M24 74 L24 38 "
            "M24 54 L24 47 C24 39 28 36 32 36 C37 36 40 40 40 47 L40 74 "
            "M40 47 C40 39 44 36 48 36 C53 36 56 40 56 47 L56 74", w=9)
        + S("M66 42 C70 36 80 35 84 41 C88 47 84 54 76 56 "
            "C85 58 89 64 85 70 C81 76 70 76 65 70", w=9)
    ),
}
