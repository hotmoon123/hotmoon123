# BUSINESS BLUEPRINT — SoftFire

**The master document.** Every deliverable the framework names, with its real
status. Written 2026-11-06.

> **How to read the status column.** The framework asks for deliverables to have
> "an owner, purpose, scope, approval status, version, review date and supporting
> evidence". A document that cannot supply evidence is not marked DONE — it is
> marked **NOT ESTABLISHED**. That is the line you asked me to hold.
>
> | Status | Means |
> |---|---|
> | **VERIFIED** | exists, and a test or a measurement proves it |
> | **DOCUMENTED** | written down, not yet exercised in a real transaction |
> | **NOT ESTABLISHED** | does not exist. No file, no record, no evidence |
> | **BLOCKED** | cannot be written without a decision or a fact only you hold |

---

## 0. Where this business actually is

**You said: "I have not started anything yet, just setting the brand."**

That is the single most important fact in this document, and it re-orders
everything. The framework's lifecycle is:

> Establish → Design → Validate → Build → Launch → Operate → Stabilize → Grow → Scale → Sustain

**SoftFire is at the end of *Establish* and the start of *Design*.** It has one
client-facing artefact (a website, not yet deployed) and 80 files of internal
documentation. It has **no registered entity, no paying client, no revenue, no
recorded costs, and no proof anyone wants this at GH₵1,500.**

Every later stage in the framework — Operate, Stabilize, Grow, Scale, Sustain — is
a plan for a business that does not yet exist. Those sections are marked
**BLOCKED**, and the blocker is named. Writing them now would be the exact
confusion the framework warns against: mistaking a written plan for an operating
business.

---

## 1. The one decision that blocks everything else

> **`GROWTH.md` line 21 asserts 20 build-hours a week and 2.9 builds a month. You
> have just told me the business has not started.**

That number is a **capacity model for someone working on SoftFire half-time**. It
is printed as if measured. If you are employed and studying, the real number is
unknown, and I cannot derive it from a repository.

| | |
|---|---|
| **Owner** | Caleb Bentum |
| **Blocks** | Financial plan, break-even, pricing floor, growth plan, all of §5–§9 |
| **The question** | How many hours a week can you actually give SoftFire, in a normal week, for the next six months? |
| **Why it cannot be guessed** | Every revenue figure, every stage exit test, and the entire `GROWTH.md` ceiling calculation rest on it |

**Until this is answered, every financial statement in this folder is arithmetic on
an assumption.** That is not a criticism of the documents — they say so — but it
is the fact that should stop the next piece of work.

---

## 2. The 24 deliverables

Owner and evidence for each. `docs/softfire/` is abbreviated `sf/`.

| # | Deliverable | Status | Where | Evidence |
|---|---|---|---|---|
| 1 | Business master strategy | **DOCUMENTED** | `sf/GROWTH.md` §2, `sf/BRAND-GUIDE.md` §1 | strategy stated; never tested against a buyer |
| 2 | Business plan | **NOT ESTABLISHED** | — | no document; and a plan for a pre-revenue business is speculation |
| 3 | Business model & value proposition | **DOCUMENTED** | `sf/PRICING.md`, `sf/PACKAGING.md` | three tiers, costed per job; no market test |
| 4 | Market research report | **NOT ESTABLISHED** | — | `sf/CARD.md` names five competitors with prices; not research |
| 5 | Customer research & validation | **NOT ESTABLISHED** | — | **zero interviews. Zero enquiries. Zero validations** |
| 6 | Brand strategy & guideline | **VERIFIED** | `sf/brand/BRAND-GUIDE.md` (18 sections) + 32 audited SVG assets | the strongest artefact in the business |
| 7 | Product & service catalogue | **VERIFIED** | the offer table, 8 offers with prices | printed on the page and in JSON-LD |
| 8 | Organisational structure & responsibility matrix | **DOCUMENTED** | `sf/OPERATIONS.md` §3 | 9 functional roles, 1 person; **see §4** |
| 9 | Business operations manual | **VERIFIED** | `sf/OPERATIONS.md`, `sf/MANUAL.md` | an 11-stage protocol with a gate per stage |
| 10 | Financial management framework | **NOT ESTABLISHED** | — | **no cost base, no break-even, no accounts.** See §5 |
| 11 | Marketing strategy & plan | **DOCUMENTED** | `sf/GO-TO-MARKET.md`, `sf/KEY-MESSAGES.md` | five steps with exit tests; none executed |
| 12 | Sales strategy & procedures | **DOCUMENTED** | `sf/SCOPE-TEMPLATE.md`, `sf/GO-TO-MARKET.md` | the quote is a real artefact; never sent |
| 13 | CRM framework | **NOT ESTABLISHED** | — | no client exists to manage |
| 14 | SOPs | **VERIFIED** | `sf/OPERATIONS.md` §6, `sf/MANUAL.md` | 11 stages, each with a stopping gate |
| 15 | Policies, rules & regulations register | **DOCUMENTED** | `sf/LAW-GOVERNANCE.md`, `sf/KEY-MESSAGES.md` | the banned-word list is a real rule; policies are not formalised or signed |
| 16 | Legal & compliance register | **DOCUMENTED — partially VERIFIED** | `sf/LAW-GOVERNANCE.md` | statutes cited accurately; **registration UNMET** |
| 17 | Risk management framework | **NOT ESTABLISHED** | — | risks are named in several files; no register, no owners, no review |
| 18 | Technology & information systems architecture | **VERIFIED** | `sf/SECURITY-HOSTING.md`, the site itself | static, no database, no server, GitHub Pages |
| 19 | Security management framework | **DOCUMENTED** | `sf/SECURITY-HOSTING.md` | 2FA and transfer lock at handover; never executed |
| 20 | Quality management framework | **VERIFIED** | `verify-claims.py` (190 checks), `check-design-system.py` (9), `audit-brand-kit.py` (32) | **this is genuinely rare and genuinely working** |
| 21 | Performance measurement dashboard | **NOT ESTABLISHED** | — | no analytics by decision; no manual dashboard exists |
| 22 | Project & implementation plans | **DOCUMENTED** | `sf/GROWTH.md` §7 (30 days), `sf/GO-TO-MARKET.md` | dated; not started |
| 23 | Business continuity & maintenance plans | **PARTIAL** | `sf/MAINTENANCE.md`, `sf/SECURITY-HOSTING.md` | backups documented; no continuity plan for the person being ill |
| 24 | Growth, scaling & sustainability strategy | **DOCUMENTED, DOWNSTREAM** | `sf/GROWTH.md` §3, §5 | logically sound; **depends entirely on decision §1** |

