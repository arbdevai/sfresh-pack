"""S Fresh Pack redraw wave D: brand-recognizable vector glyphs.

Hand-authored from descriptions only (no copied assets). Every glyph lives
in a 0..100 box, mostly within 6..94, as thick white (currentColor) shapes.
Cutouts are single paths with fill-rule="evenodd".
"""
import math

from glyphs import S, F, C, R, SW


def _hole(cx, cy, r):
    """Circle subpath for use inside an evenodd cutout path."""
    return (f"M{cx - r} {cy} a{r} {r} 0 1 0 {2 * r} 0 "
            f"a{r} {r} 0 1 0 {-2 * r} 0 Z")


def _evenodd(d):
    return f'<path d="{d}" fill="currentColor" fill-rule="evenodd"/>'


def _ellipse(cx, cy, rx, ry):
    return (f"M{cx - rx} {cy} a{rx} {ry} 0 1 0 {2 * rx} 0 "
            f"a{rx} {ry} 0 1 0 {-2 * rx} 0 Z")


def _gear(cx, cy, r_out, r_in, teeth, hole_r):
    """Chunky gear polygon with a circular hole, as an evenodd path."""
    pitch = 360.0 / teeth
    start = -90.0 - 0.38 * pitch  # one tooth centred at the top
    pts = []
    for i in range(teeth):
        a0 = start + i * pitch
        for frac, r in ((0.0, r_in), (0.18, r_out), (0.58, r_out), (0.76, r_in)):
            a = math.radians(a0 + frac * pitch)
            pts.append(f"{cx + r * math.cos(a):.1f} {cy + r * math.sin(a):.1f}")
    d = "M" + " L".join(pts) + " Z " + _hole(cx, cy, hole_r)
    return _evenodd(d)


