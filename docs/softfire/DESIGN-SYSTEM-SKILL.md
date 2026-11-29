# SKILL: SoftFire design system

> **What this file is.** A Skill, not a prompt. A prompt says *what to build*; a
> Skill says *how this codebase builds it*. Hand this to any agent, human or model,
> before it touches `styles.css`, `tokens.css` or `index.html`. If it does not
> follow this, the result is off-brand even when it looks fine.
>
> **Why it exists.** `tokens.css` already claims it is the design system — and it
> is, for colour, type, space and motion. What it does not contain is the
> **component rules, the exceptions, or the audit**. Three separate audits found
> the same problem: the values are disciplined, the *usage* was undocumented, so
> every new section reinvents a spacing or drops a state. This file closes that.

---

## 1. Non-negotiables

Five rules. Breaking any one of them is a defect, not a style choice.

| # | Rule | Why |
|---|---|---|
| 1 | **One accent.** Gold `--c-gold` is the only attention colour. | A second accent makes neither stand out |
| 2 | **One radius: 5px.** No pills, no cards with 12px corners. | The system has one corner; new ones read as a different product |
| 3 | **Words are Inter. Numbers are JetBrains Mono, tabular.** Never mixed. | Every figure on the page lines up; mixed type breaks the column |
| 4 | **Three weights only: 400 / 600 / 700.** 500 does not exist. | The variable font ships 100–900; using 500 makes headings look soft |
| 5 | **Nothing below 12px except inside an SVG.** | 9–11px text was the single biggest legibility defect found |

---

## 2. Token architecture — three tiers, and which one to use

The files already have tiers. Use them in this order; never skip down.

```
TIER 1 · PRIMITIVE   --c-gold, --c-charcoal, --s-4, --fs-h2
                     raw values. Never used directly in a component.
        ↓
TIER 2 · SEMANTIC    --accent, --text-primary, --surface-page
                     what it MEANS. This is what components use.
        ↓
TIER 3 · COMPONENT   --btn-h, --nav-h, --rail-w
                     one component's fixed geometry.
```

**The rule:** a component reads Tier 2 or Tier 3. It reads Tier 1 **only** when the
value is a primitive being assigned *into* Tier 2 or 3 (`--accent: var(--c-gold)`).
A component that writes `color: var(--c-gold)` has skipped a tier and will break
the first time gold stops meaning "accent".

### Naming convention — the half that was missing

Current names are inconsistent. This is the convention from here on:

| Kind | Pattern | Example | Note |
|---|---|---|---|
| Primitive colour | `--c-{name}` | `--c-gold` | already correct |
| Primitive space | `--s-{step}` | `--s-4` | step, not pixels — `--s-4` is 16px |
| Primitive type | `--fs-{role}` | `--fs-h2` | role, not size |
| Semantic colour | `--{property}-{role}` | `--text-primary`, `--surface-page` | already correct |
| Component size | `--{component}-{dim}` | `--btn-h`, `--nav-h` | already correct |
| **Component spacing** | `--{component}-pad` | *(none yet)* | add rather than inline |

**Do not invent a new prefix.** There are three (`c`, `s`, `fs`) plus semantic
properties. A fourth (`--space`, `--color`, `--size`) would mean two names for one
concept, which is how a system rots.

---

## 3. Spacing — the 4/8 rhythm, and its three legal exceptions

Scale: **4 · 8 · 12 · 16 · 24 · 32 · 40 · 48 · 64 · 96 · 128**
Layout gaps are multiples of **8**. Inside a component, **4** and **12** are the
only half-steps.

### The exceptions, documented for the first time

An audit of every `padding` / `margin` / `gap` found three values off the rhythm.
All three are **optical corrections, not mistakes** — and all three must be
written as `calc()` so the intent survives a future edit.

| Value | Where | Why it is correct | How it must be written |
|---|---|---|---|
| `calc(var(--s-4) - 1px)` | `.choice[aria-pressed="true"]` | A 2px border replaces a 1px border; without the −1px the control grows 2px on selection and the row jumps | `calc(var(--s-4) - 1px)` — **already correct** |
| `2px` | `.unit` top margin, `.doc-table td[data-label]::before` | Aligns a mono descender to the cap-height of the Inter line above it | `calc(var(--s-1) / 2)` |
| `3px` | `.process .n`, `.doc-sum .doc-n` padding-top | Optically centres a mono numeral against a taller heading | `calc(var(--s-1) - 1px)` |

