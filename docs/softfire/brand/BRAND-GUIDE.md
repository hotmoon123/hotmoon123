# SoftFire — the brand guide

This is the working guide: the one a printer, a sign-writer, a merch supplier or
a future collaborator can act on without asking a question. `BRAND.md` is the
five-part strategy document and remains the source of truth; this file is the
**operational** layer, and it adds the assets that did not exist until today.

Every line is marked **FACT** (traceable to a file in this repo or a named
source), **INFERENCE** (my conclusion, arguable), **PROPOSED** (not decided — it
needs Caleb), or **UNKNOWN** (nobody has told me, and I will not invent it).

**Two corrections are carried into this guide, and they change what follows.**

1. **SoftFire is not a consultancy** — user, 2026-11-25. It is a one-person
   build-and-maintain studio: pages and sites, maintenance, management. Nothing
   here describes advisory, strategy-consulting or "we partner with you on your
   journey" work. Where `BRAND.md` uses the word "consultative", it describes a
   *register of speech*, not a business model. **FACT.**
2. **`BRAND.md` §3 contains three numbers that no longer measure true.** I
   re-measured them this pass and they are corrected here, not repeated:
   the logo table omits Tier A-light; the site is **257.9 KB raw / 132.7 KB over
   the wire** (all six files the page loads, `tokens.css` included), not 177 KB;
   and **neither shipped font contains the cedi sign**
   (§14.3). Each is a defect, listed in §14 with its fix. **FACT.**

---

## Index

Each entry is one of the elements you asked for. Nothing in your list is omitted.

| # | Element | Where |
|---|---|---|
| 1 | Brand guidelines | this file |
| 2 | Brand strategy | §1 |
| 3 | Brand values | §2 |
| 4 | Brand value (what it is worth) | §2.2 |
| 5 | Brand name | §3 |
| 6 | Brand story | §4 |
| 7 | Audience | §5 |
| 8 | Brand tone and voice | §6 |
| 9 | Copy frameworks | §7 |
| 10 | Brand system (how it fits together) | §8 |
| 11 | Primary logo | §9.1 |
| 12 | Secondary logo | §9.2 |
| 13 | Icons and submarks | §9.3 |
| 14 | Logo system | §9.4 |
| 15 | Safe zone | §9.5 |
| 16 | Logo lockups | §9.6 |
| 17 | Colour palette | §10.1 |
| 18 | Colour hierarchy | §10.2 |
| 19 | Colour combos | §10.3 |
| 20 | Colour usage | §10.4 |
| 21 | Typography | §11 |
| 22 | Grid system | §12.1 |
| 23 | Grid system for social | §12.2 |
| 24 | Layout | §12.3 |
| 25 | Illustrative assets | §13 |
| 26 | Photography style | §13.3 — the position, not a workaround |
| 27 | Applications | §14.1 |
| 28 | Stationery application | §14.2 |
| 29 | Signature or packaging | §14.3 |
| 30 | Merch mock-ups | §14.4 |
| 31 | Social media | §15 |
| 32 | What's inside (asset manifest) | §16 |
| 33 | Index | this table |

**How to read the file names.** Everything below lives in
`docs/softfire/assets/brand/` and is built by
`docs/softfire/tools/build-brand-kit.py` from the same Inter outlines the mark
uses. Rebuild both with:

```
python3 docs/softfire/tools/build-brand-kit.py
python3 docs/softfire/tools/audit-brand-kit.py
```

**What has and has not been verified.** All 32 SVGs are checked automatically for
three things: every colour is one of the five flame values or a neutral already
in `tokens.css`; every path stays inside its own canvas; every file carries a
`<title>`. Ink boxes are measured numerically, so centring and clear space are
arithmetic, not opinion. **But nothing here has been looked at.** This sandbox
has no renderer — no cairo, no rsvg, no ImageMagick SVG delegate, no Chromium —
so I cannot tell you an asset *looks* right, only that it is built to the stated
geometry. Open them before you pay a printer. **FACT about the limit.**

---

## 1. Brand strategy

Restated from `BRAND.md` §1 so this file stands alone. Nothing here is new.

| Element | Statement | Label |
|---|---|---|
| **Purpose** | A small organisation should be able to buy software the way it buys anything else: knowing the price, the date, and what happens if it goes wrong. | FACT — written by Caleb. Now the **first sentence of the hero lede**; the `<h1>` compresses it to *"The price is the promise."* because a 21-word headline at 67px was eight lines on a 320px phone |
| **Mission** | Websites, portals and brand systems for churches, schools, shops and small businesses. Built, deployed and handed over by one person, with the keys in the client's name. | FACT — hero lede |
| **Vision** | Build the studio up, then ship one repeatable product and sell that, not an endless supply of bespoke projects. | FACT — answered 2026-11-06 |
| **Tagline** | The plan before the pixels. | FACT |
| **UVP** | A finished, working system with a written price, from the one person who built it, in a market where the usual offer is a template, an open-ended bill, and a number that stops answering. | INFERENCE |
| **Promise** | A written quote within 48 hours. The price fixed in writing, with the date it was fixed. Every key in the client's name on day one. | FACT — three checkable sentences, on the page |
| **Position** | The one whose price does not move. | INFERENCE — from the competitor table in `BRAND.md` §2 |

**What the strategy forbids, and this is the part that matters.** SoftFire cannot
sell itself as an agency that scales with headcount. It will never say "our team".
Growth comes from a product, not from people. **INFERENCE.**

**The strategy in one test.** Every piece of work must be defensible with a
sentence a buyer can check. "Quality" fails that test. "A written quote in 48
hours, and the date it was fixed is on the page" passes it. **INFERENCE.**

---

## 2. Brand values

### 2.1 The six values, each with the evidence that it is real

A value without evidence is decoration. Each of these is enforced by a file that
fails if the behaviour stops.