REDRAW_D = {
    # Open book with a crescent + star above the spine.
    "alquran_pro": (
        F("M62 8 C50 9 40 15 40 22 C40 29 50 35 62 36 "
          "C54 32 49 27 49 22 C49 17 54 12 62 8 Z")
        + F("M71 15 L73 20 L78 22 L73 24 L71 29 L69 24 L64 22 L69 20 Z")
        + S("M50 46 C40 38 26 36 14 40 L14 82 C26 78 40 80 50 87 "
            "C60 80 74 78 86 82 L86 40 C74 36 60 38 50 46 Z M50 46 L50 87")
        + S("M24 54 C31 52 38 53 43 56 M76 54 C69 52 62 53 57 56", w=6.5)
    ),
    # Bold geometric A, flat apex shifted right for a slight italic slant,
    # triangular counter cut out above a thick crossbar.
    "apkmirror": _evenodd(
        "M14 88 L52 12 L68 12 L90 88 L72 88 L66 70 L38 70 L32 88 Z "
        "M52 38 L60 56 L45 56 Z"
    ),
    # Thick V, right arm taller, solid leaf sprouting from its top.
    "viola_next": (
        S("M16 28 L44 84 L78 20", w=15)
        + F("M79 21 C78 11 84 4 94 4 C95 14 89 21 79 21 Z")
    ),
    # Speech bubble with a filled gear overlapping its bottom-right corner.
    "wa_enhancer": (
        S("M24 14 L76 14 C84 14 88 18 88 26 L88 48 C88 56 84 60 76 60 "
          "L46 60 L26 80 L26 60 L24 60 C16 60 12 56 12 48 L12 26 "
          "C12 18 16 14 24 14 Z")
        + C(28, 37, 5) + C(44, 37, 5) + C(60, 37, 5)
        + _gear(72, 74, 20, 15, 8, 6.5)
    ),
    # Paw print: wide filled pad under four oval toe beans.
    "pawxy": (
        F(_ellipse(19, 44, 9, 12)) + F(_ellipse(37, 27, 10, 13))
        + F(_ellipse(63, 27, 10, 13)) + F(_ellipse(81, 44, 9, 12))
        + F("M50 52 C65 52 79 64 79 77 C79 87 68 93 50 93 "
            "C32 93 21 87 21 77 C21 64 35 52 50 52 Z")
    ),
    # Android robot head: filled dome, two antennae, eye dots cut out.
    "native_detector": (
        S("M34 26 L23 10 M66 26 L77 10", w=9)
        + _evenodd(
            "M16 70 L16 52 C16 32 31 18 50 18 C69 18 84 32 84 52 L84 70 "
            "Q84 78 76 78 L24 78 Q16 78 16 70 Z "
            + _hole(36, 52, 5.5) + " " + _hole(64, 52, 5.5)
        )
    ),
    # Smaller Android head centred inside a thick circle ring.
    "patch_inti": (
        C(50, 50, 38, fill=False)
        + S("M38 40 L32 29 M62 40 L68 29", w=7.5)
        + _evenodd(
            "M26 66 L26 54 C26 42 36 34 50 34 C64 34 74 42 74 54 L74 66 "
            "Q74 71 69 71 L31 71 Q26 71 26 66 Z "
            + _hole(40, 54, 4.5) + " " + _hole(60, 54, 4.5)
        )
    ),
    # KsuWebUI (reference fg: browser window outline with header line
    # and two content lines).
    "ksu_webui": (
        R(14, 14, 72, 72, 10)
        + S("M14 34 L86 34", w=8)
        + C(24, 24, 3.5) + C(36, 24, 3.5)
        + S("M26 52 L74 52 M26 68 L58 68", w=8.5)
    ),
    # Theatrical mask: pointed-chin oval, almond eye holes and a smile
    # cut out, three decorative crest strokes radiating above.
    "alpha": (
        S("M50 13 L50 6 M31 19 L25 10 M69 19 L75 10", w=8)
        + _evenodd(
            "M50 16 C70 16 84 31 84 51 C84 72 68 89 50 93 "
            "C32 89 16 72 16 51 C16 31 30 16 50 16 Z "
            "M26 49 C32 41 43 41 47 49 C43 57 32 57 26 49 Z "
            "M53 49 C57 41 68 41 74 49 C68 57 57 57 53 49 Z "
            "M35 67 C42 79 58 79 65 67 C57 72 43 72 35 67 Z"
        )
    ),
    # Lowercase i (dot + rounded stem) inside a thick ring.
    "devcheck": (
        C(50, 50, 38, fill=False)
        + C(50, 32, 7)
        + R(43, 46, 14, 30, 7, fill=True)
    ),
    # Flow/Whisk (reference fg: white trapezoid play shape with a
    # soft rainbow edge on the right).
    "flow": (
        F("M24 30 C24 24 28 20 34 22 L72 38 C80 41 80 59 72 62 "
          "L34 78 C28 80 24 76 24 70 Z")
        + '<path d="M72 38 C80 41 80 59 72 62 L64 65 C70 56 70 44 64 35 Z" fill="#F59E0B" opacity="0.85"/>'
    ),
    # Vinyl record: filled disc with two groove rings and the centre
    # label hole cut out, tonearm arcing in from a top-right pivot.
    "gramophone": (
        _evenodd(
            _ellipse(42, 56, 34, 34) + " "
            + _hole(42, 56, 26) + " " + _hole(42, 56, 22) + " "
            + _hole(42, 56, 13) + " " + _hole(42, 56, 9) + " "
            + _hole(42, 56, 3.5)
        )
        + S("M84 16 C90 36 86 56 72 68", w=9)
        + C(84, 16, 8) + C(71, 69, 5)
    ),
    # Person silhouette (head + shoulders) split by a vertical cut
    # running through both halves.
    "hma_oss": _evenodd(
        _hole(50, 33, 17) + " "
        "M16 90 L16 84 C16 68 32 58 50 58 C68 58 84 68 84 84 L84 90 Z "
        "M46.5 17.5 L53.5 17.5 L53.5 48.5 L46.5 48.5 Z "
        "M46.5 60 L53.5 60 L53.5 90 L46.5 90 Z"
    ),
    # Speedometer: dial arc with tick marks and needle, ECG pulse
    # line running underneath.
    "hp_monitor": (
        S("M14 62 A36 36 0 0 1 86 62")
        + S("M23 62 L30 62 M31 43 L36 48 M50 35 L50 42 "
            "M69 43 L64 48 M77 62 L70 62", w=7)
        + S("M50 62 L67 42", w=9)
        + C(50, 62, 7)
        + S("M20 84 L36 84 L43 74 L51 90 L57 84 L80 84", w=8)
    ),
    # Swirl of three thick comma arcs (round head + tapering sweep),
    # rotated 120 degrees apart.
    "indosat": "".join(
        f'<g transform="rotate({a} 50 50)">'
        + S("M50 16 A34 34 0 0 1 83 44", w=13)
        + C(50, 16, 9)
        + "</g>"
        for a in (0, 120, 240)
    ),
    # Settings-variant gear: chunky 6-tooth ring with a centre dot,
    # distinct from the 8-spoke settings gear.
    "setelan": _gear(50, 50, 42, 32, 6, 17) + C(50, 50, 8),
    # Recorder: microphone with sound arcs.
    "recorder": (
        R(40, 10, 20, 42, 10, fill=True)
        + S("M26 44 C26 62 36 72 50 72 C64 72 74 62 74 44", w=9)
        + S("M50 72 L50 86 M34 88 L66 88", w=9)
    ),
    # Sboard keyboard: rounded board with key dots and space bar.
    "sboard": (
        R(10, 24, 80, 54, 12)
        + C(26, 42, 4.5) + C(42, 42, 4.5) + C(58, 42, 4.5) + C(74, 42, 4.5)
        + C(26, 56, 4.5) + C(74, 56, 4.5)
        + S("M38 68 L62 68", w=8)
    ),
    # SIM toolkit: SIM card shape with chip.
    "sim_toolkit": (
        F("M28 10 L66 10 L84 28 L84 90 L28 90 C22 90 18 86 18 80 L18 20 C18 14 22 10 28 10 Z")
        + R(34, 44, 34, 28, 6)
    ),
    # S Fresh Pack itself: chat-like squircle S fold.
    "sfresh_pack": (
        S("M66 26 C60 16 40 14 34 26 C28 38 38 44 50 47 C63 50 70 56 65 67 C59 80 38 79 32 68", w=13)
    ),
}
