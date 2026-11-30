# Myst Water — Responsive Design & Accessibility Guide

**Project:** Myst Water — The Feel Good Water (concept site for MYST WATER COMPANY, Ghana)
**Branch:** `fix/responsive-myst` (from `arena/e80e82c1-hotmoon123` @ `30eff72`)
**Status:** Build complete, awaiting local verification + Playwright matrix run

---

## 1. Brand Colours (Exactly Three)

Three core brand hues. All other hues are derived tints/shades or neutrals.

| Role | Colour | Hex | Usage |
|------|--------|-----|-------|
| Brand 1 — Authority | Navy | `#012885` | Header, headings, primary buttons, footer, body text |
| Brand 2 — Awakening | Cyan | `#25aae2` | Hero accents, CTA hover, Blue/Clear design tags, focus rings on dark |
| Brand 3 — Freshness | Leaf | `#8dc540` | Green design tag, small freshness accents |

**Retired (never as literals):** `#283792`, `#0257cc`, `#0b1b3d`, `#061129`

**Derived (via `color-mix()`, not new brand colours):**
- `--navy-tint`: `color-mix(in srgb, var(--brand-navy) 85%, white)`
- `--navy-shade`: `color-mix(in srgb, var(--brand-navy) 80%, black)`
- `--cyan-tint`: `color-mix(in srgb, var(--brand-cyan) 85%, white)`
- `--cyan-shade`: `color-mix(in srgb, var(--brand-cyan) 80%, black)`
- `--cyan-text-safe`: `color-mix(in srgb, var(--brand-cyan) 75%, black)` — used sparingly, see contrast audit

**Audit script:** `node scripts/check-brand-colours.mjs` — fails if any retired brand-hue hex appears in `src/`.

---

## 2. Contrast Audit (WCAG 2.2 AA)

**Script:** `node scripts/check-contrast.mjs`

