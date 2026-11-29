#!/usr/bin/env python3
"""Build the missing brand assets from the same Inter outlines the mark uses.

Why this file exists
--------------------
The brand guide needs things the repo does not have: a primary lockup with the
name, a stack, a strap, a safe-zone diagram, a colour strip, favicon rasters,
social avatars and profile banners, a print sheet, and merchandise mock-ups.
Every one of them has to use the *locked* mark -- an ordinary S and an ordinary
F, Inter Bold 700, -0.03em, typed never drawn -- and the *measured* palette.

So none of it is drawn by hand here. This script instantiates the shipped
inter-latin-var.woff2 at weight 700 exactly as tools/build-marks.py does, turns
the glyphs into the same paths, and composes. If the lock ever changes, run
build-marks.py and then this, and every asset follows.

    python3 docs/softfire/tools/build-brand-kit.py
"""
import pathlib
import re

from fontTools.misc.transform import Transform
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

HERE = pathlib.Path(__file__).resolve().parent.parent
ASSETS = HERE / "assets"
OUT = ASSETS / "brand"

WEIGHT = 700
TRACKING = -0.03

# palette -- tokens.css is the source of truth. Repeated because these files
# are standalone and cannot read CSS custom properties.
CHARCOAL = "#16100D"
CHARCOAL2 = "#211812"
CREAM = "#F2E9E4"
GOLD = "#F4A300"
ORANGE = "#E85D04"
CHERRY = "#8C1C13"
EMBER = "#B33A16"
MUTED = "#A8968D"
MUTED_DEEP = "#8F7F76"

font = instantiateVariableFont(TTFont(ASSETS / "inter-latin-var.woff2"),
                               {"wght": WEIGHT}, inplace=False)
glyphs = font.getGlyphSet()
cmap = font.getBestCmap()
UPM = font["head"].unitsPerEm
CAP = font["OS/2"].sCapHeight
MONO = instantiateVariableFont(
    TTFont(ASSETS / "jetbrains-mono-latin-var.woff2"), {"wght": 400}, inplace=False)
mglyphs = MONO.getGlyphSet()
mcmap = MONO.getBestCmap()
MUPEM = MONO["head"].unitsPerEm


def _round(d, places=2):
    def fix(m):
        return f"{float(m.group(0)):.{places}f}".rstrip("0").rstrip(".")
    return re.sub(r"-?\d+\.\d+", fix, d)


def outlines(text, size, fnt=None, gs=None, cm=None, upem=None, tracking=None):
    """Return (path_d_list, advance_width, cap_height) with baseline at y=0,
    letters rising to -cap -- the convention the shipped marks use."""
    fnt = fnt or font
    gs = gs or glyphs
    cm = cm or cmap
    upem = upem or UPM
    if tracking is None:
        tracking = TRACKING
    scale = size / upem
    track = tracking * size
    paths, x = [], 0.0
    for i, ch in enumerate(text):
        gname = cm[ord(ch)]
        pen = SVGPathPen(gs)
        gs[gname].draw(TransformPen(pen, Transform(scale, 0, 0, -scale, x, 0)))
        paths.append(_round(pen.getCommands()))
        x += fnt["hmtx"][gname][0] * scale
        if i < len(text) - 1:
            x += track
    return paths, x - (track if text else 0), CAP * size / upem


def mono(text, size, tracking=0.08):
    return outlines(text, size, MONO, mglyphs, mcmap, MUPEM, tracking)


ARGC = {"M": 2, "L": 2, "T": 2, "Q": 4, "C": 6, "S": 4, "H": 1, "V": 1, "Z": 0}


def path_points(d):
    """Absolute (x, y) points a path passes through, H/V resolved.

    Pairing the numbers blindly drifts as soon as an H or a V appears -- Inter's
    outlines are full of both. This walks the commands.
    """
    tokens = re.findall(r"[A-Za-z]|-?\d+(?:\.\d+)?", d)
    pts, x, y, cmd, i = [], 0.0, 0.0, None, 0
    start = (0.0, 0.0)
    while i < len(tokens):
        t = tokens[i]
        if t.isalpha():
            cmd = t
            i += 1
            if cmd.upper() == "Z":
                x, y = start
                pts.append((x, y))
                continue
        up, rel = cmd.upper(), cmd.islower()
        args = [float(v) for v in tokens[i:i + ARGC[up]]]
        i += ARGC[up]
        ox, oy = (x, y) if rel else (0.0, 0.0)
        pairs = [(args[k] + ox, args[k + 1] + oy) for k in range(0, len(args) - 1, 2)]
        if up in ("M", "L", "T"):
            x, y = pairs[0]
            if up == "M":
                start = (x, y)
                cmd = "l" if rel else "L"
        elif up == "H":
            x = args[0] + (x if rel else 0.0)
            pairs = [(x, y)]
        elif up == "V":
            y = args[0] + (y if rel else 0.0)
            pairs = [(x, y)]
        elif up == "Q":
            pts.append(pairs[0]); x, y = pairs[1]
        elif up == "C":
            pts += pairs[:2]; x, y = pairs[2]
        elif up == "S":
            pts += pairs[:1]; x, y = pairs[1]
        pts += pairs
    return pts


def ink_x(paths):
    """Min and max x a set of path strings actually reaches.

    Advance width is not ink width: S has a wider left bearing than F, so
    centring on the advance puts the mark visibly off-centre in a round avatar.
    """
    xs = [x for q in paths for x, _ in path_points(q)]
    return min(xs), max(xs)


def label(text, size=9, fill=MUTED, tracking=0.14):
    """JetBrains Mono, upper case, wide tracking -- the document label style."""
    d, w, _ = mono(text.upper(), size, tracking)
    return "".join(
        f'<path transform="translate(0 0)" fill="{fill}" d="{p}"/>' for p in d), w


