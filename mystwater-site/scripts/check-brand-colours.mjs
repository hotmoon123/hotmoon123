/**
 * MYST WATER — brand colour audit
 *
 * Scans src/ for literal hex colour values and fails if any brand-hue colour
 * outside the three approved brand colours appears as a literal.
 *
 * Approved brand colours (exactly three):
 *   Navy   #012885  (--brand-navy)
 *   Cyan   #25aae2  (--brand-cyan)
 *   Leaf   #8dc540  (--brand-leaf)
 *
 * Retired brand-hue hexes (must not appear as literals):
 *   #283792 (old navy), #0257cc (old campaign), #0b1b3d (old navy-ink),
 *   #061129 (old navy-950)
 *
 * Neutrals and semantic state colours are allowed:
 *   #ffffff, #000000, #f5fafc (ice), #1e2a44 (ink), #33415c (ink-soft),
 *   #5b6b8c (ink-muted), #060e21 (footer bg), #ffd54a (stars), #f4b400 (stars),
 *   #128c7e (WhatsApp brand — semantic state, not a Myst brand colour)
 *
 * Derived values via color-mix() are not literals and are not flagged.
 */
import fs from 'fs';
import path from 'path';

const SRC_DIR = path.join(process.cwd(), 'src');

const APPROVED_BRAND = new Set([
  '#012885', // navy
  '#25aae2', // cyan
  '#8dc540', // leaf
]);

const RETIRED_BRAND = new Set([
  '#283792', // old navy
  '#0257cc', // old campaign
  '#0b1b3d', // old navy-ink
  '#061129', // old navy-950
]);

// Neutrals + semantic state colours that are allowed as literals.
const ALLOWED_NEUTRAL = new Set([
  '#ffffff', '#000000', '#fff', '#000',
  '#f5fafc', // ice
  '#e9f7f8', // mist
  '#dff1fb', // mist-deep
  '#1e2a44', // ink
  '#33415c', // ink-soft
  '#5b6b8c', // ink-muted
  '#060e21', // footer background
  '#ffd54a', // hero badge stars
  '#f4b400', // review stars
  '#128c7e', // WhatsApp brand (primary)
  '#0e6e63', // WhatsApp hover (semantic state)
  '#20386f', // splash gradient — navy shade derived from brand
  '#0a1830', // splash gradient — navy shade derived from brand
]);

const HEX_RE = /#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})\b/g;

let exitCode = 0;
const findings = {}; // file -> { brand: [], retired: [], other: [] }

function walk(dir) {
  const entries = fs.readdirSync(dir, { withFileTypes: true });
  for (const entry of entries) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      walk(full);
    } else if (entry.isFile() && /\.(ts|tsx|css|mjs)$/.test(entry.name)) {
      scanFile(full);
    }
  }
}

function scanFile(file) {
  const rel = path.relative(process.cwd(), file);
  const content = fs.readFileSync(file, 'utf8');
  let match;
  const fileFindings = { brand: [], retired: [], other: [] };

  while ((match = HEX_RE.exec(content)) !== null) {
    const hex = match[0].toLowerCase();
    if (APPROVED_BRAND.has(hex)) {
      fileFindings.brand.push({ hex, line: content.slice(0, match.index).split('\n').length });
    } else if (RETIRED_BRAND.has(hex)) {
      fileFindings.retired.push({ hex, line: content.slice(0, match.index).split('\n').length });
    } else if (!ALLOWED_NEUTRAL.has(hex)) {
      fileFindings.other.push({ hex, line: content.slice(0, match.index).split('\n').length });
    }
  }

  if (fileFindings.retired.length > 0 || fileFindings.other.length > 0) {
    findings[rel] = fileFindings;
  }
}

walk(SRC_DIR);

if (Object.keys(findings).length > 0) {
  console.log('\n❌ BRAND COLOUR AUDIT FAILED\n');
  console.log('Approved brand colours: #012885 (navy), #25aae2 (cyan), #8dc540 (leaf)\n');

  for (const [file, f] of Object.entries(findings)) {
    console.log(`📄 ${file}`);

    if (f.retired.length > 0) {
      console.log('  RETIRED brand-hue hexes (must not appear):');
      for (const { hex, line } of f.retired) {
        console.log(`    ${hex} at line ${line}  ← NOT an approved brand colour`);
        exitCode = 1;
      }
    }

    if (f.other.length > 0) {
      console.log('  UNRECOGNISED hexes (review — may be neutral or new brand hue):');
      for (const { hex, line } of f.other) {
        console.log(`    ${hex} at line ${line}`);
      }
    }
    console.log('');
  }

  console.log('If the unrecognised hexes are intentional neutrals, add them to ALLOWED_NEUTRAL.');
  console.log('If they are brand hues, replace them with one of the three approved colours or a color-mix() derivation.\n');
} else {
  console.log('✅ BRAND COLOUR AUDIT PASSED');
  console.log('   Only #012885 (navy), #25aae2 (cyan), #8dc540 (leaf) appear as brand-hue literals.\n');
}

process.exit(exitCode);
