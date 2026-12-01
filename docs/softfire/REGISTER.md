# REGISTER — what is established, documented, verified, assumed, or missing

> **The framework's own test:** *"This prevents us from confusing a written business
> plan with an operating business."*
>
> That is the hardest discipline in the whole exercise, because 80 files of
> excellent documentation *feel* like a business. This register is the antidote:
> every claim in the folder sorted into one of eight buckets, with the bucket
> defined tightly enough to be argued with.

---

## The eight buckets

| Bucket | Definition | Test |
|---|---|---|
| **ESTABLISHED** | it exists and operates in the real world, today | could a stranger observe it? |
| **VERIFIED** | a test or measurement proves it, on every build | does something fail when it breaks? |
| **DOCUMENTED** | written down, never exercised in a real transaction | has it happened once? |
| **ASSUMED** | a number or belief with no evidence behind it | where did this figure come from? |
| **NEEDS RESEARCH** | answerable by looking it up | can I find it in an hour? |
| **NEEDS DECISION** | answerable only by the owner | is this a judgement call? |
| **BLOCKED** | cannot proceed until something upstream resolves | what must happen first? |
| **NOT ESTABLISHED** | does not exist in any form | is there a file? |

---

## ESTABLISHED — exists in the world today

| Item | Evidence |
|---|---|
| A brand | 18-section guide, 32 audited SVG assets, a locked palette and type system |
| A website | 257.9 KiB, 190 passing checks, deployable |
| A pricing position | 8 offers, published, never discounted |
| A delivery protocol | 11 stages, a gate on each |
| A quality system | three scripts that fail the build |
| A GitHub repository | versioned, public, with a branch history |

**Six items.** That is a real achievement of design work, and it is also the
complete list.

---

## VERIFIED — a test proves it

| Claim | The test |
|---|---|
| No unsourced claim on the page | `verify-claims.py`, 190 checks, fails the build |
| One accent colour, one radius | `check-design-system.py`, 9 checks |
| 32 brand assets are inside their canvas, titled, palette-clean | `audit-brand-kit.py` |
| Both fonts carry the cedi sign `₵` | `verify-claims.py`, glyph presence per face |
| The payload figure in 5 documents matches the build | `sync-payload.py`, fails on drift |
| The page is 257.9 KiB raw / 132.7 KiB gzip | measured on every run |

---

## DOCUMENTED — written, never exercised

Everything below has never happened once.

| Item | Where |
|---|---|
| The quote being sent within 48 hours | `SCOPE-TEMPLATE.md` — **never sent** |
| The 11-stage protocol | `OPERATIONS.md` §6 — **never run on a paying job** |
| The go-to-market sequence | `GO-TO-MARKET.md` — **step 2 not started** |
| The day-90 testimonial ask | `ADVOCACY.md` — **no client to ask** |
| The Care Plan | designed, priced, **nobody on it** |
| The handover check | 2FA, transfer lock — **never executed** |
| The channel decision | one channel, WhatsApp — **no channel activity yet** |

**Seven items, all confident, all untested.** A document that has never been
executed is a hypothesis with good formatting.

---

## ASSUMED — no evidence behind the number

| Assumption | Where it is printed | The problem |
|---|---|---|
| **20 build-hours/week, 2.9 builds/month** | `GROWTH.md` line 21 | printed as FACT; it is a model, and **you have told me the business has not started** |
| **30 hours per first build** | `GROWTH.md` §1 | refinement of the line above; no build has been timed |
| **22 hours per mature build** | `GROWTH.md` §1 | pure inference about a second job that has not happened |
| **GH₵1,500 is the right price** | everywhere | never tested against a single buyer. It is a *position*, not a validated price |
| **Four audiences will buy** | `#who` | the owner's observation, not interviews. The brand guide says so |
| **Three tiers is the right number** | `PACKAGING.md` | supported by external packaging research, not by SoftFire's own data |

**Six assumptions.** Five of them are load-bearing: the entire financial model
rests on the first three.

---

## NEEDS RESEARCH — answerable, not yet answered

| Question | Effort |
|---|---|
| Current ORC fee schedule, and whether Form A has changed | 1 hour |
| DPC registration portal, current form and fee tier | 1 hour |
| Whether a sole proprietor needs a business bank account in practice | 1 hour |
| GRA: the VAT threshold conflict (GH₵750,000 vs GH₵200,000) | 1 hour, direct to GRA |
| What five local competitors actually charge *and deliver* | 2 days of looking |
| Whether `.com.gh` or `.com` for a Ghanaian client | 1 hour — `PRICING.md` already shows `.com.gh` can be loss-making |

---

## NEEDS DECISION — only you can answer

| # | Decision | Blocks |
|---|---|---|
| 1 | **How many hours a week can you give SoftFire?** | every financial figure in the folder |
| 2 | Sole proprietorship (GH₵130, unlimited liability) or company (GH₵585, two directors, an auditor)? | invoicing, contracting, banking |
| 3 | Are you willing to carry personal liability for a build that goes wrong? | decision 2 |
| 4 | Which of the nine roles is allowed to fail first when they conflict? | §4 of `BUSINESS-BLUEPRINT.md` |
| 5 | Is GH₵1,500 tested against a real buyer, or is it a position you are keeping regardless? | the entire pricing strategy |
| 6 | Will you register with the DPC before the first client? (GH₵156) | legal data processing |
| 7 | Do you accept that a photograph of you is required for credibility? | the one brand gap worth closing |

---

## BLOCKED — waiting on the above

| Blocked | Waiting on |
|---|---|
| Financial plan, break-even, cash flow | decision 1 + the cost base |
| Business plan with projections | decision 1, decision 5 |
| CRM design | a first customer |
| Scalability strategy | a first sale |
| Growth plan | validation |
| Sustainability plan | revenue |
| Risk register with owners | decision 4 |

---

## NOT ESTABLISHED — no file, no record, nothing

| Item | Note |
|---|---|
| **Registered entity** | no business name, no company |
| **Bank account** | none evidenced; the framework requires separation of personal and business money |
| **Bookkeeping** | no records |
| **Fixed cost base** | internet, data, power, equipment — none recorded |
| **Any customer** | zero |
| **Any revenue** | zero |
| **Any enquiry** | zero |
| **Market research** | competitor names and prices only |
| **Customer validation** | none |
| **Risk register** | risks named in prose, never registered |
| **Performance dashboard** | no analytics by decision; no manual substitute |
| **Continuity plan** | what happens if you are ill for a month — unaddressed |
| **Client photography** | none |

**Thirteen items.** This is the list that matters, because it is the difference
between the business you have designed and the business you have.

---

## The one-line summary

> **Six things established. Six things verified. Seven things documented but never
> done. Six assumptions, five of them load-bearing. Thirteen things absent.**

A business with a better design system than sales record is a portfolio, not yet a
business. That is not a criticism — a portfolio is a legitimate first stage, and it
is the stage you are in. The danger is believing it is the next one.