**The rule that replaces "nothing else exists":** a value off the rhythm is
allowed **only** if it is a `calc()` of a token, **and** it is listed in this
table. Anything else is a drift.

---

## 4. Typography

### Scale — 1.333, base 16, four steps visible per screen, never five

| Token | Value | Use |
|---|---|---|
| `--fs-display` | clamp(2.75rem → 4.1875rem) | the hero headline, once per page |
| `--fs-h1` | clamp(2.125rem → 3.125rem) | page title on a sub-page |
| `--fs-h2` | clamp(1.75rem → 2.375rem) | section heading |
| `--fs-h3` | clamp(1.3125rem → 1.75rem) | sub-section |
| `--fs-h4` | 1.125rem | card / list heading |
| `--fs-body` | **1rem — the floor** | paragraph |
| `--fs-small` | 0.875rem | second line, caption |
| `--fs-label` | **0.75rem — the minimum** | mono label, table header, chip |

### Component typography rules

- **`.label`** — mono, 12px, `+0.08em`, uppercase, **gold**. It is the only gold
  text on a surface. It never sits directly above a gold heading, or the accent
  cancels itself.
- **`.display`** — `line-height: 1.00`, `letter-spacing: -0.03em`. Tight on
  purpose; loosening it makes the hero read as a paragraph.
- **`.num`** — always `font-variant-numeric: tabular-nums` via `--num`. A figure
  without it will not align in a column.
- **`.lede`** — 46ch max. Body prose is 30em. Both are measured, not guessed.
- **Never justify.** Never centre more than three lines.

---

## 5. Colour

**Palette: five colours, no sixth.** Charcoal field, cream ink, gold accent,
orange for focus and links, cherry as a **surface only**.

| Semantic token | Resolves to | Contrast | Rule |
|---|---|---|---|
| `--surface-page` | `--c-charcoal` | — | the field |
| `--surface-raised` | `--c-charcoal-2` | — | cards sitting on the field |
| `--surface-fill` | `--c-cherry` | cream 7.66:1 | inverted band; cream text only |
| `--text-primary` | `--c-cream` | 15.75:1 | body |
| `--accent` | `--c-gold` | 9.05:1 | **the only attention colour** |
| `--text-link` | `--c-orange` | 5.38:1 | links and **every** focus ring |
| `--text-muted` | `--c-muted` | 6.65:1 | second line |
| `--border-control` | cream / .38 | 3.16:1 | the WCAG 1.4.11 floor for a control boundary |

### Colour rules that override taste

1. **Cherry is never text.** 2.06:1. It is a background.
2. **`--border-hairline` (12%) is decoration only.** A boundary that carries
   meaning needs `--border-control` (38%, measured 3.16:1). 28% measured 2.28 and
   **failed**.
3. **The focus ring is orange, always, 2px.** Not gold — gold on a gold element
   is invisible.
4. **No colour is used as the only signal.** Every state also carries text or shape.
5. **`#fff` / `#000` appear only in `@media print` and in mask gradients.** Anywhere
   else is a token bypass.

---

## 6. Semantic colour, and the state matrix

Every component that can change state must define **seven**. A component missing
any of them is incomplete, not "fine for now".

| State | Visual | Check |
|---|---|---|
| default | per component | — |
| hover | border or colour shift, `--dur-component` | pointer only |
| **focus-visible** | `2px` orange ring, offset 2–4px | keyboard only — never `:focus` |
| active / pressed | cream at 16% or border → cream | — |
| **disabled** | muted text, `--border-hairline` | must **explain why** |
| **loading** | no spinner alone; text change or reduced-motion-safe pulse | respects `prefers-reduced-motion` |
| **error** | cherry surface + cream text + a sentence | never colour alone |

**The audit result:** 23 `:focus-visible` rules exist and 7 `prefers-reduced-motion`
blocks exist — both are strong. **`disabled` and `loading` are not systematically
styled.** That is the gap this Skill exists to stop repeating.

---

## 7. Layout and responsive behaviour

| Rule | Value |
|---|---|
| Container | **1160px**, 24px gutter, 112px rail from 1024px up |
| Grid | CSS Grid, `gap` from the spacing scale only |
| Breakpoints | 560 · 640 · 719 · 768 · 860 · 900 · 1023 · 1024 |
| Priority | mobile-first base, then `min-width` |
| Viewport | `width=device-width, initial-scale=1` — never a fixed width |
| Overflow | nothing may cause horizontal scroll at **320px** |