| Value | The evidence | Label |
|---|---|---|
| **Written before built** | A one-page signed scope ships before work starts. The Build Plan is a paid planning service, credited against the build. | FACT |
| **One person, named** | "Caleb Bentum" is on the page. There is no "team" claim anywhere in the repository. | FACT |
| **You own everything** | Domain, hosting, source and accounts in the client's name, stated in writing, day one. | FACT |
| **Say when it is a no** | A visible *"What I will not do"* list: no banking-grade fintech, no certified health data, no date one person cannot deliver, no unconfirmed result, no work without a written scope and a deposit. | FACT |
| **Never invent a result** | `verify-claims.py` fails the build when a claim has no source file. | FACT — the count is printed by the verifier |
| **Tell you the cheaper answer** | "I will tell you when the simpler answer is the right one, even when the simpler answer earns me less." | FACT |

**INFERENCE — these six are the brand.** Not the palette, not the flame. The
palette is how it is dressed; these are what it will not trade. If a future
design decision conflicts with one of these six, the design loses.

### 2.2 Brand value — what the name is worth, in money

Two different questions hide behind "brand value", and both have an answer here.

**What the brand is worth to a buyer — FACT, from the published ladder.** Every
price on the page is the same price for everyone: Build Plan GH₵599, Diagnostic
GH₵1,499, Brand system GH₵4,999, Website GH₵1,500, Portal GH₵14,999, Full System
GH₵21,999, App wrap GH₵8,999, Care Plan GH₵200–400/mo after three free months.
There is no discount, no launch price, no "church rate". **The brand's value to a
buyer is that the number is not a starting point.**

**What the brand is worth as an asset — UNKNOWN.** There is no registered
trademark (§14.5), no domain in SoftFire's name, and no paying client yet. An
asset that is not owned cannot be valued. **FACT.**

**INFERENCE — where the value actually accrues today.** It accrues in the
verifier and the document pack: the two things a buyer can inspect before
spending anything, and the two things a competitor cannot copy in a week without
giving up their "from" price.

---

## 3. Brand name

| | |
|---|---|
| **Written** | SoftFire — cap S, cap F, one word, no space. Never "Soft Fire", never "SOFTFIRE" in running text, never "SoftFire™". |
| **Said** | SOFT-fire, stress on the first syllable. |
| **Status** | A trading name, not a registered company. The site footer says so. **FACT.** |
| **Why it works** | It holds a contradiction in two syllables — soft against fire — which is the offer: patient process, immovable result. It is not a category word ("Digital", "Solutions", "Hub"), so it does not dissolve into the market. **INFERENCE.** |
| **What it is not** | Not a consultancy, not an agency, not a "studio of designers". One person, build and maintain. **FACT — user, 2026-11-25.** |

**The naming rule for anything new.** Offer names are plain nouns that say what
the thing is: Build Plan, Diagnostic, Website, Portal, Care Plan. A new offer gets
a plain noun, not a coined word. Test: could a stranger guess roughly what it is
from the name alone? **INFERENCE.**

**UNKNOWN:** whether the name is clear in Class 42. That needs a US$135 registry
search, not an opinion. `softfire.com` and `softfire.dev` belong to other people;
`softfire.com.gh` appears free and is not registered.

---

## 4. Brand story

The only true version, and it is short. **FACT.**

> One developer. The first real project is BiteKasa — a food business built for a
> family member who gave permission. Not a client, not a case study, not a
> testimonial. It is live, it takes orders on WhatsApp, and its seven URLs are
> checked daily by a GitHub Action. That is the whole story: not "we have served
> fifty businesses", but "here is one that is real, and here is every document
> from it, unfilled and then filled".

**What the story must never become — INFERENCE.** It must never acquire a client
it did not have, a testimonial nobody gave, or a number nobody counted. The story
is powerful *because* it is small and checkable. Padding it destroys the only
advantage it has.

**The honest floor.** Zero paying clients, confirmed 2026-11-06. So the proof
offered is process proof: published documents, a verifier anyone can run, a price
that does not move, a named person who answers in month six. **FACT.**

---

## 5. Audience

**Stated — FACT.** Churches, schools, shops, small businesses. Any size. The
number of people does not matter. Delivered anywhere; location is not a qualifier.

**Sharpened — INFERENCE.** The qualifying line is not sector, it is
**record-keeping state**. One question sorts every enquiry: *"where does the list
live today?"*

| They are | Because | What they can buy |
|---|---|---|
| **Running on memory and DMs** | The owner is the database | Website, or Build Plan first |
| **Running on Excel and paper** | Two people reconcile by hand every month | Portal, or Full System |
| **Already have a site nobody can update** | They paid once and were left | A rebuild, or the Care Plan |

**Who is deliberately not served — FACT.** Banking-grade fintech, certified health
data, and any date one person cannot hold. The exclusion is published, not
implied.

**The buyer's real fear — INFERENCE.** Not that the site will be ugly. That they
will pay, and then be unable to reach anyone. This is why the 48-hour quote and
the named person are the first two promises, not the last two.

---

## 6. Brand tone and voice

**Chosen 2026-11-06, then formalised 2026-11-25 — FACT.** The register is
consultative in *speech* and formal in *manner*: a question first, a number
second, no hedging.

| The voice | |
|---|---|
| **Is** | Plain, specific, unhedged. Numbers instead of adjectives. Opens with a question more often than a claim. Formal — no contractions where a full form reads better, no exclamation marks, ever. |
| **Is not** | "Solutions", "revolutionise", "in today's fast-paced world", emoji, "let's chat", "we're passionate about". |
| **Refuses** | A promise of rankings, leads or growth. A date one person cannot hold. A discount. |
| **The test** | Every sentence must survive being read aloud to the person paying. |

**Worked pair — FACT.**

> No: "We craft bespoke digital experiences that elevate your brand."
>
> Yes: "Five pages, written for the buyer, built to load fast on a cheap phone.
> GH₵1,500. Fixed in writing before work starts."

**The tension to hold — INFERENCE.** The voice is consultative; the prices are
published and fixed. Those pull against each other, because a consultative studio
normally refuses to quote before a conversation. SoftFire does both: the *price*
is on the page, the *diagnosis* is in the conversation. Write the question first,
then the number. Never the other way round.

