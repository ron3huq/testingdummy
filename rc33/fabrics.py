"""Tournament outfield patterns. All coordinates refer to the mobile uniform atlas."""

import math
from PIL import ImageDraw, ImageFont
import numpy as np

# Standard name on the inside neck tape. Sleeve and short markings are rotated
# independently of chest marks in the mobile atlas.
TAPE = dict(
    POR="PORTUGAL",
    BRA="BRASIL",
    FRA="FRANCE",
    ENG="ENGLAND",
    HRV="HRVATSKA",
    KOR="KOREA",
    AUS="AUSTRALIA",
    JPN="JAPAN",
    GER="DEUTSCHLAND",
    ESP="ESPAÑA",
    ARG="ARGENTINA",
    BEL="BELGIUM",
    COL="COLOMBIA",
    MEX="MÉXICO",
    MAR="MAROC",
    IRN="IRAN",
    DEN="DANMARK",
    SUI="SUISSE",
    URY="URUGUAY",
    PER="PERÚ",
)


def tone(a, b, t):
    def rgb(c):
        return tuple(bytes.fromhex(c[1:])) if isinstance(c, str) else c

    return tuple(round(i + (j - i) * t) for i, j in zip(rgb(a), rgb(b)))


def flatlock(d, path, c, ink, width=2):
    d.line(path, fill=tone(c, ink, 0.17), width=width, joint="curve")
    for (a, b), (x, y) in zip(path, path[1:]):
        steps = max(1, int(math.hypot(x - a, y - b) / 5))
        for i in range(steps):
            u = a + (x - a) * i / steps
            v = b + (y - b) * i / steps
            d.line(
                (u + 2, v, u + 2 + (x - a) * 0.48 / steps, v + (y - b) * 0.48 / steps),
                fill=tone(c, ink, 0.25),
            )


