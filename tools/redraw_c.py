from glyphs import S, F, C, R, SW

REDRAW_C = {
    # Geometric M emblem (user reference 2026-12-16): white square frame
    # with the thick angular M and diagonal corner stripes cut out of it,
    # leaving the top trapezoid, side bands, bottom crown and the small
    # top-right / bottom-left corner triangles.
    "mobile_legends": (
        # White regions drawn directly; the gaps between them form the
        # black M ribbon and the diagonal corner stripes.
        # Top trapezoid above the M's V notch.
        '<g transform="translate(-6 -6) scale(1.12)">'
        '<path d="M26 12 L60 12 C72 14 80 24 84 38 L70 32 L50 41 '
        'L35 29 Z" fill="currentColor"/>'
        # Side bands + bottom crown in one silhouette; inner edges trace
        # the M stems and the crown peak under the centre V.
        '<path d="M12 25 L27 39 L27 64 L34 74 L40 64 L40 45 L50 57 '
        'L60 45 L60 64 L67 74 L73 64 L73 37 L88 41 L88 66 L74 88 '
        'L38 88 L12 62 Z" fill="currentColor"/>'
        # Corner triangles cut off by the diagonal stripes.
        '<path d="M72 12 L88 12 L88 28 Z" fill="currentColor"/>'
        '<path d="M12 74 L12 88 L26 88 Z" fill="currentColor"/></g>'
    ),
    # Full-face racing helmet in side profile: visor slot, chin bar,
    # mouth vent and neck opening cut out of the filled shell.
    "fr_legends": (
        '<path d="M22 84 L20 54 C20 30 34 12 56 12 '
        'C74 12 88 26 90 44 L90 52 L80 58 L90 64 L90 78 '
        'C90 84 86 86 80 86 L30 86 C25 86 22 86 22 84 Z '
        'M50 32 L82 32 C86 32 88 36 87 42 L85 50 L56 50 '
        'C48 50 44 38 50 32 Z '
        'M64 68 L84 68 L84 76 L66 76 Z '
        'M34 86 L34 74 C34 66 48 64 54 72 L56 86 Z" '
        'fill-rule="evenodd" fill="currentColor"/>'
    ),
    # Tilted square ring with a small square hole, diamond orientation.
    "roblox": (
        '<path d="M50 8 L92 50 L50 92 L8 50 Z '
        'M50 38 L62 50 L50 62 L38 50 Z" '
        'fill-rule="evenodd" fill="currentColor"/>'
    ),
    # Filled folder with M and T letterforms cut out of the front.
    "mt_manager": (
        '<path d="M10 28 C10 22 14 18 20 18 L40 18 L50 28 L80 28 '
        'C86 28 90 32 90 38 L90 76 C90 82 86 86 80 86 L20 86 '
        'C14 86 10 82 10 76 Z '
        'M18 72 L18 44 L25 44 L30 54 L35 44 L42 44 L42 72 L35 72 '
        'L35 56 L30 64 L25 56 L25 72 Z '
        'M52 44 L80 44 L80 51 L69.5 51 L69.5 72 L62.5 72 L62.5 51 '
        'L52 51 Z" fill-rule="evenodd" fill="currentColor"/>'
    ),
    # Rounded square with a terminal prompt inside.
    "devmcp": (
        R(12, 12, 76, 76, 18)
        + S("M30 32 L52 50 L30 68", w=11)
        + S("M56 68 L74 68", w=11)
    ),
    # Terminal window: title bar with three dots, prompt below.
    "devbox": (
        R(12, 18, 76, 64, 12)
        + S("M12 36 L88 36", w=8)
        + C(24, 27, 4) + C(36, 27, 4) + C(48, 27, 4)
        + S("M28 50 L42 60 L28 70", w=10)
        + S("M50 72 L68 72", w=10)
    ),
    # Open-jaw wrench on the diagonal, jaw at top-right.
    "drxtool": (
        S("M69 15 A19 19 0 1 0 85 37", w=13)
        + S("M54 48 L24 78", w=17)
    ),
    # Two layered clone windows, S on the front window.
    "sclone": (
        S("M42 18 L76 18 C84 18 88 22 88 30 L88 58")
        + R(12, 32, 56, 56, 14)
        + S("M50 48 C46 42 36 41 32 47 C28 53 34 57 40 59 "
            "C47 61 51 64 48 70 C45 76 34 76 29 70", w=9)
    ),
    # Wifi arcs over a lightning bolt.
    "sapay": (
        S("M12 34 C32 12 68 12 88 34", w=11)
        + S("M26 50 C39 36 61 36 74 50", w=11)
        + F("M58 54 L36 82 L48 82 L42 94 L66 66 L53 66 Z")
    ),
    # Filled smiley with cut-out face and a peeled sticker corner.
    "sstiker": (
        '<path d="M50 8 A42 42 0 1 0 50 92 A42 42 0 1 0 50 8 Z '
        'M36 34 A6 6 0 1 0 36 46 A6 6 0 1 0 36 34 Z '
        'M64 34 A6 6 0 1 0 64 46 A6 6 0 1 0 64 34 Z '
        'M30 58 C38 76 62 76 70 58 C62 66 38 66 30 58 Z '
        'M58 88 L88 58 L96 96 Z" '
        'fill-rule="evenodd" fill="currentColor"/>'
    ),
    # Flowing script-m wave: two rounded humps, deep middle dip.
    "muse": (
        S("M16 84 C16 52 18 28 30 24 C42 20 46 42 52 58 "
          "C58 40 64 24 74 26 C84 28 84 54 84 80", w=12.5)
    ),
    # PLN Mobile: big bolt over two wave lines (reference: bolt top-right
    # over PLN/mobile wordmark; waves keep it recognisable at small size).
    "pln_mobile": (
        F("M62 6 L30 52 L46 52 L38 82 L74 34 L56 34 Z")
        + S("M14 78 C23 71 32 71 41 78 C50 85 59 85 68 78 C75 73 82 72 88 76", w=8)
        + S("M14 90 C23 83 32 83 41 90 C50 97 59 97 68 90 C75 85 82 84 88 88", w=8)
    ),
    # Speedometer gauge: thick arc, ticks, needle, hub, base.
    "speedtest": (
        S("M12 62 A38 38 0 0 1 88 62", w=11)
        + S("M50 30 L50 38 M25 47 L32 51 M75 47 L68 51", w=7)
        + S("M50 62 L68 40", w=10)
        + C(50, 62, 9)
        + S("M24 84 L76 84", w=10)
    ),
    # Filled shield with an S-curved lightning ribbon cut out.
    "swift_backup": (
        '<path d="M50 8 L84 18 L84 46 C84 70 68 86 50 94 '
        'C32 86 16 70 16 46 L16 18 Z '
        'M66 22 C54 34 44 42 36 50 L50 50 '
        'C46 60 40 70 34 80 C48 68 60 56 68 46 L54 46 '
        'C58 38 62 30 66 22 Z" '
        'fill-rule="evenodd" fill="currentColor"/>'
    ),
    # Magnifier with a check inside.
    "virustotal": (
        C(44, 44, 32, fill=False)
        + S("M30 45 L41 56 L60 32", w=10)
        + S("M68 68 L88 88", w=13)
    ),
    # Telegram paper plane (Turrit reference icon): filled plane with
    # the centre fold cut out.
    "turrit": (
        '<path fill-rule="evenodd" fill="currentColor" d="'
        'M90 12 L12 44 C8 46 8 52 12 54 L31 60 L38 83 '
        'C39 88 45 89 49 85 L59 74 L77 89 C81 92 87 90 88 85 '
        'L95 18 C95 13 94 10 90 12 Z '
        'M84 22 L36 62 L42 62 L84 30 Z '
        'M36 62 L54 70 L44 80 Z"/>'
    ),
}