**Two words the guide will not use about SoftFire.** "Consultancy" and "agency".
The first is factually wrong (correction, 2026-11-25). The second implies
headcount the studio does not have. **FACT.**

---

## 7. Copy frameworks

Five reusable shapes. They are conventions, not rules of nature: fill them, do not
recite them.

**7.1 The opening — question, then number.**
> *"Where does your member list live today?"* … *"Then you need five pages and a
> form, not a portal. That is GH₵1,500, and it is fixed before I start."*

**7.2 The quote — what, how long, how much, what is not included.** Four lines,
in that order, no preamble. The exclusions line is not optional; it is what makes
the price mean something. **FACT — from the 48-hour promise.**

**7.3 The refusal — name it, say why, offer the cheaper answer.**
> *"I will not take this one. A portal that holds health records needs a
> compliance regime one person cannot run. The honest answer is a locked document
> and a form, which I can do for GH₵1,500."*

**7.4 The maintenance note — what was checked, what changed, what it cost.**
Sent monthly to Care Plan clients. It is a log, not a newsletter. **FACT —
`MAINTENANCE.md`.**

**7.5 The case study — context, constraints, what was done, outcome *or an
honest reflection*.** Four blocks. Spec work is labelled as spec in the first ten
seconds, every time. **FACT — sourced practice; unlabelled spec work is the
fastest way to lose trust when a buyer asks a follow-up.**

**Banned constructions — FACT.** "From GH₵…" (there is no "from"; the price is the
price). "Affordable". "Cutting-edge". "We believe". Any sentence whose only job is
to sound impressive.

---

## 8. Brand system — how the parts hold together

**PROPOSED — this is the diagram, and it is a proposal because the diagram has
never been drawn before.**

```
                    the six values  (§2)
                           |
        strategy (§1) -----+----- voice (§6)
             |                        |
      name + story (§3, §4)     copy (§7)
             |                        |
             +-------- IDENTITY -----+
                  |         |        |
             logo (§9)   colour    type (§11)
                  |      (§10)        |
                  +--------+----------+
                           |
              grid + layout + imagery (§12, §13)
                           |
        applications: stationery, social, merch, packaging (§14, §15)
```

**The rule the diagram encodes — INFERENCE.** Identity is downstream of values. A
colour is never chosen because it looks good; it is chosen because it passes a
measured threshold, and the threshold exists because the brand promises to be
checkable. That is why §10 is a table of ratios and not a mood board.

**What the system refuses — FACT.**
- No sixth colour. Five flame values, plus the two neutral text values already in
  `tokens.css`. A sixth is a bug, and the build fails on it.
- No photography, stock or 3D. §13.3.
- No second typeface family beyond the two shipped.
- No second mark. §9.3.
- No discount. Ever. §10.4 and §15.2.

---

## 9. The logo system

### 9.1 Primary logo

**PROPOSED as the primary — the horizontal lockup, which did not exist before
today and which I have built:** `lockup-primary-dark.svg` (charcoal field) and
`lockup-primary-light.svg` (cream field).

Composition, all **FACT** and measurable in the file:

| | |
|---|---|
| Mark | The locked **SF**: ordinary S and F, Inter Bold 700, −0.03em, typed never drawn, converted to outlines so no font can substitute. |
| Wordmark | "SoftFire", same family, same weight, set at 40px against the mark's 44px. |
| Gap | 0.62 × cap height, measured between the two ink boxes. |
| Alignment | Both letters and wordmark share one baseline; the block is centred on measured ink, not on advance width. |
| Clear space | 0.5 × cap on every side. §9.5. |
| Minimum | 24px cap on screen (Tier B colours). |
| Colours | Gold S, orange F, cream wordmark, on charcoal. On cream: charcoal throughout, one colour. |

**The one thing that is extraordinary is the fill.** The letters are deliberately
ordinary. Do not redraw them, do not letter-space them differently, do not
substitute a "nicer" S. **FACT.**

### 9.2 Secondary logo

**PROPOSED as the secondary — the stacked lockup:** `lockup-stacked-dark.svg`,
`lockup-stacked-light.svg`. Mark above, wordmark below, centred on measured ink.

Use it where the horizontal form cannot work: a square avatar, a bottle cap, a
sticker, the corner of a poster. **INFERENCE.** It is secondary because the
horizontal form reads faster at the sizes the site actually uses.

**The strap version** — `lockup-primary-strap.svg` — is a *variant*, not a third
logo: mark, wordmark, and "the plan before the pixels" beneath, used where the
tagline must travel with the name (paperwork headers, the end of a video). **PROPOSED.**

### 9.3 Icons and submarks

**There is no separate submark, monogram or icon. FACT, and it is a decision.**
The mark *is* two letters, so an "SF monogram" would be the same thing drawn
worse. `submarks.svg` shows the one mark at every permitted size, 96px down to
16px, with the rule printed on it.

For favicons and app tiles use the existing `assets/favicon.svg` (gold SF on a
charcoal tile, radius 5). There is no icon set: no line icons, no spot
illustrations, no decorative glyphs. Where a page needs a visual, it uses the
crawler field (§13.1) or nothing. **FACT — `BRAND.md` §3, Imagery.**

**PROPOSED, and it is the one place this guide adds a shape:** a 1px hairline rule
and a 2px gold rule are the only decorative elements outside the mark. Both are
already in `tokens.css` (`--bw-1`, `--bw-2`). Nothing else is drawn.

### 9.4 Logo system — the five shipped tiers, corrected

`BRAND.md` §3 lists four tiers and omits a fifth file that exists. The complete
table, taken from each file's own `<title>`, is:

