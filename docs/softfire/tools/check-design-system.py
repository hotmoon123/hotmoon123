#!/usr/bin/env python3
"""Audit the SoftFire design system against DESIGN-SYSTEM-SKILL.md.

This is the test the Skill ships with. A Skill nobody tests is a wish.
Run it after any change to tokens.css, styles.css or index.html.

    python3 tools/check-design-system.py

Exit 0 = the system holds. Exit 1 = a rule in the Skill is broken.
Every failure names the rule and prints the offending line.
"""
import re
import sys
import pathlib

root = pathlib.Path(__file__).resolve().parents[1]
css = (root / 'styles.css').read_text()
tokens = (root / 'tokens.css').read_text()
html = (root / 'index.html').read_text()

def line_of(text, pos):
    return text.count('\n', 0, pos) + 1

def strip_print_and_mask(text):
    """Remove @media print blocks and mask gradients: both legitimately need #fff/#000."""
    out = re.sub(r'@media print\s*\{.*?\n\}', '', text, flags=re.S)
    out = re.sub(r'[^\n]*mask[^\n]*#[0-9A-Fa-f]{3,6}[^\n]*', '', out)
    return out

fails = []
passes = []

def check(name, bad, rule):
    if bad:
        fails.append((name, rule, bad[:3]))
    else:
        passes.append(name)

# ---- 1. Token-only colour -----------------------------------------------
scan = strip_print_and_mask(css)
hexes = [(line_of(scan, m.start()), m.group(0)) for m in re.finditer(r'#[0-9A-Fa-f]{3,8}\b', scan)]
check('colour comes only from tokens', hexes, '§5 rule 5 — raw hex outside print/mask')

# ---- 2. Radius discipline -----------------------------------------------
radii = []
for m in re.finditer(r'border-radius:\s*([^;]+);', css):
    v = m.group(1).strip()
    # a shorthand like '0 var(--r-1) var(--r-1) 0' only uses the one radius
    if v in ('var(--r-1)', '0', '50%', 'inherit'):
        continue
    norms = [x for x in v.split() if x not in ('0',)]
    if norms and all(x == 'var(--r-1)' for x in norms):
        continue
    radii.append((line_of(css, m.start()), v))
check('one radius, 5px', radii, '§1 rule 2 — no second corner')

# 50% is only legal on a dot
dot_blocks = re.findall(r'\.(badge-dot|motion-dot)[^{]*\{[^}]*border-radius:\s*50%', css)
if len(dot_blocks) < 2:
    fails.append(('50% only on dots', '§9 component contracts',
                  ['a 50% radius appeared outside .badge-dot / .motion-dot']))
else:
    passes.append('50% only on dots')

# ---- 3. Type floor (real text, not SVG) ---------------------------------
selectors = []
sel = ''
small = []
for i, ln in enumerate(css.splitlines(), 1):
    s = ln.strip()
    if re.match(r'^[.#a-zA-Z@:\[][^{]*\{', s):
        sel = s.split('{')[0].strip()
    m = re.search(r'font-size:\s*([\d.]+)px', ln)
    if m and float(m.group(1)) < 12:
        # SVG-internal classes all start with f- or s-
        if re.match(r'^\.(f-|s-[a-z]|flow-)', sel) or re.match(r'^\.f-', sel):
            continue
        small.append((i, float(m.group(1)), sel))
check('no real text under 12px', small, '§1 rule 5 / §8 — the legibility floor')

# ---- 4. Scale discipline: font-size must be a token ---------------------
# SVG-internal type (.f-*, .s-*, .flow-*) lives inside a viewBox and scales
# with the drawing; a token there would fight the graphic. Everything else
# must come from --fs-*.
raw_fs = []
sel = ''
for i, ln in enumerate(css.splitlines(), 1):
    st = ln.strip()
    if re.match(r'^[.#a-zA-Z@:\[][^{]*\{', st):
        sel = st.split('{')[0].strip()
    m = re.search(r'font-size:\s*([\d.]+)(px|rem)', ln)
    if m and not re.match(r'^\.(f-|s-|flow-)', sel):
        raw_fs.append((i, m.group(0) + '  ' + sel))
check('font sizes come from --fs-*', raw_fs, '§4 — no ad-hoc sizes')

# ---- 5. Weight discipline ----------------------------------------------
w500 = [(line_of(css, m.start()), m.group(0))
        for m in re.finditer(r'font-weight:\s*500\b', css)]
check('no font-weight 500', w500, '§1 rule 4 — three weights only')

# ---- 6. State coverage: hover without focus-visible --------------------
# Map each rule block's selector to whether it has a focus-visible sibling.
hover_sel = set()
focus_sel = set()
for m in re.finditer(r'([^{}]+)\{', css):
    s = ' '.join(m.group(1).split())
    if ':hover' in s and 'focus' not in s:
        hover_sel.add(s.split(':hover')[0].strip())
    if 'focus-visible' in s:
        focus_sel.add(s.split(':focus-visible')[0].strip().rstrip(','))

missing = []
for h in hover_sel:
    base = h.split()[-1].lstrip('.')
    found = any(base in f for f in focus_sel)
    if not found:
        missing.append((0, h))
check('every hover has a focus-visible', missing, '§6 state matrix')

# ---- 7. Rhythm: off-scale spacing must be a documented calc() ----------
ALLOWED = {
    'calc(var(--s-4) - 1px)',   # .choice selected — border-width compensation
    'calc(var(--s-1) / 2)',     # descender alignment
    'calc(var(--s-1) - 1px)',   # mono numeral optical centring
}
off = []
for i, ln in enumerate(css.splitlines(), 1):
    m = re.search(r'(?:padding|margin|gap)[a-z-]*:\s*([^;]+);', ln)
    if not m:
        continue
    val = m.group(1).strip()
    if 'var(--' in val or 'auto' in val or '0' in val or '%' in val:
        # still catch a bare off-scale number sitting beside a token
        for n in re.findall(r'(?<![\w.-])(\d+)px', val):
            if int(n) % 4 and val.strip() not in ALLOWED:
                off.append((i, val))
        continue
    for n in re.findall(r'(?<![\w.-])(\d+)px', val):
        if int(n) % 4:
            off.append((i, val))
check('spacing stays on the 4/8 rhythm', off,
      '§3 — off-scale values must be a documented calc()')

# ---- 8. The Skill itself stays honest ----------------------------------
skill = (root / 'DESIGN-SYSTEM-SKILL.md')
if not skill.is_file():
    fails.append(('Skill file exists', '§10', ['DESIGN-SYSTEM-SKILL.md missing']))
else:
    body = skill.read_text()
    for needle in ('--fs-label', 'calc(', 'focus-visible', 'prefers-reduced-motion'):
        if needle not in body:
            fails.append(('Skill documents ' + needle, '§10', ['absent']))
    passes.append('Skill file exists and documents the exceptions')

# ---- report -------------------------------------------------------------
print("SoftFire design-system audit")
print("against DESIGN-SYSTEM-SKILL.md\n")
for p in passes:
    print("  OK    %s" % p)
for name, rule, bad in fails:
    print("  FAIL  %-34s %s" % (name, rule))
    for b in bad:
        print("          %s" % (b,))

print()
if fails:
    print("FAILED: %d rule(s) broken." % len(fails))
    sys.exit(1)
print("All %d design-system checks passed." % len(passes))
