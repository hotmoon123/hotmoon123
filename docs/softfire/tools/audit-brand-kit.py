#!/usr/bin/env python3
"""Audit every brand asset against the palette and the canvas.

This does NOT prove an asset looks right. Nothing in this sandbox can render an
SVG: cairo, rsvg, ImageMagick's SVG delegate and Chromium are all absent. What it
does prove is narrower and still worth having:

  1. every colour in the file is one of the six in tokens.css, plus the two
     neutral text values -- a sixth colour is a bug, and this fails the build;
  2. every path stays inside its own viewBox -- nothing runs off the canvas;
  3. every file declares a title, so a screen reader and a printer both get it.

Run: python3 docs/softfire/tools/audit-brand-kit.py
"""
import pathlib
import re
import sys
import xml.etree.ElementTree as ET

HERE = pathlib.Path(__file__).resolve().parent.parent
BRAND = HERE / "assets" / "brand"

PALETTE = {"#16100D", "#211812", "#F2E9E4", "#F4A300", "#E85D04",
           "#8C1C13", "#B33A16", "#A8968D", "#8F7F76", "none", "url"}
EXTRA_OK = {"#3FA9F5"}          # the deliberate wrong colour in misuse.svg

NUM = re.compile(r"-?\d+(?:\.\d+)?")


# Arguments per command, and which of them are coordinates. H and V take ONE
# number, so pairing numbers blindly drifts after the first H -- that is how the
# first version of this file reported 400 false failures inside a correct
# letterhead. The commands are absolute (fontTools emits uppercase only).
ARGC = {"M": 2, "L": 2, "T": 2, "Q": 4, "C": 6, "S": 4, "H": 1, "V": 1, "Z": 0}


def path_points(d):
    """Absolute (x, y) coordinates a path passes through.

    Handles H/V sizing, relative commands (the decorative cross in misuse.svg is
    the only place they appear) and Z. Curves contribute their control points,
    which is enough: a control point outside the canvas is a mistake too.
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
        rel = cmd.islower()
        up = cmd.upper()
        args = [float(v) for v in tokens[i:i + ARGC[up]]]
        i += ARGC[up]
        ox, oy = (x, y) if rel else (0.0, 0.0)
        pairs = [(args[k] + ox, args[k + 1] + oy) for k in range(0, len(args) - 1, 2)]
        if up in ("M", "L", "T"):
            x, y = pairs[0]
            if up == "M":
                start = (x, y)
                cmd = "l" if rel else "L"     # implicit lineto after a moveto
        elif up == "H":
            x = args[0] + (x if rel else 0.0)
            pairs = [(x, y)]
        elif up == "V":
            y = args[0] + (y if rel else 0.0)
            pairs = [(x, y)]
        elif up == "Q":
            pts.append(pairs[0])
            x, y = pairs[1]
        elif up == "C":
            pts += pairs[:2]
            x, y = pairs[2]
        elif up == "S":
            pts += pairs[:1]
            x, y = pairs[1]
        pts += pairs if up in ("M", "L", "T", "H", "V", "Q", "C", "S") else []
    return pts


def transform_of(tag):
    m = re.search(r'transform="translate\(([-\d.]+) ([-\d.]+)\)'
                  r'(?:\s*scale\(([-\d.]+) ([-\d.]+)\))?', tag)
    if not m:
        return (0.0, 0.0, 1.0, 1.0)
    tx, ty = float(m.group(1)), float(m.group(2))
    sx = float(m.group(3)) if m.group(3) else 1.0
    sy = float(m.group(4)) if m.group(4) else 1.0
    return (tx, ty, sx, sy)


def main():
    files = sorted(BRAND.glob("*.svg"))
    if not files:
        sys.exit("no assets found -- run build-brand-kit.py first")
    fails = []
    for f in files:
        s = f.read_text(encoding="utf-8")
        vb = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', s)
        if not vb:
            fails.append(f"{f.name}: no viewBox")
            continue
        W, H = float(vb.group(1)), float(vb.group(2))

        if "<title>" not in s:
            fails.append(f"{f.name}: no <title>")

        # 1. colours
        cols = set(c.upper() for c in re.findall(r'(?:fill|stroke|stop-color)="(#[0-9A-Fa-f]{6})"', s))
        bad = cols - {c.upper() for c in PALETTE}
        if bad and f.name != "misuse.svg":
            fails.append(f"{f.name}: colours outside the palette: {sorted(bad)}")
        if f.name == "misuse.svg" and bad - EXTRA_OK:
            fails.append(f"{f.name}: unexpected colour {sorted(bad - EXTRA_OK)}")

        # 2. containment -- walk the tree so an ancestor <g transform> counts
        root = ET.fromstring(s)
        ns = "{http://www.w3.org/2000/svg}"

        def walk(node, tx, ty, sx, sy, name):
            for child in node:
                tag = child.tag.replace(ns, "")
                cx, cy, csx, csy = tx, ty, sx, sy
                t = child.get("transform", "")
                m = re.search(r"translate\(([-\d.]+)[ ,]([-\d.]+)\)", t)
                if m:
                    cx += float(m.group(1)) * csx
                    cy += float(m.group(2)) * csy
                sc = re.search(r"scale\(([-\d.]+)(?:[ ,]([-\d.]+))?\)", t)
                if sc:
                    csx *= float(sc.group(1))
                    csy *= float(sc.group(2) or sc.group(1))
                d = child.get("d")
                if d:
                    for x, y in path_points(d):
                        px, py = x * csx + cx, y * csy + cy
                        if not (-1.5 <= px <= W + 1.5 and -1.5 <= py <= H + 1.5):
                            fails.append(
                                f"{f.name}: point ({px:.1f},{py:.1f}) outside {W}x{H}")
                            break
                walk(child, cx, cy, csx, csy, name)

        walk(root, 0.0, 0.0, 1.0, 1.0, f.name)

        print(f"  {f.name:<34} {W:>5.0f} x {H:<5.0f} {len(cols)} colours  ok")

    if fails:
        print(f"\n{len(fails)} FAILURES")
        for x in fails:
            print("  -", x)
        sys.exit(1)
    print(f"\n{len(files)} assets: palette clean, every path inside its canvas, every file titled.")


if __name__ == "__main__":
    main()