| Pairing | Ratio | Min | Status |
|---------|-------|-----|--------|
| Ink (#1e2a44) on Ice (#f5fafc) | 13.58 | 4.5 | PASS |
| Navy (#012885) on Ice (#f5fafc) | 12.15 | 3.0 | PASS |
| White on Navy (#012885) | 12.78 | 4.5 | PASS |
| Navy on Cyan (#25aae2) | 4.82 | 4.5 | PASS |
| Navy on Leaf (#8dc540) | 6.20 | 4.5 | PASS |
| Focus ring Navy on Ice | 12.15 | 3.0 | PASS |
| Focus ring Cyan on Navy | 4.82 | 3.0 | PASS |
| White on Cyan (#25aae2) | 2.65 | 4.5 | **FAIL — banned** |
| White on Leaf (#8dc540) | 2.06 | 4.5 | **FAIL — banned** |
| Cyan (#25aae2) on Ice | 2.52 | 4.5 | **FAIL — banned** |
| Cyan-deep (#0b87ba) on Ice | 3.85 | 4.5 | **FAIL — banned for normal text** |

**Rules:**
- White text only on Navy — never on Cyan or Leaf
- Navy text on Cyan or Leaf backgrounds (passes)
- Cyan-deep (#0b87ba) not used for small text on Ice — changed to Navy
- Focus rings: Navy on light surfaces, Cyan on Navy/dark surfaces

---

## 3. Design Tokens

**File:** `src/styles/tokens.css`

All values in `rem` except borders/shadows/touch targets (`px`).

### Type (fluid via `clamp()`, built on `rem` + `vw` — never `vw` alone)

| Token | Value |
|-------|-------|
| `--text-2xs` | `0.68rem` |
| `--text-xs` | `0.75rem` |
| `--text-sm` | `0.875rem` |
| `--text-base` | `1.0625rem` |
| `--text-md` | `1.1875rem` |
| `--text-lg` | `clamp(1.375rem, 1.1rem + 1vw, 1.75rem)` |
| `--text-xl` | `clamp(1.75rem, 1.2rem + 2.4vw, 2.5rem)` |
| `--text-2xl` | `clamp(2.25rem, 1.35rem + 4.4vw, 4rem)` |
| `--text-3xl` | `clamp(2.75rem, 1.5rem + 7vw, 6rem)` |

### Space (rem)

| Token | Value |
|-------|-------|
| `--space-1` | `0.25rem` | `--space-5` | `1.5rem` | `--space-9` | `6rem` |
| `--space-2` | `0.5rem` | `--space-6` | `2rem` | `--content` | `76rem` |
| `--space-3` | `0.75rem` | `--space-7` | `3rem` | `--gutter` | `clamp(1.25rem, 4vw, 3rem)` |
| `--space-4` | `1rem` | `--space-8` | `4rem` |

### Radius (rem)

| Token | Value |
|-------|-------|
| `--radius-xs` | `0.375rem` | `--radius-md` | `1.125rem` | `--radius-pill` | `999rem` |
| `--radius-sm` | `0.75rem` | `--radius-lg` | `1.625rem` |

### Focus (px touch target ring)

| Token | Value | Usage |
|-------|-------|-------|
| `--focus-ring-light` | `3px solid var(--brand-navy)` | Light surfaces |
| `--focus-ring-dark` | `3px solid var(--brand-cyan)` | Navy/dark surfaces |
| `--focus-offset` | `3px` |

### Breakpoints (documentation only — literal values in `@media`)

| Token | Value | Device class |
|-------|-------|--------------|
| `--bp-20` | `20rem` (320px) | tiny phones |
| `--bp-30` | `30rem` (480px) | compact phones |
| `--bp-48` | `48rem` (768px) | tablets |
| `--bp-64` | `64rem` (1024px) | laptops |
| `--bp-80` | `80rem` (1280px) | desktop |
| `--bp-100` | `100rem` (1600px) | large desktop |
| `--bp-120` | `120rem` (1920px) | 4K/TV |

**Rule:** CSS custom properties cannot be used inside `@media` queries. All breakpoints use literal `rem` values directly.

### Large screens

`@media (min-width: 120rem)` raises root font-size to 125% so 4K/TV screens stay readable.

---

## 4. Layout Map (Mobile-First, `min-width`)

| Section | ≤30rem | 30–48rem | 48–64rem | ≥64rem |
|---------|--------|----------|----------|--------|
| Hero | 1 col stack, actions full-width, figure 3:4 | 1 col, actions side-by-side | 2 col 1.05fr/0.95fr | 2 col, capped |
| TrustStrip | 1 col | 2 col | 2 col | 4 col |
| Products | 1 col, size strip wraps | 1 col | designs grid auto-fit | designs grid auto-fit |
| Wholesale | 1 col, form 1 col | 1 col, form 2 col | 2 col (copy+form) | 2 col |
| Delivery | 1 col | 1 col | 2 col | 2 col |
| Source | 1 col | 1 col | 2 col 1.05fr/0.95fr | 2 col |
| Reviews | 1 col | auto-fit ≥17rem | auto-fit ≥17rem | auto-fit ≥17rem |
| Faq | 1 col max-w 60rem | 1 col | 1 col | 1 col |
| Contact | 1 col | 1 col | 2 col | 2 col |
| Footer | stack | wrap | wrap | wrap |
| StickyCta | shown | shown | hidden | hidden |

**Grid rule:** `repeat(auto-fit, minmax(min(100%, 16rem), 1fr))` for intrinsic grids.

**Max-width cap:** Content does not stretch beyond `--content` (76rem) at 3840px/7680px.

---

## 5. Component Behaviour

### Header (`src/components/Header.tsx`)
- Sticky top, `z-index: 80`
- Desktop nav at 64rem+; mobile toggle (44×44px) below 64rem
- Escape closes mobile menu
- Skip link: first focusable item, `href="#main"`

### SplashScreen (`src/components/SplashScreen.tsx`)
- **Modal dialog:** `role="dialog"`, `aria-modal="true"`
- Page behind made `inert` while open
- Skip button always visible (top-right of dialog)
- Auto-dismiss after 5s, **paused on focus/hover**, skipped entirely if `prefers-reduced-motion: reduce`
- Dismiss via: Skip button, Escape, Enter, Space, tap/pointer
- **No body scroll lock** (removed)
- Focus returns to skip link on close
- `restorePage()` called on all close paths including unmount (error cleanup)

### Wholesale form (`src/components/Wholesale.tsx`)
- All inputs labelled (`<label>` + `htmlFor`)
- Errors via `aria-describedby`
- Inputs min-height 46px
- Honeypot: visually hidden + `aria-hidden`
- **No-JS fallback:** visible `https://wa.me/` link and `mailto:` link below form

### FAQ (`src/components/Faq.tsx`)
- Native `<details>`/`<summary>` (works without JS)
- Summary focusable, clear open/closed state

### Images
- Hero: `width={503}`, `height={609}`, `fetchPriority="high"` — no lazy (hero)
- Products: `loading="lazy"`, `width={640}`, `height={480}`
- Source: `loading="lazy"`, `width={399}`, `height={501}`
- Contact map iframe: `loading="lazy"`
- All: `display: block`, `max-width: 100%`, `height: auto`, `aspect-ratio` where applicable
- **Not done:** `srcset`/`sizes`, AVIF/WebP variants (source files don't exist — no invented images)

### Sticky CTA (`src/components/StickyCta.tsx`)
- Shown below 48rem, hidden above
- Page bottom padding: `4.5rem` (matches CTA height)
- `env(safe-area-inset-bottom)` respected
- Does not cover footer links or form submit button (hidden above 48rem)

### Fonts
- Archivo Black (display) + Inter (body) via Fontsource
- `font-display: swap` handled by Fontsource default
- **Not done:** `<link rel="preload">` for Archivo Black (hashed filename unknown at build time)

---

## 6. Accessibility Features

- **WCAG 2.2 AA** contrast (light mode only; dark mode out of scope this iteration)
- **Colour never alone:** icons + text, patterns + colour
- **Semantic HTML:** landmarks (`<header>`, `<main>`, `<footer>`, `<section>`), heading order (h1→h2→h3), labelled fields
- **Visible focus:** `:focus-visible` outline 3px, offset 3px
- **DOM = visual order:** no `order` hacks, no `flex-direction: row-reverse`
- **No hover-only content:** all interactive states have keyboard equivalents
- **`overflow-wrap: anywhere`** on body
- **Touch targets ≥ 44×44px** on all interactive elements
- **Reduced motion:** all animations/transitions → 0.01ms
- **Forced-colors:** transparent borders, `forced-color-adjust: preserve`
- **Print stylesheet:** hides nav/CTA/splash, shows contact/delivery/FAQ, black text on white
- **Skip link:** first focusable item
- **Viewport meta:** `width=device-width, initial-scale=1, viewport-fit=cover`, zoom unblocked

---

## 7. Test Plan

### Unit/Component Tests (vitest + jsdom + jest-axe)
- **Command:** `npm run test` (in `mystwater-site/`)
- **Result:** 19/19 passing
- **Typecheck:** `npm run typecheck` — passes
- **Build:** `npm run build` — passes

### Responsive Viewport Matrix (Playwright)
- **Command:** `npm run test:e2e` (requires `npx playwright install chromium` first)
- **Status:** Cannot run in this sandbox (Playwright CDN not in allowed outbound hosts)
- **Run locally on Windows:**
  ```powershell
  cd C:\Users\L A T I T U D E\Downloads\hotmoon123-main (1)\hotmoon123-main\mystwater-site
  npm ci
  npx playwright install chromium
  npm run dev &  # start dev server on :5173
  npx playwright test tests/e2e/responsive-matrix.spec.ts
  ```
- **Viewports tested (each twice — pass 1 + regression pass 2):**
  240×320, 320×480, 375×667, 390×844, 414×896, 360×780,
  768×1024, 1024×768, 1280×800, 1440×900, 1920×1080, 2560×1440, 3840×2160
- **7680×4320 (8K):** attempted; skipped if headless browser can't render — marked unverified
- **Checks per viewport:** `scrollWidth <= clientWidth`, axe-core WCAG 2.2 AA, touch targets ≥44px
- **Additional:** 200% zoom, 400% zoom, forced-colors, reduced motion, print emulation, root text 200%, keyboard-only tab order

---

## 8. Known Gaps (Not Done)

| Item | Status | Notes |
|------|--------|-------|
| Playwright viewport matrix | Not run | Can't download Chromium in sandbox — run locally |
| `srcset`/`sizes` on images | Not done | Source image files don't exist — no AVIF/WebP variants |
| Font preload (`<link rel="preload">`) | Not done | Hashed font filename unknown at build time; Fontsource import handles loading |
| `font-display: swap` explicit | Not needed | Fontsource v5 defaults to `swap` |
| Dark mode | Out of scope | Light-only this iteration; forced-colors supported |

---

## 9. Local Verification Commands

Run from `mystwater-site/` directory:

```powershell
npm ci
npx tsc --noEmit          # typecheck
npm run test              # vitest 19/19
node scripts/check-brand-colours.mjs   # brand audit
node scripts/check-contrast.mjs        # contrast audit
npm run build             # production build
```

Then for Playwright (local machine with browser):

```powershell
npx playwright install chromium
npm run dev &  # in one terminal
npx playwright test tests/e2e/responsive-matrix.spec.ts  # in another
```

---

## 10. Delivery

No push, PR, or merge until user verifies locally and writes **"send it to the GitHub repo"**. PR #1 stays unmerged.