**Count: 7 verified · 11 documented · 6 not established.**

The six that do not exist are not oversights. They are all things that require a
customer, a cost, or a transaction — and there has been none.

---

## 3. The 22 evaluation areas

From the framework's Part 2. Status per area, with the honest note.

| Area | Status | Note |
|---|---|---|
| Foundation — purpose, vision, mission, values | **VERIFIED** | six values, each with the file that enforces it |
| Strategy — goals, positioning, direction | **DOCUMENTED** | positioning is INFERENCE, and labelled so |
| Business structure — ownership, roles | **BLOCKED** | **the entity does not exist.** See §6 |
| System thinking — inputs, processes, outputs, feedback | **PARTIAL** | the delivery system is modelled; the sales system is not |
| System analysis — requirements, constraints | **PARTIAL** | `GROWTH.md` §1 analyses constraint and ceiling |
| System design — workflows, controls | **VERIFIED** | the 11-stage protocol with gates |
| Brand | **VERIFIED** | 18-section guide, 32 audited assets |
| Product — quality, usability, readiness | **VERIFIED** | the site passes 190 claim checks and 9 design checks |
| Sales — acquisition, conversion, retention | **DOCUMENTED** | the process is written; **no sale has occurred** |
| Marketing — research, segmentation, campaigns | **PARTIAL** | campaigns and channel decided; research absent |
| Finance — budgeting, cash flow, accounting, pricing | **GAP** | pricing is excellent; **accounting does not exist** |
| Operations — SOPs, workflow, QA | **VERIFIED** | with gates |
| Human resources | **N/A today** | one person, no employment. Becomes real at Lever 3 (hire), which `GROWTH.md` §3 already calls wrong for now |
| Governance — laws, policies, accountability | **PARTIAL** | statutes cited accurately; **no policies signed, no entity** |
| Security — digital, financial, operational | **DOCUMENTED** | strong for a static site; no financial controls to speak of |
| Engineering — requirements, architecture, testing, deployment | **VERIFIED** | the strongest capability in the business |
| Performance — efficiency, speed, reliability | **VERIFIED, MEASURED** | 257.6 KiB / 132.6 KiB gzip, 190 checks on every build |
| Scalability — capacity, automation, delegation | **BLOCKED** | scaling a business with zero clients is arithmetic, not strategy |
| Management — planning, organising, controlling | **PARTIAL** | the framework exists in `OPERATIONS.md` §1–5; never exercised |
| Maintenance — preventive, corrective, improvement | **DOCUMENTED** | the Care Plan is designed, unsold; nobody is on it |
| Sustainability — financial, operational | **BLOCKED** | depends on §1 and §5 |
| Growth — expansion, revenue, partnerships | **BLOCKED** | downstream of a first sale |