def sleeve_art(im, code, home, style, sleeve, nike, adidas):
    c, short, sock, trim, ink, legink = style
    d = ImageDraw.Draw(im)
    for mirrored in [False, True]:

        def x(v):
            return 1023 - v if mirrored else v

        def line(points, color, w=1):
            d.line([(x(i), j) for i, j in points], fill=color, width=w, joint="curve")

        def box(a, b, z, y, color):
            d.rectangle((min(x(a), x(z)), b, max(x(a), x(z)), y), fill=color)

        # Long outer arm and the narrower short-sleeve island use different
        # scales. Protect the neighbouring sock and short panels.
        for left, top, right, bottom in [(0, 67, 347, 345), (246, 346, 378, 601)]:
            if code == "HRV":
                for i in range(left, right, 63):
                    for j in range(top, bottom, 63):
                        box(
                            i,
                            j,
                            min(right, i + 62),
                            min(bottom, j + 62),
                            (
                                trim
                                if ((i - left) // 63 + (j - top) // 63) % 2
                                else sleeve
                            ),
                        )
                continue
            box(left, top, right, bottom, sleeve)
            if code in nike:
                strand = (
                    {
                        "FRA": "#74a8ee",
                        "AUS": "#167248",
                        "POR": "#690827",
                        "BRA": "#c89e17",
                        "KOR": "#922d41",
                        "ENG": "#bdc6d3",
                    }.get(code, ink)
                    if home
                    else trim
                )
                if code == "ENG" and not home:
                    strand = "#821126"
                if code == "AUS" and not home:
                    strand = "#9cf2af"
                if code == "BRA" and not home:
                    strand = "#69a0ed"
                # Bands of staggered dashes across the raglan, tapering
                # towards the cuff. The weave changes direction every band.
                for v in range(top + 3, bottom - 2, 4):
                    for u in range(left + 1, right - 3, 7):
                        phase = (v - top) * 0.042 + math.sin((u - left) * 0.046)
                        factor = (0.5 + 0.5 * math.cos(phase * 2)) ** 2
                        k = (u - left) / (right - left)
                        level = (0.06 + 0.36 * factor) * (0.3 + 0.7 * k)
                        if code == "AUS" and home:
                            level *= 2.3
                        if home and code == "FRA":
                            level *= 1.9
                        if (v + u) % 11 < 4:
                            level *= 0.4
                        line(
                            [(u, v), (u + 4, v + (2 if math.sin(phase) > 0 else -2))],
                            tone(sleeve, strand, level),
                            2,
                        )
                box(left, top, left + 4, bottom, tone(sleeve, c, 0.55))
            elif code in adidas:
                stripe = ink
                if code == "ARG" and home:
                    stripe = "#22252d"
                if code == "JPN" and not home:
                    stripe = "#f7f7f7"
                if code == "ESP" and not home:
                    stripe = "#e83b26"
                if code == "MAR" and home:
                    stripe = "#046441"
                if home and code == "IRN":
                    stripe = "#bf2028"
                for j in range(3):
                    y = round((top + bottom) * 0.5) - 12 + j * 12
                    line(
                        [(right - 1, y - 5), (right - 33, y), (right - 75, y)],
                        stripe,
                        6,
                    )
                if code in ("GER", "MAR", "IRN", "MEX", "ESP"):
                    box(left, top, left + 6, bottom, ink if code != "MAR" else trim)
            elif code == "DEN":
                for i in range(4):
                    u = left + 14 + 25 * i
                    line(
                        [(u + 11, top + 80), (u, top + 107), (u + 11, top + 134)],
                        trim,
                        7,
                    )
                box(left, top, left + 5, bottom, "#183351")
            elif code in ("URY", "SUI", "PER"):
                box(left, top, left + 5, bottom, trim)
                box(left + 9, top, left + 10, bottom, trim)
            flatlock(
                d, [(x(left + 9), top + 3), (x(left + 9), bottom - 2)], sleeve, ink
            )
        # Stitching along the shorts waistband and hem. Keep second colour
        # markings on the fabric rather than bleeding over the edge of a sock.
        flatlock(d, [(x(23), 614), (x(23), 991)], short, legink)
        for u in [296, 302, 308]:
            line([(u, 616), (u, 992)], tone(short, legink, 0.085), 2)
        if code in nike:
            stripe = (
                trim if code in ("POR", "BRA", "FRA") else tone(short, legink, 0.26)
            )
            box(4, 761, 311, 773, stripe)
            box(6, 765, 307, 768, tone(stripe, short, 0.45))
            for j in range(10):
                line([(10 + j * 5, 778), (10 + j * 5, 783)], stripe, 2)
        if code == "DEN":
            for u in range(21, 305, 29):
                line([(u + 9, 744), (u, 768), (u + 9, 792)], legink, 6)
        if code == "PER":
            line([(10, 777), (317, 777)], "#c59746", 3)
        if code == "POR" and home:
            # Ribbing on the rear red calf tape.
            for y in range(367, 562, 6):
                d.line(
                    (
                        (800 if mirrored else 0) + 144,
                        y,
                        (800 if mirrored else 0) + 162,
                        y + 3,
                    ),
                    fill="#a01726",
                    width=2,
                )


def shirt(panel, code, home, back, style):
    c, short, sock, trim, ink, legink = style
    d = ImageDraw.Draw(panel)
    w, h = panel.size
    if not back:
        if code == "POR" and not home:
            # The away compass motif forms larger broken crosses across the
            # chest. Leave open fabric at the hem, collar and shoulder seams.
            for y in range(34, 375, 11):
                for x in range(6, w, 11):
                    a = abs((x + 22) % 77 - 38)
                    b = abs((y + 17) % 77 - 38)
                    if min(a, b) > 8 and abs(a - b) > 5:
                        continue
                    v = 3 if min(a, b) < 9 else 2
                    thread = tone(c, trim, 0.58 * min(1, (392 - y) / 131))
                    d.line((x - v, y, x + v, y), fill=thread)
                    d.line((x, y - v, x, y + v), fill=thread)
        if code in ("FRA", "KOR") and not home:
            rng = np.random.default_rng(2018)
            for _ in range(1550 if code == "FRA" else 450):
                x, y = map(int, rng.integers([0, 0], [266, 435]))
                red = x % 2
                if code == "KOR":
                    if abs((x + 2 * y) % 125 - 62) > 23:
                        continue
                    red = (y // 42) % 2
                color = "#b91d3b" if red else "#164787"
                d.line(
                    (x, y, x + (1 if code == "FRA" else 6), y - 2),
                    fill=tone(c, color, 0.62),
                    width=1 if code == "FRA" else 2,
                )
        if code == "DEN":
            for y in range(25, 433, 26):
                d.line([(13, y), (240, y + 25)], fill=tone(c, trim, 0.11), width=4)
                d.line([(253, y), (26, y + 25)], fill=tone(c, trim, 0.11), width=4)
        if code == "SUI" and home:
            for contour in range(50):
                points = [
                    (
                        x,
                        7 * contour
                        + round(
                            12 * math.cos(0.051 * x + 0.12 * contour)
                            + 7 * math.sin(0.12 * x - 0.07 * contour)
                        ),
                    )
                    for x in range(0, 267, 3)
                ]
                d.line(points, fill=tone(c, "#660829", 0.28), width=2)
        if code == "URY" and home:
            for n in range(21):
                a = math.pi * n / 10
                d.line(
                    [(133, 177), (133 + 215 * math.cos(a), 177 + 215 * math.sin(a))],
                    fill=tone(c, ink, 0.08),
                    width=5,
                )
            for r in [61, 90, 118]:
                d.ellipse(
                    (133 - r, 177 - r, 133 + r, 177 + r),
                    outline=tone(c, ink, 0.095),
                    width=3,
                )
        if code == "BEL" and home:
            for cx in range(-24, 318, 52):
                diamond = [(cx - 27, 133), (cx, 80), (cx + 27, 133), (cx, 186)]
                d.polygon(diamond, fill="#241d24")
                d.line(diamond + [diamond[0]], fill="#e8ac45", width=4)
                d.line([(cx - 7, 105), (cx + 8, 157)], fill="#8c2231", width=4)
        if code == "JPN" and not home:
            for j in range(3):
                for n in range(11):
                    d.line(
                        (
                            n * 26,
                            235 + j * 17 - n * 11,
                            n * 26 + 23,
                            225 + j * 17 - n * 11,
                        ),
                        fill=tone(c, "#647184", 0.18 + 0.055 * n),
                        width=9,
                    )
        if code == "BRA" and not home:
            for x in range(0, 266, 8):
                for y in range(0, 419, 13):
                    v = abs((x - 133) / 2) + abs(y - 181) / 3
                    d.line(
                        (x, y, x + 4, y - 7),
                        fill=tone(c, "#172787", 0.62 if 38 < v < 74 else 0.18),
                        width=3,
                    )
        if code == "ESP" and not home or code == "GER" and not home:
            for y in range(0, 435, 14):
                for x in range(-12, 270, 24):
                    shade = tone(
                        c,
                        "#095e66" if code == "GER" else "#748caa",
                        (0.18 if code == "ESP" else 0.55)
                        * (0.55 + 0.45 * math.cos((x + y) * 0.086)),
                    )
                    d.line(
                        [(x, y + 8), (x + 12, y), (x + 24, y + 8)], fill=shade, width=5
                    )
        if code == "ARG" and home:
            for x in [2, 108, 214]:
                for j in range(0, 432, 4):
                    d.line((x, j, x + 44, j + 3), fill=tone(trim, c, 0.27), width=1)
        if code == "COL" and not home:
            for i in range(11):
                d.line(
                    (-2, 189 + 6 * i, 268, 68 + 6 * i),
                    fill=tone(c, "#051747", 0.7),
                    width=3,
                )
            d.line((0, 260, 270, 139), fill="#ff7b2a", width=3)
    for x, s in [(1, 1), (264, -1)]:
        flatlock(
            d,
            [(x + 6 * s, 60), (x + 12 * s, 148), (x + 6 * s, 328), (x + 7 * s, 412)],
            c,
            ink,
        )
    flatlock(d, [(8, 417), (258, 417)], c, ink)
    if back:
        d.rectangle((125, 0, 141, 41), fill=trim)
        d.line((133, 0, 133, 39), fill=tone(trim, c, 0.5), width=2)
        d.text(
            (133, 51),
            TAPE[code],
            font=ImageFont.truetype("DejaVuSans-Bold.ttf", 9),
            anchor="mm",
            fill=ink,
        )
    else:
        # Collar arc in torso UV space. Game name and number layers remain clear.
        edge = (
            trim
            if code in ("BRA", "IRN", "MAR", "DEN", "PER", "JPN")
            else tone(c, ink, 0.13)
        )
        d.arc((81, -30, 185, 53), 0, 180, fill=edge, width=6)
        d.arc((81, -30, 185, 57), 0, 180, fill=tone(edge, c, 0.56), width=2)
        if code in ("JPN", "IRN", "PER", "GER"):
            d.line([(84, 21), (133, 62), (182, 21)], fill=edge, width=6)
        if code == "ENG":
            d.rectangle((131, 17, 135, 42), fill=trim)
            d.rectangle((122, 26, 144, 30), fill=trim)


def weave(im):
    """Deterministic knit and seam contrast. No random noise between builds."""
    from PIL import Image

    y, x = np.ogrid[:1024, :1024]
    yarn = (
        1 + 0.014 * np.sin(x * 1.94 + y * 0.11) + 0.009 * np.cos(y * 1.37 - x * 0.035)
    )
    warp = 0.009 * np.sin(x * 0.062 + y * 0.009) + 0.012 * np.cos(x * 0.109 - y * 0.008)
    return Image.fromarray(
        np.clip(np.asarray(im) * (yarn + warp)[:, :, None], 0, 255).astype("uint8")
    )
