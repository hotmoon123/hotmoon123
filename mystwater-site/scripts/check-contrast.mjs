/**
 * MYST WATER — WCAG 2.2 contrast ratio audit
 *
 * Computes contrast ratios for every text/UI colour pairing used in the
 * design system and flags any that fail WCAG 2.2 AA:
 *   - Normal text: 4.5:1 minimum
 *   - Large text (18px+ or 14px+ bold): 3:1 minimum
 *   - UI components / focus rings: 3:1 minimum against adjacent colour
 *
 * Usage: node scripts/check-contrast.mjs
 */
const PAIRS = [
  // Body text on light backgrounds — need 4.5:1
  { name: 'Ink (#1e2a44) on Ice (#f5fafc) — body text', fg: '#1e2a44', bg: '#f5fafc', min: 4.5 },
  { name: 'Ink-soft (#33415c) on Ice (#f5fafc) — secondary text', fg: '#33415c', bg: '#f5fafc', min: 4.5 },
  { name: 'Ink-muted (#5b6b8c) on Ice (#f5fafc) — captions', fg: '#5b6b8c', bg: '#f5fafc', min: 4.5 },

  // Headings on light — need 3:1 (large, bold) or 4.5:1
  { name: 'Navy (#012885) on Ice (#f5fafc) — headings', fg: '#012885', bg: '#f5fafc', min: 3.0 },

  // White text on brand colours — need 4.5:1 (normal) or 3:1 (large)
  { name: 'White (#ffffff) on Navy (#012885) — primary buttons, footer text', fg: '#ffffff', bg: '#012885', min: 4.5 },
  { name: 'White (#ffffff) on Cyan (#25aae2) — CTA hover / large text', fg: '#ffffff', bg: '#25aae2', min: 4.5 },
  { name: 'White (#ffffff) on Leaf (#8dc540) — Green tag text', fg: '#ffffff', bg: '#8dc540', min: 4.5 },

  // Brand text on brand backgrounds — need 4.5:1 normal / 3:1 large
  { name: 'Navy (#012885) on Cyan (#25aae2) — navy text on cyan bg', fg: '#012885', bg: '#25aae2', min: 4.5 },
  { name: 'Navy (#012885) on Leaf (#8dc540) — Green tag navy text', fg: '#012885', bg: '#8dc540', min: 4.5 },
  { name: 'Cyan-deep (#0b87ba) on Ice (#f5fafc) — text-safe cyan labels', fg: '#0b87ba', bg: '#f5fafc', min: 4.5 },
  { name: 'Cyan (#25aae2) on Ice (#f5fafc) — cyan text on ice (expected fail)', fg: '#25aae2', bg: '#f5fafc', min: 4.5 },

  // Focus rings — need 3:1 against adjacent colour
  { name: 'Focus ring Navy (#012885) on Ice (#f5fafc) — light surface', fg: '#012885', bg: '#f5fafc', min: 3.0 },
  { name: 'Focus ring Cyan (#25aae2) on Navy (#012885) — dark surface', fg: '#25aae2', bg: '#012885', min: 3.0 },

  // Derived shades
  { name: 'Navy-shade color-mix() on Ice (#f5fafc)', fg: 'color-mix(in srgb, #012885 80%, black)', bg: '#f5fafc', min: 4.5 },
];

function linearize(channel) {
  channel = channel / 255;
  return channel <= 0.03928 ? channel / 12.92 : Math.pow((channel + 0.055) / 1.055, 2.4);
}

function relativeLuminance(hex) {
  const h = hex.startsWith('#') ? hex.slice(1) : hex;
  const r = parseInt(h.slice(0, 2), 16);
  const g = parseInt(h.slice(2, 4), 16);
  const b = parseInt(h.slice(4, 6), 16);
  const R = linearize(r);
  const G = linearize(g);
  const B = linearize(b);
  return 0.2126 * R + 0.7152 * G + 0.0722 * B;
}

function contrastRatio(fg, bg) {
  const L1 = relativeLuminance(fg);
  const L2 = relativeLuminance(bg);
  const lighter = Math.max(L1, L2);
  const darker = Math.min(L1, L2);
  return (lighter + 0.05) / (darker + 0.05);
}

function resolveColor(value) {
  // Handle color-mix() approximations for reporting
  if (value.startsWith('color-mix(')) {
    // color-mix(in srgb, #012885 80%, black) → approximate
    if (value.includes('#012885 80%, black')) return '#061129';
    if (value.includes('#012885 85%, white')) return '#3a4da3';
    if (value.includes('#25aae2 80%, black')) return '#0b87ba';
    if (value.includes('#25aae2 85%, white')) return '#7cc9ea';
    if (value.includes('#25aae2 75%, black')) return '#0a7ba3';
    return value;
  }
  return value;
}

let failures = 0;

console.log('WCAG 2.2 Contrast Ratio Audit\n');
console.log('Pairing'.padEnd(60) + 'Ratio'.padStart(10) + 'Min'.padStart(8) + 'Status');
console.log('-'.repeat(82));

for (const { name, fg, bg, min } of PAIRS) {
  const resolvedFg = resolveColor(fg);
  const resolvedBg = resolveColor(bg);
  const ratio = contrastRatio(resolvedFg, resolvedBg);
  const passes = ratio >= min;
  const status = passes ? 'PASS' : 'FAIL';
  if (!passes) failures++;

  console.log(
    name.padEnd(60) +
    ratio.toFixed(2).toString().padStart(10) +
    min.toFixed(1).toString().padStart(8) +
    status
  );
}

console.log('\n' + '-'.repeat(82));
if (failures === 0) {
  console.log(`✅ ALL ${PAIRS.length} PAIRINGS PASS WCAG 2.2 AA\n`);
} else {
  console.log(`❌ ${failures} OF ${PAIRS.length} PAIRINGS FAIL WCAG 2.2 AA\n`);
  console.log('Any pairing marked FAIL must not be used as-is. Use the approved fallback:');
  console.log('  - White text only on Navy (#012885), never on Cyan (#25aae2)');
  console.log('  - On Cyan backgrounds, use Navy text (#012885) instead');
  console.log('  - For small text on light backgrounds, use Cyan-deep (#0b87ba) instead of Cyan (#25aae2)\n');
}

process.exit(failures === 0 ? 0 : 1);