---

## 4. Structural honesty: nine roles, one person

`OPERATIONS.md` §3 lists nine functional roles. **There is one person.** The
document is right to name all nine — the framework says "these are
responsibilities, not eight employees" — but the consequence must be written down:

**With one person, the binding constraint is not money or demand. It is attention.**
A single operator cannot simultaneously sell, build, support, keep books, and
study. When two responsibilities conflict, the one with a deadline wins, and the
one with a deadline is always delivery — which means **sales and books are what get
dropped.**

That is a structural risk, not a discipline problem, and no document fixes it.
Only a decision about which one is allowed to fail does.

---

## 5. Finance — the largest genuine gap

The framework is blunt: *"A business can have customers and still fail because it
does not manage money properly."* SoftFire has no money management at all.

### What exists

| Item | Status |
|---|---|
| Price per offer | **VERIFIED** — 8 offers, printed, JSON-LD, verifier-checked |
| Cost of goods per job | **DOCUMENTED** — `PRICING.md` §"Cost of goods on a ₵1,500 job": domain −GH₵146, MoMo fee −GH₵15, leaving **GH₵1,339** before labour |
| Capacity ceiling | **ASSUMPTION, printed as fact** — see §1 |

### What does not exist

| Missing | Why it matters |
|---|---|
| **Fixed monthly costs** | There is no recorded cost for internet, data, electricity, airtime, equipment, or workspace. Break-even is uncomputable |
| **Separate business account** | The framework calls this out explicitly. No evidence one exists |
| **Bookkeeping** | No records exist. No sale has occurred, so none *could* exist yet |
| **Tax registration** | See §6 |

### The break-even, stated as a formula rather than a number

```
Break-even builds per month  =  fixed monthly costs ÷ (GH₵1,339 − your hourly cost)
```

With fixed costs unknown, the denominator is known and the numerator is not.
**I will not invent the numerator.** Fill it in once, and this becomes a real
number.

---

## 6. Legal position — sourced, dated, and one of it is uncomfortable

Every claim below is from a 2026 source, cited. Where sources conflict, both are
given rather than one chosen.

### 6.1 The entity does not exist, and that is fine for now