def svg(w, h, body, title, desc=None, bg=None):
    head = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
        f'width="{w}" height="{h}" role="img" aria-label="SoftFire">\n'
        f"  <title>{title}</title>\n"
    )
    if desc:
        head += f"  <desc>{desc}</desc>\n"
    if bg:
        head += f'  <rect width="{w}" height="{h}" fill="{bg}"/>\n'
    return head + body + "</svg>\n"


def tile(box, radius, fill):
    return f'<rect width="{box}" height="{box}" rx="{radius}" fill="{fill}"/>'


def sf(size, colours, cx, cy, ramp=None, gradient_id=None):
    """The mark: SF set at `size`, optically centred on (cx, cy).

    colours: one colour string, or [S colour, F colour].
    ramp: if given, (x1, x2) for a horizontal gradient across the pair.
    """
    paths, width, cap = outlines("SF", size)
    lo, hi = ink_x(paths)
    left = cx - (lo + hi) / 2
    base = cy + cap / 2
    fill = colours if ramp is None else f"url(#{gradient_id})"
    out = ""
    if ramp is not None:
        x1, x2 = ramp
        out += (
            f'<linearGradient id="{gradient_id}" gradientUnits="userSpaceOnUse" '
            f'x1="{x1:.2f}" y1="0" x2="{x2:.2f}" y2="0">'
            f'<stop offset="0" stop-color="{EMBER}"/>'
            f'<stop offset="0.55" stop-color="{ORANGE}"/>'
            f'<stop offset="1" stop-color="{GOLD}"/></linearGradient>'
        )
    for i, p in enumerate(paths):
        col = fill if ramp is not None else (
            fill if isinstance(fill, str) else fill[i])
        out += (f'<path transform="translate({left:.2f} {base:.2f})" '
                f'fill="{col}" d="{p}"/>')
    return out, width, cap


def write(name, content):
    path = OUT / name
    path.write_text(content, encoding="utf-8")
    print(f"  {name:<34} {len(content):>7} bytes")


