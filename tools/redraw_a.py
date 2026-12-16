"""S Fresh Pack redraw wave A — brand-recognizable glyphs, hand-authored.

Every glyph lives in a 0..100 box (mostly 8..92), thick white shapes via
currentColor. Pure path/circle/rect geometry: no text, font, emoji, image.
Cutouts use fill-rule="evenodd" so the tile shows through the hole.
"""
from glyphs import S, F, C, R, SW

REDRAW_A = {
    # Classic diagonal handset: quarter-annulus body, flared earpiece blocks
    # at the top-left and bottom-right ends.
    "phone": F("M14 30 A56 56 0 0 0 70 86 L70 68 A38 38 0 0 1 32 30 Z")
             + F("M12 34 L12 21 Q12 10 23 10 L35 10 Q44 10 43 19 L41 34 Z")
             + F("M66 59 L79 57 Q90 56 90 67 L90 79 Q90 90 79 90 L66 90 Z"),

    # Google Messages: filled rounded bubble, tail bottom-left, 3 dots cut.
    "messages": '<path fill-rule="evenodd" fill="currentColor" d="'
                'M28 14 L72 14 Q90 14 90 32 L90 52 Q90 70 72 70 L42 70 '
                'L18 90 L21 68 Q10 66 10 52 L10 32 Q10 14 28 14 Z '
                'M26 42 a6.5 6.5 0 1 0 13 0 a6.5 6.5 0 1 0 -13 0 '
                'M43.5 42 a6.5 6.5 0 1 0 13 0 a6.5 6.5 0 1 0 -13 0 '
                'M61 42 a6.5 6.5 0 1 0 13 0 a6.5 6.5 0 1 0 -13 0"/>',

    # Calculator: thick rounded outline, pill display, dot keypad with an
    # operator column (+, x, =) down the right side.
    "calculator": R(20, 8, 60, 84, 12)
                  + R(32, 19, 36, 11, 5.5, fill=True)
                  + C(35, 44, 4.5) + C(49, 44, 4.5)
                  + C(35, 60, 4.5) + C(49, 60, 4.5)
                  + C(35, 76, 4.5) + C(49, 76, 4.5)
                  + S("M60 44 L70 44 M65 39 L65 49", w=6.5)
                  + S("M60.5 55.5 L69.5 64.5 M69.5 55.5 L60.5 64.5", w=6.5)
                  + S("M60 72.5 L70 72.5 M60 79.5 L70 79.5", w=6.5),

    # Camera: filled body, viewfinder bump, lens ring cut + center dot,
    # flash dot cut top-right.
    "camera": F("M36 28 L42 13 L58 13 L64 28 Z")
              + '<path fill-rule="evenodd" fill="currentColor" d="'
                'M22 26 L78 26 Q92 26 92 40 L92 70 Q92 84 78 84 L22 84 '
                'Q8 84 8 70 L8 40 Q8 26 22 26 Z '
                'M33 55 a17 17 0 1 0 34 0 a17 17 0 1 0 -34 0 '
                'M73.5 38 a4.5 4.5 0 1 0 9 0 a4.5 4.5 0 1 0 -9 0"/>'
              + C(50, 55, 8),

    # Google Contacts silhouette: head circle + shoulders arc, both filled.
    "contacts": C(50, 31, 18)
                + F("M13 90 C13 67 29 57 50 57 C71 57 87 67 87 90 Z"),

    # Clock: thick ring, tick marks, 10:10 hands, center dot.
    "clock": C(50, 50, 37, fill=False)
             + S("M50 19 L50 25 M81 50 L75 50 M50 81 L50 75 M19 50 L25 50", w=6)
             + S("M34 41 L50 50 L73 37", w=10)
             + C(50, 50, 6),

    # Calendar: filled page, header band split by a cut slot, binder rings
    # on top, day dots cut out of the body.
    "calendar": S("M32 10 L32 24 M68 10 L68 24", w=9)
                + '<path fill-rule="evenodd" fill="currentColor" d="'
                  'M24 20 L76 20 Q86 20 86 30 L86 78 Q86 88 76 88 L24 88 '
                  'Q14 88 14 78 L14 30 Q14 20 24 20 Z '
                  'M14 40 L86 40 L86 46 L14 46 Z '
                  'M27 58 a5 5 0 1 0 10 0 a5 5 0 1 0 -10 0 '
                  'M45 58 a5 5 0 1 0 10 0 a5 5 0 1 0 -10 0 '
                  'M63 58 a5 5 0 1 0 10 0 a5 5 0 1 0 -10 0 '
                  'M27 74 a5 5 0 1 0 10 0 a5 5 0 1 0 -10 0 '
                  'M45 74 a5 5 0 1 0 10 0 a5 5 0 1 0 -10 0 '
                  'M63 74 a5 5 0 1 0 10 0 a5 5 0 1 0 -10 0"/>',

    # Android settings gear: 8 trapezoid teeth, center hole cut.
    "settings": '<path fill-rule="evenodd" fill="currentColor" '
                'stroke="currentColor" stroke-width="4" stroke-linejoin="round" d="'
                'M40.9 20.4 L43.1 10.6 L56.9 10.6 L59.1 20.4 L64.6 22.6 '
                'L72.9 17.2 L82.8 27.1 L77.4 35.4 L79.6 40.9 L89.4 43.1 '
                'L89.4 56.9 L79.6 59.1 L77.4 64.6 L82.8 72.9 L72.9 82.8 '
                'L64.6 77.4 L59.1 79.6 L56.9 89.4 L43.1 89.4 L40.9 79.6 '
                'L35.4 77.4 L27.1 82.8 L17.2 72.9 L22.6 64.6 L20.4 59.1 '
                'L10.6 56.9 L10.6 43.1 L20.4 40.9 L22.6 35.4 L17.2 27.1 '
                'L27.1 17.2 L35.4 22.6 Z '
                'M37 50 a13 13 0 1 0 26 0 a13 13 0 1 0 -26 0"/>',

    # Google Files folder: filled, tab top-left, slanted front-flap slot cut.
    "files": '<path fill-rule="evenodd" fill="currentColor" d="'
             'M20 20 L38 20 L48 32 L80 32 Q90 32 90 42 L90 74 Q90 84 80 84 '
             'L20 84 Q10 84 10 74 L10 30 Q10 20 20 20 Z '
             'M10 53 L90 45 L90 51 L10 59 Z"/>',

    # Google Photos pinwheel: 4 asymmetric teardrop petals rotated 90 deg,
    # each tip swung clockwise so the set swirls instead of reading as flower.
    "gallery": "".join(
        f'<path fill="currentColor" transform="rotate({a} 50 50)" d="'
        'M50 54 C40 45 37 27 47 13 C59 13 67 25 64 37 '
        'C61 47 55 52 50 54 Z"/>'
        for a in (0, 90, 180, 270)),

    # File manager: folder outline with a bold F stroke inside.
    "file_manager": S("M14 34 C14 27 18 23 25 23 L41 23 L49 33 L75 33 "
                      "C82 33 86 37 86 44 L86 73 C86 80 82 84 75 84 L25 84 "
                      "C18 84 14 80 14 73 Z")
                    + S("M40 73 L40 47 L62 47 M40 60 L56 60", w=10),

    # FM radio: diagonal antenna with tip dot, speaker ring left,
    # dial pill + tuning lines right.
    "radio_fm": S("M37 35 L75 13", w=8) + C(79, 11, 5)
                + R(12, 34, 76, 50, 10)
                + C(33, 59, 12, fill=False) + C(33, 59, 4.5)
                + R(53, 43, 27, 11, 5.5, fill=True)
                + S("M55 64 L78 64 M55 74 L70 74", w=7.5),

    # Sandi (passwords): diagonal key, thick ring bow bottom-left,
    # shaft to top-right with two teeth.
    "sandi": '<path fill-rule="evenodd" fill="currentColor" d="'
             'M10 70 a20 20 0 1 0 40 0 a20 20 0 1 0 -40 0 '
             'M20 70 a10 10 0 1 0 20 0 a10 10 0 1 0 -20 0"/>'
             + S("M43 57 L85 15", w=11)
             + S("M71 29 L83 41 M59 41 L69 51", w=10),

    # Google Authenticator asterisk (reference fg: coloured spokes):
    # yellow/blue/green/red spokes from one centre.
    "authenticator": (
        '<path d="M50 50 L38 16" fill="none" stroke="#FBBC04" stroke-width="13" stroke-linecap="round"/>'
        '<path d="M50 50 L66 18" fill="none" stroke="#4285F4" stroke-width="13" stroke-linecap="round"/>'
        '<path d="M50 50 L86 50" fill="none" stroke="#4285F4" stroke-width="13" stroke-linecap="round"/>'
        '<path d="M50 50 L64 82" fill="none" stroke="#EA4335" stroke-width="13" stroke-linecap="round"/>'
        '<path d="M50 50 L36 82" fill="none" stroke="#EA4335" stroke-width="13" stroke-linecap="round"/>'
        '<path d="M50 50 L14 50" fill="none" stroke="#34A853" stroke-width="13" stroke-linecap="round"/>'
    ),

    # Google Assistant (reference fg: four coloured dots, big blue
    # top-left shrinking to green top-right).
    "asistent": (
        '<circle cx="34" cy="38" r="17" fill="#4285F4"/>'
        '<circle cx="66" cy="70" r="11" fill="#FBBC04"/>'
        '<circle cx="66" cy="44" r="10" fill="#EA4335"/>'
        '<circle cx="82" cy="34" r="7" fill="#34A853"/>'
    ),

    # Google G: thick ring open at the right, horizontal bar into center
    # with the short vertical drop on the lower right.
    "google": S("M78 31 A33 33 0 1 0 78 69", w=14)
              + S("M50 50 L85 50 L85 63", w=14),
}