**States that must be designed, not discovered:** empty · loading · error ·
success · disabled · partial data. A section that only exists in its happy state
is half a section.

---

## 8. Accessibility — the floor, not the goal

| Requirement | Minimum |
|---|---|
| Contrast — body text | **4.5:1** |
| Contrast — large text (≥24px, or ≥18.66px bold) | **3:1** |
| Contrast — a control's boundary | **3:1** |
| Touch target | **44 × 44 px** (`--btn-h`) |
| Focus | visible on every interactive element, 2px, offset ≥2px |
| Keyboard | every control reachable, no trap, DOM order = visual order |
| Motion | every animation inside `prefers-reduced-motion: reduce` |
| Text size | **12px absolute minimum**, and never for anything you must read |
| Images | `alt` on every one; decorative = `alt=""` |
| Landmarks | one `<main>`, nav labelled, skip link first |

**Not negotiable at this size of project:** the touch floor and the 12px floor,
because the audience is on a phone in daylight, not a 27-inch monitor.

---

## 9. Component contracts

The shipped set, and what each one owes the system.

| Component | Class | Contract |
|---|---|---|
| Button | `.btn` | min-height `--btn-h`; one `.btn` per view is the primary; `.btn-quiet` is secondary |
| Card | `.card` | radius 5; padding `--s-8`; one elevation only |
| Fact | `.fact` | `.n` is gold mono 12px; heading is `--fs-h4`; body is muted |
| Buyer tile | `.buyer` | `border-top` 2px `--border-control`; hover moves **border colour only**, never position |
| Choice | `.choice` | `aria-pressed`; selected swaps to cream border **and** compensates padding by −1px |
| Chip | `.chip` | 28px height; mono 12px uppercase; gold-tinted border |
| Document | `.doc` | `<details>`; closed by default; summary is focusable and shows a chevron |
| Table | `.doc-table` | stacks under 767px; each `td` carries `data-label` |
| Label | `.label` | the only gold text; never above a gold heading |

**A new component may be added only if** it (a) uses tokens exclusively, (b)
defines all seven states, (c) states its focus style, and (d) is added to this
table in the same change.

---

## 10. How to test a Skill — do not assume it worked

The framework says *"Don't assume your Skill works. Test it."* So this file ships
with a test, and the test is a **command**, not an opinion.

```bash
cd docs/softfire
python3 verify-claims.py
```

It must print **All N checks passed**. Then run the design audit:

```bash
python3 tools/check-design-system.py
```

Which checks, against the real files:

| Check | Fails when |
|---|---|
| Token-only colour | a hex appears outside `@media print` / masks |
| Radius discipline | a `border-radius` is neither `--r-1`, `0`, nor `50%` on a dot |
| Type floor | a real (non-SVG) `font-size` is under 12px |
| Scale discipline | a `font-size` in px instead of a `--fs-*` token |
| State coverage | a component has hover but no `focus-visible` |
| Weight discipline | `font-weight: 500` appears |
| Rhythm discipline | a spacing value is off-scale and not a documented `calc()` |

**And the review questions from the framework, answered honestly:**

- *Did it follow the design rules?* — the audit above answers this, not a feeling.
- *Did it reuse existing components?* — count new classes; more than two new
  classes for a section that is not a new component is a smell.
- *Did it maintain consistency?* — the token audit answers it.
- *Did it make unsupported assumptions?* — every claim still has to trace to a
  source file, which `verify-claims.py` enforces.
- *Did it miss important states?* — the seven-state matrix in §6 is the checklist.

---

## 11. What this Skill deliberately does not cover

Stated so nobody assumes it was forgotten:

- **Figma.** This project has no Figma file and no Figma MCP. The framework's
  `/figma-*` Skills assume a canvas this project does not have; the tokens here
  are the equivalent, and `tokens.css` is the single source.
- **MCP connectors.** No Google Drive, Notion or Figma connection exists in this
  project's pipeline. Adding one would mean a token with write access to a client's
  account, which the security rules in `SECURITY-HOSTING.md` refuse.
- **Dark/light mode.** The site is dark-only by decision, not by omission.
- **Container queries.** Not used; the components live in one fixed grid. Adding
  them without a second context would be complexity with no payoff.

---

*Version 1.0 · derived from `tokens.css` v4, `styles.css`, and three measured
audits. When the system changes, this file and the audit script change with it, in
the same commit.*