**FACT.** A **business name (sole proprietorship)** is registered with the Office of
the Registrar of Companies under **Act 151** using **Form A**, at **GH₵130**, and
renewed annually at **GH₵70**. One person, unlimited personal liability. [1](https://3news.com/business/startups/register-startup-ghana-orc-business-name-company-costs) [2](https://justregisterit.com/how-to-register-a-business-in-ghana)

**FACT.** A **company limited by shares** under **Act 992** costs **GH₵585** plus
**1% capital duty** on stated capital, and requires **at least two directors**, a
qualified company secretary, and an ICAG-licensed auditor. [1](https://3news.com/business/startups/register-startup-ghana-orc-business-name-company-costs)

**INFERENCE — and the important one.** For a one-person studio with no investors,
the company structure is **premature and expensive**: it requires a second director
and a licensed auditor before the first client. The sole proprietorship at GH₵130
fits the business as it is. Revisit only when a client requires a company to
contract with, or when liability exceeds what you are willing to carry personally.

**But.** Sole proprietorship means **unlimited personal liability**. If a build
goes wrong and a client sues, your personal assets are exposed. That is a decision
about risk appetite, not a formality, and it is yours.

### 6.2 Data protection — this one is genuinely urgent, and cheap

**FACT.** Under **Act 843**, a controller processing personal data **must register
with the Data Protection Commission** before processing, renewed every two years
(s.50). Processing without registration is an offence: fine up to 250 penalty
units, up to two years, or both. [3](https://3news.com/business/startups/data-protection-rules-ghana-startups-act-843)

**FACT.** The **small controller tier costs GH₵156** per registration — for annual
turnover of GH₵90,000 or below and up to 50 staff or customers. [3](https://3news.com/business/startups/data-protection-rules-ghana-startups-act-843)

**FACT.** The Act sets **no size threshold**. A site with a contact form is caught.
The DPC's position is that all controllers register. [4](https://phoot.io/website-compliance-ghana-data-protection-act/)

**INFERENCE — the sharpest finding in this blueprint.** SoftFire's own website says
it collects nothing and ships no analytics. **But SoftFire the business holds
client names, phone numbers and WhatsApp threads.** Registration is therefore
required for the *business*, not the *website* — and at **GH₵156** it is the
cheapest legal step available. It should happen before the first client, not after.

### 6.3 Tax — and a conflict I will not paper over

**FACT.** Under the **VAT Act, 2025 (Act 1151)**, the mandatory VAT registration
threshold rose to **GH₵750,000** annual turnover, with a unified **20%** standard
rate and the flat-rate scheme abolished. [5](https://www.ghanabusinessnews.com/2026/01/26/higher-vat-threshold-to-ease-burden-on-small-businesses-gra/) [6](https://www.ensafrica.com/news/detail/11022/ghana-national-budget-2026-key-fiscal-policy-)

**CONFLICT — reported, not resolved.** One 2026 source still states a **GH₵200,000**
threshold and a 15% rate. [7](https://www.jbklutse.com/vat-ghana-smes/) Another
states **GH₵90,000/200,000** figures for other reliefs. The newer and more
authoritative sources (GRA via Ghana Business News, ENS Africa) say **GH₵750,000**.
**Verify directly with GRA before relying on any of them.**

**PRACTICAL EFFECT.** At GH₵1,500 a build, reaching GH₵750,000 would require 500
builds a year. **SoftFire is nowhere near VAT registration and will not be for
years.** This is not a near-term obligation — but the *record-keeping* that would
prove the threshold is (Act 915) starts from the first cedi.

### 6.4 Copyright — already handled correctly

**FACT.** **Act 690 s.7** vests copyright in commissioned work in the
**commissioner** — the client — absent a contract. Assignment must be **in writing
and signed** (s.9(4)); moral rights stay with the author. `SCOPE-TEMPLATE.md` §6
already states this correctly. **This is one of the few legal points in the
business that is both understood and written into a client-facing document.**

---

## 7. What this blueprint will not do

Holding the line strictly means naming what has *not* been produced, and why.

| Not produced | Why |
|---|---|
| A business plan with revenue projections | every projection depends on the unresolved hours question (§1), and no revenue has ever occurred |
| Market sizing for Ghana | no reliable source found; inventing a TAM figure is the standard failure of business plans |
| Customer validation | requires talking to twelve people; cannot be done from a repository |
| CRM design | there are no customers to manage |
| A risk register with owners | one person owns every risk; the register would have nine rows and one name |
| A growth plan beyond `GROWTH.md` | downstream of a first sale |
| Certification claims (ISO 27001, 9001) | none held, and the framework explicitly warns that using a framework ≠ certified |

---

## 8. The shortest honest path forward

Not 24 documents. Five actions, in order, each unblocking the next.

| # | Action | Cost | Unblocks |
|---|---|---|---|
| 1 | **Decide the hours question (§1)** | a decision | every financial figure in the folder |
| 2 | **Register the business name** (Form A, GH₵130) | GH₵130 | invoicing, a bank account, being contracted with |
| 3 | **Register with the DPC** (GH₵156) | GH₵156 | legal processing of client data — **before** client one |
| 4 | **Talk to twelve named organisations** (`GO-TO-MARKET.md` step 2) | GH₵0 | validation, or the discovery that the offer is wrong |
| 5 | **Record the first real hour count** | GH₵0 | replaces the assumed 30-hour build with a measured one |

**Total cash: GH₵286.** Total documents required: zero. Actions 1, 4 and 5 produce
the facts that 18 of the 24 deliverables are currently blocked on.

---

## 9. Sources

| # | Source | Used for |
|---|---|---|
| 1 | [3news — Registering a startup in Ghana at the ORC](https://3news.com/business/startups/register-startup-ghana-orc-business-name-company-costs) | Form A, GH₵130, GH₵585, 1% capital duty, two directors |
| 2 | [JustRegisterIt — How to register a business in Ghana (2026)](https://justregisterit.com/how-to-register-a-business-in-ghana) | ORC fee schedule, GH₵70 renewal |
| 3 | [3news — Data protection rules every Ghanaian startup must follow](https://3news.com/business/startups/data-protection-rules-ghana-startups-act-843) | Act 843 ss.27/46/50/53, GH₵156 small tier, penalties |
| 4 | [Phoot — Website compliance with Ghana's Data Protection Act](https://phoot.io/website-compliance-ghana-data-protection-act/) | no size threshold; contact form triggers registration |
| 5 | [Ghana Business News — Higher VAT threshold (Jan 2026)](https://www.ghanabusinessnews.com/2026/01/26/higher-vat-threshold-to-ease-burden-on-small-businesses-gra/) | GH₵750,000 threshold, GRA source |
| 6 | [ENS Africa — Ghana National Budget 2026](https://www.ensafrica.com/news/detail/11022/ghana-national-budget-2026-key-fiscal-policy-) | VAT reform, 20% effective rate |
| 7 | [JB Klutse — VAT in Ghana for small businesses](https://www.jbklutse.com/vat-ghana-smes/) | **conflicting** GH₵200,000 / 15% figures |

**All fees and thresholds verified against 2026 sources on 2026-11-06. They change.
Re-check before paying anything.**