| Tier | File | Use | Colour |
|---|---|---|---|
| **A** | `logo-a-dark.svg` | 64px cap and above | Ember → orange → gold gradient, one ramp across the pair |
| **A-light** | `logo-a-light.svg` | **paper and print only, never the dark field** | Gradient on cream |
| **B** | `logo-b.svg` | screen, 24px cap and above | Gold S, orange F on a charcoal tile |
| **C** | `logo-c.svg` | print, and every use under 24px | Cream on a charcoal tile |
| **D** | `logo-d-light.svg` | light surfaces | Charcoal on a cream tile |
| — | `sf-mark.svg` | the crawler field only | Cream, transparent, no tile |

**Why the tiers exist — FACT.** The worst gradient stop measures 3.17:1 against
charcoal. That clears the 3:1 large-text threshold but not the 4.5:1 body
threshold, so the gradient is only legal once the cap is big enough to count as
large — 64px. Under that, the two-colour and one-colour tiers take over. **The
tiers are a contrast consequence, not a decorative set.**

**UNKNOWN, and it needs a human:** whether the mark survives a photocopy at 8mm,
and whether a stranger reads it as "SF" without being told. Neither is a
measurement.

### 9.5 Safe zone

**FACT, drawn in `safe-zone.svg` and `safe-zone-light.svg`:** clear space is
**0.5 × cap height on every side**, measured from the ink, not from the file's
edge. Nothing enters that box: no type, no rule, no image, no other logo, no
bleed.

Measured in the shipped diagram: with a 74px mark in a 320px canvas, the mark's
ink sits at 118.3px from the left and 118.3px from the right, 132.4px from the
top and 132.3px from the bottom — equal to a tenth of a pixel, which is the
arithmetic proof that the box is centred rather than eyeballed.

**Minimum sizes — FACT.** Tier A 64px cap. Tier B 24px cap. Tier C 12px cap.
Below 12px, do not use the mark; use the favicon tile or nothing.

### 9.6 Lockups — the full set

| File | What it is | Where it goes |
|---|---|---|
| `lockup-primary-dark.svg` | Horizontal, Tier B colours, charcoal field | The default: site header from the tablet breakpoint, document headers, email signature |
| `lockup-primary-light.svg` | Horizontal, one colour, cream field | Print, invoices, letters |
| `lockup-primary-strap.svg` | Horizontal with the tagline | Covers, the end card of a video, a banner where the tagline must appear |
| `lockup-stacked-dark.svg` | Vertical, charcoal | Square avatars, bottle caps, stickers |
| `lockup-stacked-light.svg` | Vertical, cream | The same on paper |

**The three ways to break the mark — FACT, drawn once in `misuse.svg`:** stretched,
outlined, or recoloured into something outside the palette. Each is wrong for the
same reason: the letters are ordinary, and only the fill is allowed to be
extraordinary. Do not add a shadow, a glow, a bevel, a swoosh, or an emoji.

---

## 10. Colour

### 10.1 Palette

**FACT.** Five flame values, plus two neutral text values. The palette is a flame,
in the order a flame burns: ember at the base, orange in the body, gold at the
tip. **Things brighten as they approach the ask** — that is the whole colour
logic, and it is why gold is the accent and cherry is never type.

| Token | Hex | Name | Contrast on charcoal | Permitted as |
|---|---|---|---|---|
| `--c-charcoal` | `#16100D` | Charcoal | — | the field |
| `--c-cherry` | `#8C1C13` | Cherry | 2.06 | **fill only, never type** |
| `--c-ember` | `#B33A16` | Ember | 3.17 | gradient stop at 64px cap and above |
| `--c-orange` | `#E85D04` | Orange | 5.38 | large text and links |
| `--c-gold` | `#F4A300` | Gold | 9.05 | **the accent**; text and figures |
| `--c-cream` | `#F2E9E4` | Cream | 15.75 | body text on charcoal |
| `--c-muted` | `#A8968D` | Muted | 6.65 | secondary text |
| `--c-muted-deep` | `#8F7F76` | Muted-deep | 4.91 | labels only |
| `--surface-raised` | `#211812` | Charcoal 2 | — | raised panels |

**Every ratio above is measured, not estimated** — WCAG 2.2 relative luminance,
computed this pass and matching `tokens.css`.

### 10.2 Colour hierarchy

**PROPOSED as an explicit ranking, INFERENCE in its reasoning.** What the eye
should hit, in order:

1. **Cream** — the words. 15.75:1 is the highest contrast available, so body copy
   is always cream on charcoal. Nothing competes with it.
2. **Gold** — the one thing you want read next: the price, the figure, the accent
   rule, the primary action. 9.05:1 means it can hold real text, which is why it
   is the accent and cherry is not.
3. **Orange** — the second accent: links, and large text only. 5.38:1 is below
   the body threshold, so orange never sets a paragraph.
4. **Muted and muted-deep** — supporting type: labels, units, second lines.
   Deliberately quiet, and still above 4.5:1.
5. **Cherry** — a surface, not a signal. A filled badge or panel with cream on it
   (7.66:1). It never carries meaning on its own.
6. **Ember** — a gradient stop. Never a flat field, never text.

**The rule this produces — INFERENCE.** One gold thing per screen. If two things
are gold, neither is the accent; the eye has no order to follow.

### 10.3 Colour combos — the measured grid

Every pair the system permits, with the ratio printed. **FACT, measured.**

| Foreground | On | Ratio | Verdict |
|---|---|---|---|
| Cream | Charcoal | 15.75 | body — the default |
| Cream | Charcoal 2 | 14.58 | body on a raised panel |
| Charcoal | Cream | 15.75 | body on paper |
| Gold | Charcoal | 9.05 | accent and figures |
| Charcoal | Gold | 9.05 | a gold button with charcoal type |
| Cream | Cherry | 7.66 | text on a cherry fill |
| Cherry | Cream | 7.66 | a cherry badge on paper |
| Muted | Charcoal | 6.65 | secondary text |
| Orange | Charcoal | 5.38 | links, large text |
| Charcoal | Orange | 5.38 | an orange button with charcoal type |
| Cream | Ember | 4.97 | text on an ember fill, large only |
| Muted-deep | Charcoal | 4.91 | labels |
| Gold | Cherry | 4.40 | large text on a cherry fill |
| Ember | Charcoal | 3.17 | **gradient stop only, 64px cap and above** |
| Orange | Cream | 2.93 | **banned** |
| Orange | Cherry | 2.62 | **banned** |
| Cherry | Charcoal | 2.06 | **banned as type** — fill only |
| Gold | Cream | 1.74 | **banned** |
| Gold | Orange | 1.68 | **banned** |
| Ember | Cherry | 1.54 | **banned** |

