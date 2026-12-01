# PRESS KIT — the facts a journalist can quote without checking twice

> **Why this exists.** The Brand Map lists **Press → Press Releases, Media Kit,
> Interviews, PR Outreach, Editorial Coverage** under Expression. None of it
> existed. A press kit is the cheapest of the six missing items: it needs no
> traffic, no budget and no audience. It is writing down what is already true.
>
> **The rule this file obeys.** Every number below appears on the site or in a
> document that `verify-claims.py` enforces. If a claim could not survive that
> check, it is not in this kit. A journalist who checks will find the same figure
> in the same words.

---

## The one-paragraph version

**SoftFire** is a one-person web studio in Accra, Ghana, run by **Caleb Bentum**.
It builds websites, portals and brand systems for churches, schools, shops and
small businesses — priced at a **fixed GH₵1,500 for a five-section website**, live
in **2–4 days**, with a **written quote in 48 hours** and every account handed over
in the client's name. There is no team, no retainer required, and no discount at
any stage.

## The 50-word version

> SoftFire builds websites for churches, schools, shops and small businesses in
> Ghana. One developer, Caleb Bentum, publishes the price before the work starts:
> GH₵1,500 for a five-section site, live in 2–4 days, with a written quote in
> 48 hours. Every domain, hosting account and line of code is handed over in the
> client's name.

---

## The facts, and where each one is proved

| Fact | The proof |
|---|---|
| Founded and run by **Caleb Bentum**, one person | `index.html` §About; no "team" claim anywhere in the repository |
| Based in **Accra**, serving **Ghana** | structured data, `areaServed: Ghana` |
| **GH₵1,500** for a five-section website | the offer table, and the JSON-LD `makesOffer` |
| Live in **2–4 days** | the offer table |
| **Written quote within 48 hours**, no deposit to see it | the hero, and `SCOPE-TEMPLATE.md` |
| **Every account in the client's name** on handover | the hero, and `SCOPE-TEMPLATE.md` §6 |
| **Never discounts** — adds scope instead | `GROWTH.md` §2.1, DECIDED |
| Site is **257.9 KiB raw / 132.7 KiB gzip**, no analytics, no cookies | measured by `verify-claims.py` on every build |
| **Act 690 s.7** — copyright in commissioned work vests in the client | `LAW-GOVERNANCE.md`, `SCOPE-TEMPLATE.md` §6 |

**What is *not* in this kit, deliberately:** no client names, no testimonials, no
"featured in", no awards, no user numbers, no growth percentages. None of those
exist yet, and a press kit that invents them is the one thing this business would
never recover from.

---

## The story angles that are actually true

A journalist does not want a description; they want a reason the thing is
interesting. These are the three that survive checking.

**1. The price is published, and it does not move.**
Most studios in the market advertise "from…". SoftFire publishes one number and a
decision never to discount it — the stated alternative is to *add scope at the same
price*. That is a pricing position, not a promotion, and it is written down in
`GROWTH.md` §2.1 as a decision with no exceptions.

**2. The handover is the product.**
The domain, the hosting, the source and the accounts are in the client's name on
day one. In a market where an agency commonly holds the domain as leverage, giving
it away is the differentiator. It is also a legal point: **Act 690 s.7** vests
copyright in the commissioner of a work, so a studio that withholds the keys is
relying on a contract term, not on the law's default.

**3. The site ships without tracking, and says so.**
No analytics script, no cookie, no consent banner needed because there is nothing
to consent to. Adding analytics later would require a published change and a
consent gate *in the same commit* — the site's own words. For a small business in
a market where most sites carry an untested GA4 tag, "we deliberately installed
nothing" is a real editorial angle.

---

## Quote-ready sentences

Short, attributable, and each one traceable to a document in this repository.

> "The quote is one page, in writing, within 48 hours. No deposit to see it, and no
> call you have to book."

> "I will not discount. If the work needs to be worth more, I add scope at the same
> price rather than cutting the price for the same scope."

> "Every domain, hosting account and line of code goes over in your name. You are
> not renting your own website from me."

> "A small organisation should be able to buy software the way it buys anything
> else: knowing the price, the date, and what happens if it goes wrong."

> "There is no analytics on this site. Not because I forgot — because nobody has
> asked to be tracked, and a banner is not a substitute for not collecting."

---

## Assets available on request

| Asset | Format | Notes |
|---|---|---|
| Logo, light and dark | SVG | `logo-a-dark.svg`, `logo-a-light.svg` |
| Wordmark lockups | SVG | primary, stacked, strapline |
| Portrait | — | **does not exist.** No stock photograph will be substituted |
| Product screenshots | — | **none captured.** No renderer in the build environment; this is stated rather than faked |
| Brand guidelines | Markdown, 18 sections | `brand/BRAND-GUIDE.md` |
| Colour and type | SVG specimens | `colour-strip.svg`, `type-specimen.svg` |

**Honest limit, stated for the journalist's benefit:** there is no photography of
the founder and no screenshot of the site. Both are real gaps, not oversights, and
the kit says so rather than offering a placeholder image that would misrepresent
the business.

---

## Contact

**Caleb Bentum** · SoftFire · Accra, Ghana
**+233 57 057 2221** (WhatsApp, and the only channel)
**https://hotmoon123.github.io/softfire/**

No press office, no PR agency, no form. A WhatsApp message reaches the person who
does the work, which is the entire point of the business.
