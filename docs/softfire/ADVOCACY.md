# ADVOCACY — how a real testimonial gets collected, and why the page has none

> **The tension this file resolves.** The Brand Map lists **Engagement → Community
> Support, Reviews, Advocacy, Loyalty Programmes** under Expression. The site
> currently states, in structured data and in prose, that **no review exists**.
> Both are correct. The site is honest *and* the business has no review system.
>
> The fix is not to add testimonials. It is to build the system that would produce
> one, and to keep the claim true until it does.

---

## The rule that cannot be traded

> **No testimonial goes on the page until it is a real sentence from a real named
> person, quoted verbatim, with their written permission.**

Corollaries, each enforced somewhere:

| Rule | Enforced by |
|---|---|
| No invented review, rating or award | `verify-claims.py` fails on `aggregateRating` or `"review"` in structured data |
| No "featured in" without a link | there is no such section, and adding one without a source fails the claim check |
| No logo wall of clients who did not agree | the case study requires written permission (`GROWTH.md` §2.1) |
| No paraphrase presented as a quote | this file, and the collection script below |

**A testimonial is the one asset that cannot be produced by working harder.** It
must be earned, and then asked for.

---

## When to ask — the three moments that work

`GROWTH.md` already says *"ask at month 3, not month 1"* for the plan. A
testimonial has its own three moments, and asking at the wrong one is why most
studios have none.

| Moment | When | The question | Why here |
|---|---|---|---|
| **The handover** | day 17, on the call | *"Is there anything on the site that is not what you expected?"* | **not** a testimonial request — it is the last chance to fix a defect before they tell someone else |
| **The first real use** | ~day 30 | *"Has anyone found you through it yet?"* | the moment the thing has done its job, and they are pleased |
| **The plan conversation** | day 90 | *"Would you say that in a sentence I could put on the site?"* | they have lived with it for three months; they can be specific |

**The order matters.** Asking at handover produces politeness ("it's lovely,
thank you"). Asking at day 90 produces a fact ("I stopped answering 'how much' on
WhatsApp, which used to be six times a day").

---

## How to ask — the script, which is the actual deliverable

Send this as written. It is short because long requests get ignored.

> Hi [name] — the site has been live three months now, so I wanted to ask one
> thing.
>
> If it has been useful, would you be willing to say so in a sentence or two? It
> would go on the SoftFire page, with your name and your business, and I will send
> you exactly what I plan to publish before it goes up. If you would rather it were
> anonymous, or would rather not at all, that is completely fine — it changes
> nothing about our arrangement.
>
> No rush. Thank you either way.

**Why each part is there:**

- **"three months"** — names the reason for asking now.
- **"a sentence or two"** — a bounded ask. "A testimonial" is a task; a sentence is a reply.
- **"I will send you exactly what I plan to publish"** — consent is to the final
  text, not to a vague intention.
- **"anonymous, or not at all"** — the opt-out is real, and offered before they ask.
- **"changes nothing about our arrangement"** — because a client may fear that
  refusing a testimonial affects their care plan. It must not, and saying so is
  cheaper than proving it.

---

## What a usable testimonial looks like

Weak, and common:

> "Great service, highly recommended!" — A happy client

Strong, and rare:

> "I used to answer 'how much?' six times a day on WhatsApp. Now I send one link."
> — Akosua M., Kenkey shop, Accra

The difference is not enthusiasm. It is **a before, an after, and a number**.

| Test | Question |
|---|---|
| Specific | does it name something that changed? |
| Verbatim | are these their words, unedited except for length? |
| Attributable | is there a name and a role the reader can believe? |
| Permissioned | did they approve this exact text? |
| Modest | does it claim only what the site actually did? |

**If a quote fails any of the five, it does not go on the page.** A weak
testimonial is worse than none: it tells the reader this business has one customer
and no standards.

---

## Where it goes when it exists

Not a carousel. Not a rotating widget. One sentence, one name, placed in `#work`
beside the thing it describes.

**And when the third one exists**, the structured data may carry a rating — because
at that point the rating is real. `verify-claims.py` will need its guard relaxed,
in the same commit, with the three quotes cited. That is the correct order:
**evidence first, then the claim.**

---

## The loyalty mechanism the Brand Map asks for

**Engagement → Loyalty Programmes.** SoftFire already has one and does not call it
that: the **Care Plan**, free for the first three months, then GH₵200–400/mo, and
*"nothing renews without asking you."*

That is a loyalty programme with no points and no tiers, which is correct for a
business with 2.9 builds a month of capacity. A points scheme would cost more to
run than the retention it buys.

**What is missing is not the programme. It is the inventory of who is in it** —
a list, in a notebook, of every client, their Day-90 date, and whether they were
asked for a sentence. One page.

---

## What this file refuses

- **Incentivised reviews.** A testimonial bought with a discount is a paid advert
  wearing a customer's name. It also breaks the no-discount decision.
- **Public review platforms.** Google and Facebook reviews invite a rating before
  there is a product, and one bad rating from someone who was never a client is
  unrecoverable for a one-person studio.
- **A "trusted by" wall.** Three logos do not make a business trustworthy; they
  make it look like it has three clients.

The mechanism above is slower than all three, and it is the only one that keeps
the page's central claim true.