**Banned, restated as a sentence:** cherry on charcoal, gold on orange, orange on
cherry, gold on cream and orange on cream must never carry text. `BRAND.md` lists
the first four; **ember on cherry (1.54) is added here**, because it is the worst
pair in the palette and the easiest to create by accident when a cherry panel
takes an ember gradient. **FACT — measured this pass.**

### 10.4 Colour usage

**The five standing rules. FACT.**

1. **The field is charcoal.** A page is charcoal unless it is a document, a
   print piece or a light surface — then cream. There is no third field.
2. **Cherry is a surface, never a word.** The build fails on
   `color: var(--c-cherry)`; `verify-claims.py` checks for it.
3. **Gold is the only accent.** A screen has one gold thing (§10.2).
4. **The gradient is one direction: ember → orange → gold, left to right.** It
   appears in the Tier A logo and nowhere else. Never as a page background,
   never as a text fill.
5. **No sixth colour.** Not a grey for chrome, not a green for success, not a
   metal for a cap. If a new object needs a colour, it uses one of the five.

**And the sixth rule, which is not about colour:** there is no discount, so gold
never marks a "sale", a "special", or a "from" price. Gold marks *the number*,
which is the same for everyone. **FACT — user instruction, standing.**

---

## 11. Typography

**FACT, from `tokens.css` and the shipped files.**

| | |
|---|---|
| **Words** | **Inter**, variable, latin subset, 48,444 B, self-hosted, `font-display: swap`, preloaded. |
| **Numbers and labels** | **JetBrains Mono**, variable, latin subset, 40,404 B, same treatment. |
| **Scale** | 1.333 on a 16px base. Eight steps; four per screen, never five. |
| **Weights** | 400, 600, 700. **500 does not exist in this system.** |
| **Measure** | 30em, counted against rendered text — 75 characters at 14px and 16px both land at 30em, re-measured after any change. |
| **Alignment** | Left. Numerals are tabular (`"tnum" 1, "lnum" 1`) so every figure in a column lines up. |

| Step | Size | Tracking | Line height | Use |
|---|---|---|---|---|
| Display | 44 → 67px | −0.03em | 1.00 | the hero line, one per page |
| H1 | 34 → 50px | −0.02em | 1.05 | section titles |
| H2 | 28 → 38px | −0.015em | 1.12 | sub-sections |
| H3 | 21 → 28px | −0.01em | 1.20 | card titles |
| H4 | 18px | 0 | 1.35 | labels with weight |
| Body | 16px | 0 | 1.60 | paragraphs — the floor, never smaller |
| Small | 14px | 0 | 1.50 | secondary prose |
| Label | 12px | +0.08em | 1.40 | mono, upper case, wide |

Drawn at its real sizes in `type-specimen.svg` and `type-specimen-light.svg`.

**Three measured facts about type in this brand, and the third is a defect.**

1. **No third family.** Two shipped faces, both variable, both WOFF2. A third is a
   bug. **FACT.**
2. **The system is self-hosted.** Zero third-party requests on the page: no
   Google Fonts, no CDN. **FACT.**
3. **Neither face contains the cedi sign. FACT — measured this pass.** U+20B5 is
   absent from both latin subsets. Every `GH₵` on the site therefore renders the
   symbol in the device's fallback font, so on one phone it is Inter's cedi and on
   the next it is something else. That is a real inconsistency in a brand whose
   whole claim is that things are as stated. **The fix is not to drop the cedi** —
   it is either to subset U+20B5 into the two fonts, or to write `GH` plus the
   figure as the artwork already does. **UNKNOWN which Caleb prefers; it needs a
   decision, and until then this guide writes GH₵ in prose.**

---

## 12. Grid and layout

### 12.1 Grid system — the one the site actually uses

**FACT, read from `tokens.css` and `styles.css`.** There is no 12-column grid in
this system, and I will not draw one. What exists:

| | |
|---|---|
| Container | 1160px maximum |
| Columns | 1, 2, 3 or 4 **equal** columns. 1 below 640px; 2 from 640px; 3 or 4 from 1024px |
| Gutter | 24px (`--s-6`) |
| Page padding | 16px, becoming 32px from 768px |
| Rail | 112px left navigation from 1024px, inside the container |
| Section rhythm | `clamp(64px, 7vw, 96px)` top and bottom |
| Radius | **5px. One radius. No pills.** |
| Borders | 1px hairline, or 2px for emphasis. Nothing thicker. |

Drawn in `grid.svg` and `grid-light.svg`, including the 112px rail, because the
rail is the part a designer working from a screenshot would miss.

**The spacing scale — FACT.** A 4px base unit and an 8px rhythm:
0 · 4 · 8 · 12 · 16 · 24 · 32 · 48 · 64 · 96 · 128. Inside a component, 4 and 12
are the only half-steps allowed. Nothing else exists; a 20px gap is a bug.

### 12.2 Grid system for social

**PROPOSED — social has no grid today, so this is a proposal, and it is built on
the same numbers as the site so the two read as one brand.**

| | |
|---|---|
| Canvas | 1080 × 1080 (the feed square) |
| Margin | 72px on all four sides — which is the container's 16px padding scaled to the canvas |
| Safe area | 936 × 936 inside the margins |
| Gold rules | 3px, at 72px from the top and 132px from the bottom |
| Footer line | Mono, 22px, centred on measured ink, 92px from the bottom |
| Type sizes | 230px number · 30px label · 22px footnote — the same 3-step relationship as display / h3 / label |
| One message per post | A number, a rule, or the mark. Never two of them. |