def build_svg():
    OUT.mkdir(parents=True, exist_ok=True)

    # ---------------------------------------------------------------- lockups
    # PRIMARY LOCKUP -- mark left, wordmark right, baseline aligned to the
    # bottom of the cap. Horizontal, because a name set beside a mark reads
    # left-to-right at every size the site needs.

    def lockup(w, h, mark_fill, name_fill, strap=None, strap_fill=MUTED,
               title="", desc="", bg=None, gap_ratio=0.62):
        paths, mw, cap = outlines("SF", 44)
        n_paths, nw, ncap = outlines("SoftFire", 40)
        gap = cap * gap_ratio
        m_lo, m_hi = ink_x(paths)
        n_lo, n_hi = ink_x(n_paths)
        total = (m_hi - m_lo) + gap + (n_hi - n_lo)
        block_h = cap if not strap else cap + 10 + 13
        top = (h - block_h) / 2
        mx = (w - total) / 2 - m_lo
        nx = mx + m_hi + gap - n_lo
        body = ""
        for i, p in enumerate(paths):
            col = mark_fill if isinstance(mark_fill, str) else mark_fill[i]
            body += (f'<path transform="translate({mx:.2f} {top + cap:.2f})" '
                     f'fill="{col}" d="{p}"/>')
        for p in n_paths:
            body += (f'<path transform="translate({nx:.2f} {top + ncap:.2f})" '
                     f'fill="{name_fill}" d="{p}"/>')
        if strap:
            sd, sw, _ = mono(strap.upper(), 9, 0.16)
            s_lo, s_hi = ink_x(sd)
            sx = (mx + m_hi + nx + n_hi) / 2 - (s_lo + s_hi) / 2
            body += "".join(
                f'<path transform="translate({sx:.2f} {top + cap + 10:.2f})" '
                f'fill="{strap_fill}" d="{q}"/>' for q in sd)
        return svg(w, h, body, title, desc, bg)

    write("lockup-primary-dark.svg", lockup(
        420, 120, [GOLD, ORANGE], CREAM,
        title="SoftFire — primary lockup, horizontal, on charcoal",
        desc="The locked mark in Tier B colour, beside the wordmark. The primary form.",
        bg=CHARCOAL))
    write("lockup-primary-light.svg", lockup(
        420, 120, CHARCOAL, CHARCOAL,
        title="SoftFire — primary lockup, horizontal, on cream",
        desc="The same lockup on the cream field. One colour: charcoal.",
        bg=CREAM))
    write("lockup-primary-strap.svg", lockup(
        420, 132, [GOLD, ORANGE], CREAM, strap="the plan before the pixels",
        title="SoftFire — primary lockup with the strap line",
        desc="Used where the tagline has to travel with the name: paperwork headers, print, the end of a video.",
        bg=CHARCOAL))
    # STACKED -- mark above, wordmark below, centred.
    def stacked(w, h, mark_fill, name_fill, bg=None, title="", desc=""):
        paths, mw, cap = outlines("SF", 52)
        n_paths, nw, ncap = outlines("SoftFire", 26)
        gap = 22
        block = cap + gap + ncap
        top = (h - block) / 2
        m_lo, m_hi = ink_x(paths)
        n_lo, n_hi = ink_x(n_paths)
        body = ""
        for i, p in enumerate(paths):
            col = mark_fill if isinstance(mark_fill, str) else mark_fill[i]
            body += (f'<path transform="translate({(w - (m_hi - m_lo)) / 2 - m_lo:.2f} '
                     f'{top + cap:.2f})" fill="{col}" d="{p}"/>')
        for p in n_paths:
            body += (f'<path transform="translate({(w - (n_hi - n_lo)) / 2 - n_lo:.2f} '
                     f'{top + cap + gap + ncap:.2f})" fill="{name_fill}" d="{p}"/>')
        return svg(w, h, body, title, desc, bg)

    write("lockup-stacked-dark.svg", stacked(
        260, 176, [GOLD, ORANGE], CREAM, CHARCOAL,
        "SoftFire — stacked lockup, on charcoal",
        "The vertical social avatar and the square merchandise placement."))
    write("lockup-stacked-light.svg", stacked(
        260, 176, CHARCOAL, CHARCOAL, CREAM,
        "SoftFire — stacked lockup, on cream",
        "The vertical lockup for light surfaces: paper, invoice, the print sheet."))

    # ------------------------------------------------------------- safe zone
    # 0.5x cap clear on every side. Drawn, because a rule you can see is a
    # rule a printer can follow.
    def safe_zone(mark_fill, field, guide, text, bg, title, desc):
        box = 320
        paths, mw, cap = outlines("SF", 74)
        clear = cap * 0.5
        m_lo, m_hi = ink_x(paths)
        ink_w = m_hi - m_lo
        # the dashed box is the clear-space boundary, centred on the canvas and
        # sized to the INK plus 0.5x cap, so the four margins are equal
        total_w = ink_w + clear * 2
        total_h = cap + clear * 2
        x = (box - total_w) / 2
        y = (box - total_h) / 2
        body = ""
        body += (f'<rect x="{x:.2f}" y="{y:.2f}" width="{total_w:.2f}" '
                 f'height="{total_h:.2f}" fill="none" stroke="{guide}" '
                 f'stroke-width="1" stroke-dasharray="4 4"/>')
        # guide-only corner ticks, so the measured 0.5x gap is visible
        for px, py in ((x, y), (x + total_w, y), (x, y + total_h),
                       (x + total_w, y + total_h)):
            body += (f'<circle cx="{px:.2f}" cy="{py:.2f}" r="2" fill="{guide}"/>')
        for i, p in enumerate(paths):
            col = mark_fill if isinstance(mark_fill, str) else mark_fill[i]
            body += (f'<path transform="translate({x + clear - m_lo:.2f} '
                     f'{y + clear + cap:.2f})" fill="{col}" d="{p}"/>')
        # label sits on the cap line, right aligned inside the canvas
        d, _, _ = mono("0.5x CAP", 9, 0.14)
        d_lo, d_hi = ink_x(d)
        body += "".join(
            f'<path transform="translate({box - 24 - (d_hi - d_lo) - d_lo:.2f} '
            f'{y + cap / 2:.2f})" fill="{text}" d="{q}"/>' for q in d)
        d2, _, _ = mono("MIN CAP 24 PX", 9, 0.14)
        d2_lo, d2_hi = ink_x(d2)
        body += "".join(
            f'<path transform="translate({(box - (d2_hi - d2_lo)) / 2 - d2_lo:.2f} '
            f'{y + total_h + 26:.2f})" fill="{text}" d="{q}"/>' for q in d2)
        return svg(box, box, body, title, desc, bg)

    write("safe-zone.svg", safe_zone(
        [GOLD, ORANGE], CHARCOAL, MUTED_DEEP, MUTED, CHARCOAL,
        "SoftFire — clear space: 0.5x cap height on every side",
        "The dashed box is the smallest area allowed around the mark. Nothing enters it."))
    write("safe-zone-light.svg", safe_zone(
        CHARCOAL, CREAM, MUTED_DEEP, MUTED_DEEP, CREAM,
        "SoftFire — clear space on the cream field",
        "Identical geometry. Only the field changes."))

    # ------------------------------------------------------- logo misuse
    # Three named errors, each drawn once so the rule is not an opinion.
    bw, bh = 190, 150
    def wrong_panel(x, y, kind):
        if kind == "stretch":
            paths, mw, cap = outlines("SF", 40)
            inner = (f'<g transform="translate({x + 12} {y + 34}) scale(1.55 1)">'
                     + "".join(f'<path fill="{GOLD}" d="{p}"/>' for p in paths)
                     + "</g>")
            cap_text = "STRETCHED"
        elif kind == "outline":
            paths, mw, cap = outlines("SF", 40)
            inner = "".join(
                f'<path transform="translate({x + 44} {y + 92})" fill="none" '
                f'stroke="{GOLD}" stroke-width="1.6" d="{p}"/>' for p in paths)
            cap_text = "OUTLINED"
        else:  # recoloured -- a sixth colour
            paths, mw, cap = outlines("SF", 40)
            inner = "".join(
                f'<path transform="translate({x + 44} {y + 92})" fill="#3FA9F5" d="{p}"/>'
                for p in paths)
            cap_text = "RECOLOURED"
        cross = (f'<path d="M{x + bw - 34} {y + 16} l14 14 M{x + bw - 20} {y + 16} '
                 f'l-14 14" stroke="{CHERRY}" stroke-width="2"/>')
        d, w, _ = mono(cap_text, 8, 0.14)
        t = "".join(
            f'<path transform="translate({x + 12:.2f} {y + bh - 16:.2f})" '
            f'fill="{MUTED_DEEP}" d="{q}"/>' for q in d)
        return (f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" fill="{CHARCOAL2}"/>'
                f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" fill="none" '
                f'stroke="{CHARCOAL2}" stroke-width="1"/>' + inner + cross + t)

    body = ""
    for i, kind in enumerate(["stretch", "outline", "recolour"]):
        body += wrong_panel(24 + i * (bw + 16), 24, kind)
    write("misuse.svg", svg(
        24 * 2 + bw * 3 + 16 * 2, 24 * 2 + bh, body,
        "SoftFire — three ways to break the mark",
        "Stretched, outlined, or recoloured into a colour that is not in the palette. Each is wrong for the same reason: the mark is ordinary letters, and only the fill is extraordinary."))

    # ------------------------------------------------------------ colour
    # The strip: six swatches, measured values printed on the light field
    # because the swatch colours themselves are not readable as small text.
    def swatch_strip(bg, text, sub, title, desc):
        sw = [("CHARCOAL", CHARCOAL, "surface"), ("CHERRY", CHERRY, "fill"),
              ("EMBER", EMBER, "gradient stop"), ("ORANGE", ORANGE, "link"),
              ("GOLD", GOLD, "accent"), ("CREAM", CREAM, "body")]
        cw, ch = 150, 190
        body = ""
        for i, (nm, col, role) in enumerate(sw):
            x = 30 + i * (cw + 10)
            body += f'<rect x="{x}" y="64" width="{cw}" height="96" fill="{col}"/>'
            d, w, _ = mono(nm, 9, 0.14)
            body += "".join(
                f'<path transform="translate({x} {190})" fill="{text}" d="{q}"/>'
                for q in d)
            d2, _, _ = mono(col, 9, 0.06)
            body += "".join(
                f'<path transform="translate({x} {208})" fill="{sub}" d="{q}"/>'
                for q in d2)
            d3, _, _ = mono(role, 8, 0.12)
            body += "".join(
                f'<path transform="translate({x} {226})" fill="{sub}" d="{q}"/>'
                for q in d3)
        d, _, _ = mono("THE FLAME — FIVE COLOURS, NO SIXTH", 10, 0.16)
        body += "".join(
            f'<path transform="translate(30 34)" fill="{text}" d="{q}"/>' for q in d)
        return svg(30 * 2 + cw * 6 + 10 * 5, 254, body, title, desc, bg)

    write("colour-strip.svg", swatch_strip(
        CHARCOAL, CREAM, MUTED_DEEP,
        "SoftFire — the palette, in the order of a flame",
        "Ember at the base, gold at the tip: things brighten as they approach the ask."))
    write("colour-strip-light.svg", swatch_strip(
        CREAM, CHARCOAL, MUTED_DEEP,
        "SoftFire — the palette on the cream field",
        "The same six values. Cherry is a fill here too, never type."))

    # ------------------------------------------------------------- pattern
    # The crawler field: 8 columns of bottle-cap tiles, adjacent columns moving
    # in opposite directions. Static in one frame; the site animates it.
    def crawlers(cols, rows, tile_px, bg, fill, title, desc):
        gap = tile_px * 0.5
        w = cols * (tile_px + gap) + gap
        h = rows * (tile_px + gap) + gap
        body = ""
        for c in range(cols):
            for r in range(rows):
                x = gap + c * (tile_px + gap)
                y = gap + r * (tile_px + gap)
                if (c + r) % 7 == 3:
                    continue          # a gap, so the field is not a grid
                paths, mw, cap = outlines("SF", tile_px * 0.42)
                left = x + (tile_px - mw) / 2
                base = y + tile_px / 2 + cap / 2
                body += "".join(
                    f'<path transform="translate({left:.2f} {base:.2f})" '
                    f'fill="{fill}" d="{p}"/>' for p in paths)
        return svg(w, h, body, title, desc, bg)

    write("field-crawlers.svg", crawlers(
        8, 5, 44, CHARCOAL, CREAM,
        "SoftFire — the crawler field",
        "The mark at bottle-cap size, eight columns, adjacent columns moving in opposite directions. The only recurring graphic in the system."))

    # --------------------------------------------------------- social
    # Avatars are square and are shown round by every platform, so the mark
    # sits inside the circle's safe square: 80% of the width.
    def avatar(name, bg, fill, title, desc):
        s = 400
        body = tile(s, 0, bg) if bg else ""
        m, _, _ = sf(232, fill, s / 2, s / 2)
        body += m
        return svg(s, s, body, title, desc)

    write("avatar-dark.svg", avatar(
        "avatar-dark.svg", CHARCOAL, [GOLD, ORANGE],
        "SoftFire — social avatar, dark",
        "400x400. The mark at 58% of the width, inside the circle every platform crops to."))
    write("avatar-light.svg", avatar(
        "avatar-light.svg", CREAM, CHARCOAL,
        "SoftFire — social avatar, light",
        "The same geometry on cream, for a profile that sits on a light page."))

    # Profile banner -- 1500x500 is the LinkedIn/Facebook cover ratio; the
    # 3:1 field also crops safely to Twitter's 3:1.
    def banner(w, h, bg, mark_fill, name_fill, strap_fill, title, desc):
        paths, mw, cap = outlines("SF", 96)
        n_paths, nw, ncap = outlines("SoftFire", 64)
        gap = 34
        total = mw + gap + nw
        x0 = (w - total) / 2
        base = h / 2 + cap / 2
        body = ""
        for i, p in enumerate(paths):
            col = mark_fill if isinstance(mark_fill, str) else mark_fill[i]
            body += (f'<path transform="translate({x0:.2f} {base:.2f})" '
                     f'fill="{col}" d="{p}"/>')
        for p in n_paths:
            body += (f'<path transform="translate({x0 + mw + gap:.2f} '
                     f'{h / 2 + ncap / 2:.2f})" fill="{name_fill}" d="{p}"/>')
        d, _, _ = mono("THE PLAN BEFORE THE PIXELS", 11, 0.2)
        s_lo, s_hi = ink_x(d)
        body += "".join(
            f'<path transform="translate({(w - (s_hi - s_lo)) / 2 - s_lo:.2f} '
            f'{h / 2 + cap / 2 + 26:.2f})" fill="{strap_fill}" d="{q}"/>' for q in d)
        # the hairline that matches the site's rule
        body += (f'<rect x="0" y="{h - 4}" width="{w}" height="4" fill="{GOLD}"/>')
        return svg(w, h, body, title, desc, bg)

    write("banner-dark.svg", banner(
        1500, 500, CHARCOAL, [GOLD, ORANGE], CREAM, MUTED,
        "SoftFire — profile banner, 1500x500",
        "The cover ratio every platform crops from. The gold hairline is the site's rule."))
    write("banner-light.svg", banner(
        1500, 500, CREAM, CHARCOAL, CHARCOAL, MUTED_DEEP,
        "SoftFire — profile banner, light",
        "The cream field. Charcoal type, gold hairline."))

    # ------------------------------------------------------ stationery
    # A4 at 96dpi is 794x1123. One card, front and back, in real proportions.
    A4W, A4H = 794, 1123
    def letterhead(bg, text, sub, mark_fill, title, desc):
        body = tile(A4W, A4H, bg)
        paths, mw, cap = outlines("SF", 40)
        for i, p in enumerate(paths):
            col = mark_fill if isinstance(mark_fill, str) else mark_fill[i]
            body += (f'<path transform="translate(64 {88 + cap:.2f})" '
                     f'fill="{col}" d="{p}"/>')
        n_paths, nw, ncap = outlines("SoftFire", 26)
        for p in n_paths:
            body += (f'<path transform="translate({64 + mw + 14:.2f} {88 + cap:.2f})" '
                     f'fill="{text}" d="{p}"/>')
        body += f'<rect x="64" y="128" width="{A4W - 128}" height="1" fill="{sub}" opacity=".45"/>'
        # placeholder rule lines -- a letterhead, not a letter
        y = 240
        while y < A4H - 220:
            body += f'<rect x="64" y="{y}" width="{A4W - 128}" height="1" fill="{sub}" opacity=".16"/>'
            y += 34
        d, _, _ = mono("CALEB BENTUM  ·  SOFTFIRE", 9, 0.14)
        body += "".join(
            f'<path transform="translate(64 {A4H - 132})" fill="{text}" d="{q}"/>' for q in d)
        d2, _, _ = mono("0570 572 221  ·  KOJOCBENTUM@GMAIL.COM", 8, 0.12)
        body += "".join(
            f'<path transform="translate(64 {A4H - 112})" fill="{sub}" d="{q}"/>' for q in d2)
        d3, _, _ = mono("TRADING NAME · NOT A REGISTERED COMPANY", 8, 0.12)
        body += "".join(
            f'<path transform="translate(64 {A4H - 92})" fill="{sub}" d="{q}"/>' for q in d3)
        # the page-corner mark, tiny, bottom right
        pm, pw, pcap = outlines("SF", 14)
        for p in pm:
            body += (f'<path transform="translate({A4W - 64 - pw:.2f} '
                     f'{A4H - 96 + pcap:.2f})" fill="{mark_fill if isinstance(mark_fill, str) else mark_fill[0]}" d="{p}"/>')
        return svg(A4W, A4H, body, title, desc)

    write("stationery-letterhead.svg", letterhead(
        CHARCOAL, CREAM, MUTED_DEEP, [GOLD, ORANGE],
        "SoftFire — A4 letterhead, charcoal",
        "A4 at 96 dpi. The mark top left, the hairline, the footer with the trading-name statement the footer of the site already carries."))
    write("stationery-letterhead-light.svg", letterhead(
        CREAM, CHARCOAL, MUTED_DEEP, CHARCOAL,
        "SoftFire — A4 letterhead, cream",
        "The print version. Cream stock, charcoal ink, one colour."))

    # Business card: 85x55mm at 300dpi is 1004x650; shown at 600x388.
    CW, CH = 600, 388
    def card(bg, text, sub, mark_fill, title, desc):
        body = tile(CW, CH, bg)
        paths, mw, cap = outlines("SF", 46)
        for i, p in enumerate(paths):
            col = mark_fill if isinstance(mark_fill, str) else mark_fill[i]
            body += (f'<path transform="translate(44 {60 + cap:.2f})" '
                     f'fill="{col}" d="{p}"/>')
        n_paths, nw, ncap = outlines("SoftFire", 30)
        for p in n_paths:
            body += (f'<path transform="translate({44 + mw + 16:.2f} {60 + cap:.2f})" '
                     f'fill="{text}" d="{p}"/>')
        body += f'<rect x="44" y="104" width="76" height="2" fill="{GOLD}"/>'
        d, _, _ = mono("CALEB BENTUM", 11, 0.12)
        body += "".join(f'<path transform="translate(44 {CH - 118})" fill="{text}" d="{q}"/>' for q in d)
        d2, _, _ = mono("WEB · PORTAL · BRAND", 8, 0.16)
        body += "".join(f'<path transform="translate(44 {CH - 98})" fill="{sub}" d="{q}"/>' for q in d2)
        d3, _, _ = mono("0570 572 221", 10, 0.06)
        body += "".join(f'<path transform="translate(44 {CH - 62})" fill="{text}" d="{q}"/>' for q in d3)
        d4, _, _ = mono("KOJOCBENTUM@GMAIL.COM", 8, 0.06)
        body += "".join(f'<path transform="translate(44 {CH - 42})" fill="{sub}" d="{q}"/>' for q in d4)
        return svg(CW, CH, body, title, desc)

    write("stationery-card-front.svg", card(
        CHARCOAL, CREAM, MUTED, [GOLD, ORANGE],
        "SoftFire — business card, front",
        "85x55mm shown at 600x388. The lockup, a gold rule, the name, the number."))
    write("stationery-card-back.svg", card(
        CHARCOAL, CREAM, MUTED_DEEP, [GOLD, ORANGE],
        "SoftFire — business card, back",
        "The back carries the same information as the front, set larger. Blank paper is also acceptable and cheaper."))

    # ------------------------------------------------------- merchandise
    # Mock-ups are flat front elevations -- a garment shape, the real mark, the
    # real colours. No photographs, consistent with the imagery position.
    def tee(bg, garment, ink, strap, title, desc):
        w, h = 500, 560
        body = tile(w, h, bg)
        # a plain front elevation: shoulders, sleeves, body, neckline
        body += (
            f'<path d="M150 96 L196 74 Q250 108 304 74 L350 96 L432 168 L392 224 '
            f'L360 200 L360 496 Q250 514 140 496 L140 200 L108 224 L68 168 Z" '
            f'fill="{garment}"/>'
        )
        # neckline shadow
        body += (f'<path d="M196 74 Q250 108 304 74 Q250 92 196 74 Z" '
                 f'fill="{bg}" opacity=".55"/>')
        paths, mw, cap = outlines("SF", 62)
        for i, p in enumerate(paths):
            col = ink if isinstance(ink, str) else ink[i]
            body += (f'<path transform="translate({250 - mw / 2:.2f} '
                     f'{250 + cap / 2:.2f})" fill="{col}" d="{p}"/>')
        d, _, _ = mono(strap.upper(), 9, 0.2)
        sw = 9 * 0.62 * len(strap)
        body += "".join(
            f'<path transform="translate({250 - sw / 2:.2f} 306)" fill="{MUTED if bg == CHARCOAL else MUTED_DEEP}" d="{q}"/>'
            for q in d)
        return svg(w, h, body, title, desc)

    write("merch-tee-dark.svg", tee(
        CREAM, CHARCOAL, [GOLD, ORANGE], "the plan before the pixels",
        "SoftFire — T-shirt, charcoal garment, Tier B mark",
        "Flat front elevation, not a photograph. Charcoal garment, the two-colour mark, the strap in the muted value."))
    write("merch-tee-light.svg", tee(
        CHARCOAL, CREAM, CHARCOAL, "the plan before the pixels",
        "SoftFire — T-shirt, cream garment, one-colour mark",
        "Cream garment, charcoal mark. This is the print-safe version and the cheaper one."))

    # --------------------------------------------------------- type specimen
    # The scale, drawn at its real sizes, with the measured values beside it.
    def specimen(bg, text, sub, title, desc):
        w, h = 760, 620
        rows = [("DISPLAY", 67, -0.03, 1.00), ("H1", 50, -0.02, 1.05),
                ("H2", 38, -0.015, 1.12), ("H3", 28, -0.01, 1.20),
                ("H4", 18, 0, 1.35), ("BODY", 16, 0, 1.60),
                ("SMALL", 14, 0, 1.50), ("LABEL", 12, 0.08, 1.40)]
        body = tile(w, h, bg)
        y = 74
        for name, size, tr, lh in rows:
            d, dw, dcap = outlines("SoftFire", size, tracking=tr)
            body += "".join(
                f'<path transform="translate(36 {y + dcap:.2f})" fill="{text}" d="{q}"/>'
                for q in d)
            lbl, _, _ = mono(f"{name}  {size}px  {tr:+.3f}em  lh {lh:.2f}", 8, 0.1)
            body += "".join(
                f'<path transform="translate(500 {y + 4:.2f})" fill="{sub}" d="{q}"/>'
                for q in lbl)
            y += size * lh + 24
            body += f'<rect x="36" y="{y - 12:.2f}" width="{w - 72}" height="1" fill="{sub}" opacity=".22"/>'
        d, _, _ = mono("INTER 700 FOR WORDS  ·  JETBRAINS MONO FOR NUMBERS AND LABELS", 9, 0.14)
        body += "".join(
            f'<path transform="translate(36 {h - 26})" fill="{sub}" d="{q}"/>' for q in d)
        return svg(w, h, body, title, desc)

    write("type-specimen.svg", specimen(
        CHARCOAL, CREAM, MUTED_DEEP,
        "SoftFire — the type scale, 1.333 on 16px",
        "Eight steps, four per screen. 500 does not exist in this system."))
    write("type-specimen-light.svg", specimen(
        CREAM, CHARCOAL, MUTED_DEEP,
        "SoftFire — the type scale on cream",
        "The same scale on the print field."))

    # -------------------------------------------------------------- grid
    # The REAL system, not a prettier 12-column one: a 1160px container, equal
    # columns of 1 / 2 / 3 / 4 at 640 and 1024, a 24px gutter, 16px page
    # padding (32 from 768), and a 112px left rail from 1024. Drawn sideways
    # too, because the rail is the part a designer would otherwise miss.
    def grid(pad, bg, col, guidel, label_fill, title, desc, rail=False):
        w, h = 1560, 620
        body = tile(w, h, bg)
        cw = 1160
        x0 = 60
        if rail:
            x0 += 112
            cw -= 112
            body += (f'<rect x="{x0 - 112}" y="40" width="112" height="{h - 80}" '
                     f'fill="{col}" opacity=".10"/>')
            d0, _, _ = mono("112 RAIL", 8, 0.1)
            body += "".join(
                f'<path transform="translate({x0 - 104} 60)" fill="{label_fill}" d="{q}"/>' for q in d0)
        body += (f'<rect x="{x0}" y="40" width="{cw}" height="{h - 80}" fill="none" '
                 f'stroke="{guidel}" stroke-width="1"/>')
        gutter = 24
        sets = [(4, 60, "4 COLUMNS AT 1024+"), (3, 250, "3 COLUMNS AT 1024+"),
                (2, 400, "2 COLUMNS AT 640+"), (1, 520, "1 COLUMN BELOW 640")]
        for n, top, name in sets:
            colw = (cw - gutter * (n - 1)) / n
            for i in range(n):
                body += (f'<rect x="{x0 + i * (colw + gutter):.2f}" y="{top}" '
                         f'width="{colw:.2f}" height="72" fill="{col}" opacity=".35"/>')
            d, _, _ = mono(name, 8, 0.12)
            body += "".join(
                f'<path transform="translate({x0 + cw + 12:.2f} {top + 40})" fill="{label_fill}" d="{q}"/>' for q in d)
        d, _, _ = mono(f"CONTAINER 1160  ·  GUTTER {gutter}  ·  PAGE PAD {pad}", 9, 0.12)
        body += "".join(
            f'<path transform="translate({x0} {h - 26})" fill="{label_fill}" d="{q}"/>' for q in d)
        return svg(w, h, body, title, desc)

    write("grid.svg", grid(16, CHARCOAL, GOLD, MUTED_DEEP, MUTED,
        "SoftFire — the grid the site actually uses",
        "A 1160px container. One, two, three or four equal columns, taken at 640px and 1024px. A 24px gutter, 16px page padding, and a 112px rail from 1024px."))
    write("grid-light.svg", grid(32, CREAM, CHARCOAL, MUTED_DEEP, MUTED_DEEP,
        "SoftFire — the grid on cream, with the rail",
        "The same columns with the 112px navigation rail the site shows from 1024px up. This is the layout as built, not an idealised one."))

    # -------------------------------------------------------- social post
    # 1080x1080. Six of these make a feed that reads as one thing.
    def post(kind, bg, text, sub, mark_fill, title, desc):
        s = 1080
        body = tile(s, 0, bg)
        body += f'<rect x="72" y="72" width="{s - 144}" height="3" fill="{GOLD}"/>'
        if kind == "price":
            # Stack on measured ink: the number, then its scope, then the
            # inclusions, each starting below the previous one's baseline.
            x = 72
            d, dw, dcap = outlines("1,500", 230, tracking=-0.03)
            base = 300 + dcap
            body += "".join(
                f'<path transform="translate({x} {base:.2f})" fill="{GOLD}" d="{q}"/>'
                for q in d)
            # The cedi sign is NOT in either shipped font (measured: U+20B5 is
            # absent from both latin subsets), so it is never set as type here.
            # The currency is written "GH" + the number, which needs no glyph
            # the fonts do not have. See brand/BRAND.md, known defects.
            gd, _, _ = mono("GH", 34, 0.06)
            body += "".join(
                f'<path transform="translate({x + 4} {base - dcap + 34:.2f})" fill="{sub}" d="{q}"/>' for q in gd)
            l1, _, _ = mono("THE WHOLE WEBSITE", 30, 0.16)
            body += "".join(f'<path transform="translate({x + 4} {base + 62:.2f})" fill="{text}" d="{q}"/>' for q in l1)
            l2, _, _ = mono("FIVE SECTIONS · HOSTING INCLUDED", 22, 0.12)
            body += "".join(f'<path transform="translate({x + 4} {base + 112:.2f})" fill="{sub}" d="{q}"/>' for q in l2)
        elif kind == "rule":
            l1, _, _ = mono("NO DISCOUNT", 96, 0.04)
            body += "".join(f'<path transform="translate(72 {s / 2 - 40})" fill="{GOLD}" d="{q}"/>' for q in l1)
            l2, _, _ = mono("THE PRICE IS THE PRICE", 30, 0.16)
            body += "".join(f'<path transform="translate(76 {s / 2 + 40})" fill="{text}" d="{q}"/>' for q in l2)
            l3, _, _ = mono("SAID ONCE, IN WRITING, WITH THE DATE", 22, 0.12)
            body += "".join(f'<path transform="translate(76 {s / 2 + 84})" fill="{sub}" d="{q}"/>' for q in l3)
        else:  # quiet -- the mark, alone, huge
            m, mw, mcap = outlines("SF", 420)
            m_lo, m_hi = ink_x(m)
            body += "".join(
                f'<path transform="translate({(s - (m_hi - m_lo)) / 2 - m_lo:.2f} '
                f'{s / 2 + mcap / 2:.2f})" fill="{mark_fill if isinstance(mark_fill, str) else mark_fill[0]}" d="{q}"/>'
                for q in m)
        d, _, _ = mono("SOFTFIRE  ·  THE PLAN BEFORE THE PIXELS", 22, 0.18)
        d_lo, d_hi = ink_x(d)
        body += "".join(
            f'<path transform="translate({(s - (d_hi - d_lo)) / 2 - d_lo:.2f} {s - 92})" fill="{sub}" d="{q}"/>' for q in d)
        body += f'<rect x="72" y="{s - 132}" width="{s - 144}" height="3" fill="{GOLD}"/>'
        return svg(s, s, body, title, desc)

    write("social-post-price.svg", post(
        "price", CHARCOAL, CREAM, MUTED, GOLD,
        "SoftFire — Instagram post: the price",
        "1080x1080. The number set in gold at display size, the scope under it, the mark's rule top and bottom."))
    write("social-post-rule.svg", post(
        "rule", CHARCOAL, CREAM, MUTED, GOLD,
        "SoftFire — Instagram post: the no-discount rule",
        "1080x1080. A rule as a post. This is the only kind of 'values' content the brand permits, because it is a fact about how it behaves."))
    write("social-post-mark.svg", post(
        "quiet", CHARCOAL, CREAM, MUTED, [GOLD, ORANGE],
        "SoftFire — Instagram post: the quiet one",
        "1080x1080. The mark alone at 420px. Used when there is nothing factual to say -- which is most days."))

    # ------------------------------------------------- packaging / merch 2
    # A bottle cap, because the crawler field's whole justification is that the
    # mark has to survive at the size a cap prints at.
    def cap(bg, metal, ink, title, desc):
        s = 420
        body = tile(s, 0, bg)
        body += f'<circle cx="{s / 2}" cy="{s / 2}" r="150" fill="{metal}"/>'
        body += f'<circle cx="{s / 2}" cy="{s / 2}" r="150" fill="none" stroke="{CHARCOAL}" stroke-opacity=".25" stroke-width="2"/>'
        # crimp ticks -- 48 around, as a real crown cap has
        import math
        for i in range(48):
            a = i * math.pi / 24
            x1 = s / 2 + math.cos(a) * 150
            y1 = s / 2 + math.sin(a) * 150
            x2 = s / 2 + math.cos(a) * 158
            y2 = s / 2 + math.sin(a) * 158
            body += (f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" '
                     f'stroke="{metal}" stroke-width="4"/>')
        body += f'<circle cx="{s / 2}" cy="{s / 2}" r="112" fill="none" stroke="{ink}" stroke-opacity=".3" stroke-width="1"/>'
        m, mw, mcap = outlines("SF", 104)
        body += "".join(
            f'<path transform="translate({s / 2 - mw / 2 + 1:.2f} {s / 2 + mcap / 2:.2f})" fill="{ink}" d="{q}"/>'
            for q in m)
        return svg(s, s, body, title, desc)

    # No metal grey. A sixth colour is a bug even when the object is steel, so
    # the cap is gold foil or cream stock -- both real, both already in the
    # palette, and both readable with charcoal ink.
    write("merch-bottlecap.svg", cap(
        CHARCOAL, GOLD, CHARCOAL,
        "SoftFire — bottle cap, gold foil, the smallest test",
        "The mark at the size a crown cap prints at. If it is illegible here it is illegible on a shelf, which is the test the crawler field exists to pass."))
    write("merch-bottlecap-cream.svg", cap(
        CHARCOAL, CREAM, CHARCOAL,
        "SoftFire — bottle cap, cream stock",
        "The untreated version: cream cap, charcoal ink. Cheaper to print than foil and equally legible."))

    # ------------------------------------------------------ document cover
    def cover(bg, text, sub, mark_fill, title, desc):
        w, h = 794, 1123
        body = tile(w, h, bg)
        paths, mw, cap = outlines("SF", 96)
        for i, p in enumerate(paths):
            col = mark_fill if isinstance(mark_fill, str) else mark_fill[i]
            body += (f'<path transform="translate(72 {240 + cap:.2f})" fill="{col}" d="{p}"/>')
        d, _, _ = mono("SOFTFIRE", 13, 0.3)
        body += "".join(f'<path transform="translate(72 290)" fill="{text}" d="{q}"/>' for q in d)
        body += f'<rect x="72" y="320" width="{w - 144}" height="2" fill="{GOLD}"/>'
        t, tw, tcap = outlines("The plan", 54, tracking=-0.02)
        body += "".join(f'<path transform="translate(72 {430 + tcap:.2f})" fill="{text}" d="{q}"/>' for q in t)
        t2, _, t2cap = outlines("before", 54, tracking=-0.02)
        body += "".join(f'<path transform="translate(72 {500 + t2cap:.2f})" fill="{text}" d="{q}"/>' for q in t2)
        t3, _, t3cap = outlines("the pixels.", 54, tracking=-0.02)
        body += "".join(f'<path transform="translate(72 {570 + t3cap:.2f})" fill="{GOLD}" d="{q}"/>' for q in t3)
        d2, _, _ = mono("BITEKASA  ·  A REAL PROJECT  ·  2026", 11, 0.16)
        body += "".join(f'<path transform="translate(72 {h - 120})" fill="{sub}" d="{q}"/>' for q in d2)
        d3, _, _ = mono("TRADING NAME · NOT A REGISTERED COMPANY", 9, 0.14)
        body += "".join(f'<path transform="translate(72 {h - 96})" fill="{sub}" d="{q}"/>' for q in d3)
        return svg(w, h, body, title, desc)

    write("document-cover.svg", cover(
        CHARCOAL, CREAM, MUTED_DEEP, [GOLD, ORANGE],
        "SoftFire — document pack cover",
        "A4. The cover the six-plus documents share, so the pack reads as one object rather than eleven files."))

    # ------------------------------------------------------------ submarks
    # The mark alone at every size the system permits, with the rule printed.
    def submarks():
        w, h = 900, 300
        body = tile(w, h, CHARCOAL)
        sizes = [(96, "96 — Tier A territory"), (64, "64 — the A floor"),
                 (32, "32 — B floor is 24"), (16, "16 — C only")]
        x = 48
        for size, note in sizes:
            m, mw, mcap = outlines("SF", size)
            body += "".join(
                f'<path transform="translate({x:.2f} {120 + mcap / 2:.2f})" fill="{CREAM}" d="{q}"/>'
                for q in m)
            d, _, _ = mono(note.upper(), 7, 0.1)
            body += "".join(f'<path transform="translate({x} 190)" fill="{MUTED_DEEP}" d="{q}"/>' for q in d)
            x += 210
        d, _, _ = mono("THE SAME TWO LETTERS AT EVERY SIZE — NO ALTERNATIVE SUBMARK EXISTS", 9, 0.14)
        body += "".join(f'<path transform="translate(48 250)" fill="{MUTED}" d="{q}"/>' for q in d)
        return svg(w, h, body,
                   "SoftFire — the mark at every permitted size",
                   "There is no separate monogram, no initial, no icon. The mark is the letters, and it is the only submark.")

    write("submarks.svg", submarks())

    # --------------------------------------------------------- favicon raster
    # 16 and 32 px PNG from the same geometry as favicon.svg.
    # favicon-32.png is deliberately NOT built here. Rendering an SVG needs
    # cairo, rsvg or a browser, and this sandbox has none -- see the note at the
    # top of audit-brand-kit.py. favicon.svg is the vector master and every
    # browser accepts it; the PNG is only needed by older iOS home screens, and
    # it is generated from that same master by whoever runs this on a machine
    # with a renderer rather than faked with a second, hand-drawn geometry.


if __name__ == "__main__":
    print("Building brand assets from Inter 700 outlines and the measured palette")
    build_svg()
    print("Done.")
