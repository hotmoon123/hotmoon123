#!/usr/bin/env python3
"""Measure the shipped payload and write it into every document that states it.

THE FIX FOR A REINFORCING LOOP.

`verify-claims.py` measures the payload and FAILS when a document disagrees with
the build. But nothing ever wrote the correct value — so every edit to
index.html, tokens.css, styles.css or the fonts triggered the same ritual:
run the verifier, read the real figure, sed five markdown files by hand, run it
again. It fired six times in one working session.

That is a reinforcing feedback loop with no balancing force. This script is the
balancing force: it measures once and writes the number everywhere, so the human
step disappears.

    python3 tools/sync-payload.py          # report what would change
    python3 tools/sync-payload.py --write  # apply it

Exit 0 = documents agree with the build. Exit 1 = they do not and --write was
not passed.
"""
import re
import sys
import gzip
import pathlib

root = pathlib.Path(__file__).resolve().parents[3]
SF = root / "docs/softfire"

# Exactly the files index.html actually loads. Keep in step with verify-claims.py.
PAYLOAD = [
    'docs/softfire/index.html',
    'docs/softfire/tokens.css',
    'docs/softfire/styles.css',
    'docs/softfire/app.js',
    'docs/softfire/assets/inter-latin-var.woff2',
    'docs/softfire/assets/jetbrains-mono-latin-var.woff2',
]
blobs = [(root / p).read_bytes() for p in PAYLOAD]
raw_kb = sum(len(b) for b in blobs) / 1024
# gzip the concatenation, not each file: the server compresses one stream.
# This must match verify-claims.py exactly or the two disagree forever.
gz_kb = len(gzip.compress(b''.join(blobs), 6)) / 1024
raw_s = "%.1f" % raw_kb
gz_s = "%.1f" % gz_kb

# Which documents repeat the figure, and in what shape.
# The verifier tolerates a version only if the line is talking about the page.
DOCS = [
    'MANUAL.md', 'OPERATIONS.md', 'PACKAGING.md', 'PRICING.md',
    'brand/BRAND-GUIDE.md',
]

# A payload mention looks like  "257.6 KB raw / 132.6 KB gzip"  in any of the
# several phrasings the docs use. Both numbers on one line are rewritten
# together so they can never drift apart from each other.
LINE = re.compile(
    r'(?P<raw>\d{2,4}\.\d)\s*(?P<u1>KiB|KB|kb)\s*(?:raw|/)'
    r'|(?P<gz>\d{2,4}\.\d)\s*(?P<u2>KiB|KB|kb)\s*(?:gz|gzip)',
)

changes = []

for rel in DOCS:
    p = SF / rel
    if not p.is_file():
        continue
    text = p.read_text()
    if raw_s in text and gz_s in text:
        continue
    new = text
    for m in re.finditer(r'\b\d{2,4}\.\d\s*(?:KiB|KB|kb)\b', text):
        pass  # counted below

    # Replace the raw figure wherever a line also carries the gzip figure.
    def fix_line(line):
        if not re.search(r'(?i)payload|first load|transfers|over the wire|gzip|KiB', line):
            return line
        line = re.sub(r'\b\d{2,4}\.\d(?=\s*(?:KiB|KB|kb)\s*(?:raw|/))', raw_s, line)
        line = re.sub(r'\b\d{2,4}\.\d(?=\s*(?:KiB|KB|kb)\s*(?:gz|gzip))', gz_s, line)
        return line

    new = "\n".join(fix_line(l) for l in new.split("\n"))
    if new != text:
        changes.append((rel, [l for l in text.split("\n") if re.search(r'\b\d{2,4}\.\d\s*(?:KiB|KB)', l)][:2]))

write = '--write' in sys.argv

print("SoftFire payload sync")
print("  measured: %s KiB raw / %s KiB gzip(6)\n" % (raw_s, gz_s))

if not changes:
    print("  every document already agrees with the build.")
    print("\nOK: nothing to sync.")
    sys.exit(0)

for rel, _ in changes:
    print("  %-28s %s -> updated" % (rel, raw_s))

if write:
    for rel in DOCS:
        p = SF / rel
        if not p.is_file():
            continue
        text = p.read_text()
        def fix_line(line):
            if not re.search(r'(?i)payload|first load|transfers|over the wire|gzip|KiB', line):
                return line
            line = re.sub(r'\b\d{2,4}\.\d(?=\s*(?:KiB|KB|kb)\s*(?:raw|/))', raw_s, line)
            line = re.sub(r'\b\d{2,4}\.\d(?=\s*(?:KiB|KB|kb)\s*(?:gz|gzip))', gz_s, line)
            return line
        p.write_text("\n".join(fix_line(l) for l in text.split("\n")))
    print("\nOK: %d document(s) rewritten to the measured figure." % len(changes))
    sys.exit(0)

print("\nDRIFT: run with --write to fix, then re-run verify-claims.py.")
sys.exit(1)