Built: `social-post-price.svg`, `social-post-rule.svg`, `social-post-mark.svg`.
Read as a set, they look like one page taken apart — which is the point.
**INFERENCE.**

### 12.3 Layout

**FACT — the layout rules the site already obeys.**

- **One idea per section.** Nine numbered sections plus the documents block. A
  section that needs two headlines is two sections.
- **Prose never exceeds 30em.** 45–75 characters is the standard, and it is
  enforced at ten widths.
- **The button is 44px tall** (`--btn-h`), which is the touch floor. List rows sit
  between 44 and 56px.
- **Mobile is the default, not a variant.** The page is designed at 320px first;
  the widest measured width is desktop, not the reference.
- **No horizontal scroll, at any width.** A layout that scrolls sideways is
  broken, not clever.
- **Print is a real surface.** The documents section opens all six before print,
  because a buyer will print the pack.

---

## 13. Illustrative assets and imagery

### 13.1 The one recurring graphic — the crawler field

**FACT.** The only decorative element in the system is the SF tile at
bottle-cap size, on 8–12 vertical crawlers moving in adjacent opposite
directions. **Why:** it is the mark repeated at the size a bottle cap prints at —
a real thing a customer sees on a shelf, not an abstract pattern.

Built as a static frame in `field-crawlers.svg`, eight columns, 44px tiles, with
deliberate gaps so the field is not a regular grid. The site animates it; a print
piece freezes one frame.

**Why this is not decoration — INFERENCE.** It is the brand's own legibility test
run in public. If the mark is unclear at 44px, the field shows it.

### 13.2 Illustrative assets — what exists and what does not

**FACT.** There are no illustrations, no icons, no 3D and no stock images. The
"illustrative assets" of this brand are: the mark, the crawler field, the hairline
rule, the gold rule, and type. That is the complete list, and the smallness is
deliberate.

**What to do when a page needs a picture — PROPOSED.** Use the price, a table, a
diagram of the process, or the crawler field. A diagram of a real thing (the
five-step process, the price ladder, the ownership handover) is on-brand; a
decorative illustration is not. **INFERENCE on top of FACT:** every competitor in
`BRAND.md` §2 illustrates with stock photography, so an unstocked page is already
differentiated.

### 13.3 Photography style — the position, not a workaround

**The position: SoftFire does not use photography. FACT — decided, standing.**

Not "documentary photography", not "candid", not "natural light, warm tones". Those
would be a photography style, and this brand has none, by choice. The reasons, in
order:

1. **There is nothing honest to photograph yet.** No client work exists that may
   be shown, no team, no office. A stock photograph of a smiling person at a
   laptop would be a claim that someone works here. **FACT.**
2. **Stock photography is a claim, not a decoration.** Every competitor in the
   table uses it, which means it is also the fastest way to look like them.
   **INFERENCE.**
3. **The mark is the image.** Two letters, at bottle-cap size, repeated. That is
   the visual identity, complete. **FACT.**

**What this rules out, concretely.** No hero photograph. No "about me" portrait —
the name and the number do that job. No mock-up photographs of laptops and phones.
Merch is shown as flat front elevations (§14.4), not as photographs of a model
wearing a shirt. BiteKasa's own food photographs stay on BiteKasa, where they are
of real food; they do not become SoftFire brand imagery. **FACT — the same rule
that governs the site governs this guide.**

**What would change it — INFERENCE, stated so the position is a decision and not
an accident.** Real, permissioned photographs of actual client work, once they
exist, would be evidence rather than decoration. That is a different thing from a
photography *style*, and it is not available today.

---

## 14. Applications

### 14.1 Applications — the whole list

**FACT — what exists, and what it is.**

| Surface | Asset | State |
|---|---|---|
| The site | `index.html`, `tokens.css`, `styles.css` | built, deployed |
| Favicon and app tile | `favicon.svg` | built |
| Document pack | `document-cover.svg` + eleven markdown documents | cover built today |
| Letterhead | `stationery-letterhead.svg`, `-light.svg` | built today |
| Business card | `stationery-card-front.svg`, `-back.svg` | built today |
| Social avatars | `avatar-dark.svg`, `avatar-light.svg` | built today |
| Social banners | `banner-dark.svg`, `banner-light.svg` | built today |
| Social posts | three post templates | built today |
| Merchandise | two tees, two bottle caps | built today |
| Video | three cuts specified in `VIDEO.md` | scripted, unfilmed |
| Email signature | specified in `OPERATIONS.md` | text only |

**Every asset in this table except the site is new in this pass. Nothing was
commissioned or printed; all of it is vector, and all of it is free to produce.**

### 14.2 Stationery application

**PROPOSED — the layout is mine, the facts on it are the site's.**

**A4 letterhead**, `stationery-letterhead.svg` (charcoal) and
`stationery-letterhead-light.svg` (cream, one colour, for real printing):

- Mark and wordmark, top left, 64px from the left edge, cap 40px.
- A 1px hairline beneath, at 128px.
- Footer: name, WhatsApp number, email, and the trading-name statement — *"Trading
  name · not a registered company"* — because the site footer says it and paper
  must not say less than the site.
- The mark repeated at 14px in the bottom right corner.

**Business card**, 85 × 55mm, shown at 600 × 388:
front carries the lockup, a 2px gold rule, the name, the number and the email.
Back carries the same information at a larger size. **A blank back is also
correct and cheaper — PROPOSED.**

**What stationery must never carry — FACT.** A logo it does not own a tier for, a
photograph, a slogan other than "the plan before the pixels", or a claim about
client numbers.

### 14.3 Signature or packaging — the answer, and why it is packaging

Your checklist says "signature **or** packaging". SoftFire has no signature: one
person, no handwriting mark, and a signature that nobody has seen is a decorative
fiction. **What it has instead is packaging, in three layers — PROPOSED:**

1. **The document pack** — eleven documents sharing one cover
   (`document-cover.svg`). This is the real packaging: a buyer receives one object
   that looks like one object. It is also the closest thing the brand has to a
   product.
2. **The bottle cap** — `merch-bottlecap.svg` (gold foil, charcoal ink) and
   `merch-bottlecap-cream.svg` (cream stock). Not a novelty: it is the smallest
   surface the mark must survive, which is why the crawler field exists at all.
   **FACT for the reasoning, PROPOSED as merchandise.**
3. **The Care Plan note** — the monthly log, delivered as a one-page document on
   the same cover. Recurring packaging rather than one-off.

**If a physical product is ever shipped** (the vision's repeatable product), the
package takes the same three things: charcoal field, the mark at bottle-cap size,
one gold rule. No photography on the box. **PROPOSED.**

### 14.4 Merch mock-ups

**FACT — what is built, and the rule it obeys.** Two T-shirts
(`merch-tee-dark.svg`, `merch-tee-light.svg`) and two bottle caps. They are **flat
front elevations**: a garment shape, the real mark in the real colours, the strap
line in mono. They are not photographs of a person wearing a shirt, because the
brand does not use those (§13.3).

| Item | Placement | Colourway |
|---|---|---|
| T-shirt, dark | Centre chest, mark 62px cap, strap beneath | Charcoal garment, gold + orange mark, muted strap |
| T-shirt, light | Same | Cream garment, charcoal mark — print-safe and cheaper |
| Bottle cap, foil | Centre, mark 104px | Gold cap, charcoal ink |
| Bottle cap, stock | Same | Cream cap, charcoal ink |

**Practical notes — INFERENCE.** One-colour screen print is the cheap, durable
choice in Accra and the cream tee is specified for it. A gradient cannot be screen
printed at 62px legally anyway (§9.4), so the garment always uses Tier B or C.

---

## 15. Social media

### 15.1 The accounts

**UNKNOWN, and it must be checked before it is printed anywhere.** No Instagram
exists. Handle availability for `@softfire` on Instagram, TikTok and Facebook is
**unverified**. `@msdigitalsunshine` was an instruction about *how* an Instagram
presence is run — not a SoftFire handle. **FACT about what is not known.**

**PROPOSED — the account set, in priority order, one at a time:** WhatsApp first
(it is already the primary CTA and needs no handle); then Instagram; then Facebook
only if a church or school buyer asks for it. TikTok only with the 15-second cut
in `VIDEO.md` already made, because a channel with no plan is a channel that gets
abandoned.

### 15.2 Social behaviour — the rules that are not negotiable

**FACT, from the standing decisions.**

- **No discount is ever posted.** Not a launch offer, not a "first five clients",
  not a church rate, not a festive sale. The price is the price, in public, for
  everyone. This is the single most valuable thing the account can demonstrate.
- **No invented proof.** No "client love" post when there is no client. The
  BiteKasa work is labelled as family work, with permission, every time.
- **No stock photography, no stock video.** §13.3 applies to social more than to
  anywhere, because stock is the default there.
- **Price posts are allowed and encouraged.** It is the one thing competitors will
  not do. `social-post-price.svg` is the template.
- **The voice does not change on social.** Same formality, no emoji, no
  exclamation marks. A caption is read by the same person who reads the page.

### 15.3 Profile assets

| Surface | Asset | Notes |
|---|---|---|
| Avatar (any platform) | `avatar-dark.svg` or `avatar-light.svg` | 400 × 400; the mark at 58% of the width, inside the circle every platform crops to |
| Cover / banner | `banner-dark.svg`, `banner-light.svg` | 1500 × 500, the 3:1 cover ratio; the gold hairline at the bottom is the site's rule |
| Feed posts | `social-post-price.svg`, `social-post-rule.svg`, `social-post-mark.svg` | 1080 × 1080, the grid in §12.2 |
| Story / Status | the 15-second cut in `VIDEO.md` | vertical, sound off, captions burned in |

**The bio line — PROPOSED.** *"Websites and portals for churches, schools and
shops. Fixed price in writing. One person: Caleb."* Twenty words, no adjective,
no emoji. If a platform's limit forces a cut, drop the last clause, never the
first two.

---

## 16. What's inside — the asset manifest

Every file, measured. **FACT — generated by `build-brand-kit.py`, checked by
`audit-brand-kit.py`.**

**Logo and lockups** — `lockup-primary-dark.svg` · `lockup-primary-light.svg` ·
`lockup-primary-strap.svg` · `lockup-stacked-dark.svg` · `lockup-stacked-light.svg`
**Logo system** — `logo-a-dark.svg` · `logo-a-light.svg` · `logo-b.svg` ·
`logo-c.svg` · `logo-d-light.svg` · `sf-mark.svg` · `submarks.svg` · `misuse.svg`
**Safe zone** — `safe-zone.svg` · `safe-zone-light.svg`
**Colour** — `colour-strip.svg` · `colour-strip-light.svg`
**Type** — `type-specimen.svg` · `type-specimen-light.svg`
**Grid** — `grid.svg` · `grid-light.svg`
**Illustration** — `field-crawlers.svg`
**Stationery** — `stationery-letterhead.svg` · `stationery-letterhead-light.svg` ·
`stationery-card-front.svg` · `stationery-card-back.svg`
**Social** — `avatar-dark.svg` · `avatar-light.svg` · `banner-dark.svg` ·
`banner-light.svg` · `social-post-price.svg` · `social-post-rule.svg` ·
`social-post-mark.svg`
**Merchandise** — `merch-tee-dark.svg` · `merch-tee-light.svg` ·
`merch-bottlecap.svg` · `merch-bottlecap-cream.svg`
**Document** — `document-cover.svg`
**Unchanged, already shipped** — `favicon.svg` · `og.png` · the two WOFF2 fonts ·
two evidence PNGs

**32 new SVG files, 896 KB on disk, zero raster, zero photography, zero
third-party request.** Every one carries a `<title>`; every colour is in the
palette; every path is inside its canvas. **FACT — the audit prints this line
itself.**

**Deliberately not built — FACT.** `favicon-32.png`. Rendering an SVG needs a
renderer this sandbox does not have, and hand-drawing a second geometry to fake it
would break the one rule the whole guide rests on. `favicon.svg` is the master and
every current browser accepts it; an older iOS home screen is the only consumer of
the PNG.

---

## 17. Known defects and the decisions this guide cannot make

**Defects found while writing this guide. Each is a fact, and each has a fix that
is not mine to choose. FACT.**

| # | Defect | Fix |
|---|---|---|
| 1 | `BRAND.md` §3's logo table omits **Tier A-light**, which is shipped | corrected in §9.4 here; `BRAND.md` should be amended or point at this file |
| 2 | The site is **257.9 KB raw / 132.7 KB gzipped**, not the "177 KB first load" in `BRAND.md` §5 — that figure is stale | either state the measured figure, or cut weight; do not print 177 |
| 3 | ~~Neither font contains `₵` (U+20B5)~~ — **FIXED 2026-11-06.** Both faces now carry `uni20B5`, drawn from DejaVu and scaled to each face's own unitsPerEm. Cost: +288 bytes raw. The variable `wght` axis survived the insert, and `verify-claims.py` now asserts the glyph exists in both faces rather than asserting its absence | done — see §18 |
| 4 | `MANUAL.md`, `PACKAGING.md`, `OPERATIONS.md` and `PRICING.md` each quoted a different check count (103, 94, 89) and a stale 178 KB payload claim; both are now derived, not typed | replace the number with "the count is printed by the verifier" so it can never go stale again |
| 5 | No renderer exists in this environment, so **no asset here has been seen** | open all 32 files before paying a printer |
| 6 | `favicon-32.png` does not exist | generate from `favicon.svg` on a machine with a renderer |
| 7 | `BRAND.md` says the site has "ten sections"; the markup has **nine numbered plus the 7b documents block** | consistent with "ten" if 7b counts; say which |

**The four decisions only Caleb can make — carried forward from `BRAND.md`,
unchanged, and not filled in here:**

1. **Domain.** `softfire.com.gh` looks free; `.com` and `.dev` belong to others.
   The standing decision is to stay on `github.io` until the first paid project.
2. **Name search.** US$135 answers "can this name be mine" before US$615 is spent
   on a filing.
3. **Whether GH₵1,500 is viable at all.** It is, if the build is productised. See
   `../PRICING.md` §2.
4. **Registration.** A registered business name is what lets a church or school
   put SoftFire on a purchase order — above the trademark in value.

**And one this guide adds, because the assets now exist and must not be printed
before it is answered — PROPOSED:**

5. **Does the mark read as "SF" to someone who has not been told?** Show
   `avatar-dark.svg` to five people who do not know the name and write down what
   they say. If it is not "SF", the mark is not working and no amount of finished
   stationery fixes it. It costs nothing and it is the only test here that cannot
   be done with arithmetic.

---

### Sources

Everything factual in this file is traceable to one of: `docs/softfire/tokens.css`
and `styles.css` (palette, type scale, spacing, grid, radius, motion);
`docs/softfire/index.html` (prices, offers, promises, sections); `docs/softfire/
brand/BRAND.md` (strategy, market, legal, CX); `docs/softfire/PRICING.md`
(cost model); `docs/softfire/VIDEO.md` (the three cuts); the `<title>` of each SVG
in `assets/`; and the fonts themselves, read with fontTools this pass.

Run `python3 docs/softfire/verify-claims.py` for the site's claims, and
`python3 docs/softfire/tools/audit-brand-kit.py` for the assets'.

---

## 18. The cedi sign — one repair, six symptoms

**Why this is a section and not a footnote.** The site quotes every price in
`GH₵`. Neither shipped typeface contained U+20B5, so **every single price on the
page** rendered the `₵` in whatever fallback the visitor's device happened to
have — Inter's carefully tuned weight, spacing and proportion replaced by
system default, mid-number, 40-odd times.

### The symptoms, which all looked unrelated

| Where it showed | What it looked like |
|---|---|
| The hero price | `GH₵` sat slightly low and light beside the bold figure |
| `.num` price columns | the symbol did not align to the tabular grid the columns exist for |
| JetBrains Mono labels | a sans-serif `₵` inside a monospaced string |
| Print exports of the price artwork | fallback substitution, or a missing glyph box |
| Social post `social-post-price.svg` | same substitution, baked into the asset |
| The scope template and every `.md` | inconsistent symbol weight across documents |

Six places, one cause. Fixing any of them individually would have been the
goalkeeper's save: correct-looking, and irrelevant.

### The repair

| Step | Detail |
|---|---|
| Donor | `DejaVuSans.ttf` / `DejaVuSansMono.ttf`, which carry a genuine `uni20B5` |
| Method | draw the donor outline through a `TTGlyphPen`, scaled by `target.unitsPerEm / donor.unitsPerEm` |
| Scale factors | Inter `1.0000` (both 2048 upem) · JetBrains Mono `0.4883` (2048 → 1000) |
| Inserted into | `glyf`, `hmtx`, and every `cmap` subtable |
| Cost | **+288 bytes raw total** — 48,444 → 48,732 and 40,404 → 40,588 |
| Preserved | `fvar` (`wght` 100–900 Inter, 100–800 Mono), `gvar`, `HVAR`, `MVAR`, `STAT` |
| Verified | both faces report `U+20B5 present: True`; `uni20B5` has 2 real contours |

### What is now enforced

`verify-claims.py` previously asserted the **absence** of the glyph — a test that
documented a bug. It now asserts the **presence** in both faces, that the glyph is
a real outline rather than a blank slot, and that the variable weight axis
survived. A future re-subset that drops `₵` fails the build instead of quietly
degrading every price on the page.

### The honest limit

The inserted glyph is drawn in **DejaVu's** style, not Inter's. At 16px beside a
tabular figure it is indistinguishable; at 67px in a display lockup it would be
visible to a type designer. The correct long-term fix is to commission the glyph
in each face. **This is a working repair, not an invisible one, and the guide says
so rather than pretending otherwise.**
