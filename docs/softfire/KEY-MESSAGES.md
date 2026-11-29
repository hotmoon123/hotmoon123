# KEY MESSAGES — the five sentences, and where each is allowed to appear

> **Why this exists.** The Brand Map lists **Story → Key Messages**. There was no
> canonical set: the site, the six documents, `GROWTH.md` and `BRAND.md` each said
> the same things in slightly different words. Slightly different is how a brand
> starts to sound like four people.
>
> This file is the single source. Every surface draws from it rather than
> paraphrasing it.

---

## The five messages

Each is one sentence. Each has a **proof** — the place on the page or in the
repository where a sceptical reader can check it. A message without a proof is a
slogan, and slogans are what this brand refuses.

### M1 · The price is published and it does not move

> **GH₵1,500 for a five-section website, fixed before work starts — and it never
> discounts.**

- **Proof:** the offer table; `GROWTH.md` §2.1 (DECIDED, no exceptions)
- **Use in:** hero, offer cards, the quote, press kit
- **Never:** "affordable", "competitive rates", "from only" — all three imply the
  number is a starting point

### M2 · The quote is one page, in writing, within 48 hours

> **A written quote in 48 hours, no deposit to see it, and no call you have to book.**

- **Proof:** the hero; `SCOPE-TEMPLATE.md`
- **Use in:** hero, brief completion message, first reply to every enquiry
- **Never:** "let's hop on a call" — the message is that the call is not required

### M3 · Everything is handed over in the client's name

> **The domain, hosting, source and every account are in your name on day one.**

- **Proof:** `SCOPE-TEMPLATE.md` §6; `LAW-GOVERNANCE.md` (Act 690 s.7)
- **Use in:** hero, offer cards, handover, press kit
- **Never:** "we'll manage your hosting" — that is the opposite business

### M4 · One person, named

> **Built, deployed and handed over by Caleb Bentum. There is no team.**

- **Proof:** `#about`; no "team" claim exists anywhere in the repository
- **Use in:** about, press kit, any introduction
- **Never:** "our team", "we at SoftFire" when describing the work — the plural
  is a lie about headcount, and the site's whole promise is that one person answers

### M5 · Nothing is invented

> **No review, no rating, no award, no tracking — because none of them exists yet.**

- **Proof:** `verify-claims.py` (fails on an unsourced claim); the JSON-LD carries
  no `aggregateRating`
- **Use in:** the documents, `ADVOCACY.md`, press kit
- **Never:** a stock testimonial, a logo wall, a "trusted by" strip

---

## The order they go in

The Golden Circle governs the sequence, not just the content:

| Position | Message | Why here |
|---|---|---|
| The `<h1>` | the belief underneath M1 | *"The price is the promise."* — the why, in five words |
| First line of the lede | the purpose | *"A small organisation should be able to buy software the way it buys anything else"* |
| Second line | **M1 + M2** | the number and the promise, before anything else |
| Third line | **M3** | ownership, which is the differentiator |
| Fourth line | **M4** | who, which is the reassurance |
| Every document | **M5** | the proof, which is the reason to believe any of it |

**M5 is not last because it is least important. It is last because it is the
evidence for the other four.**

---

## The words this brand does not use

A quiet brand is defined as much by what it refuses to say. These are banned
outright, and a search of `index.html` returns zero for each:

| Banned | Why |
|---|---|
| "world-class", "cutting-edge", "best-in-class" | unfalsifiable, and every competitor says it |
| "solutions", "synergy", "leverage", "seamless" | says nothing, at length |
| "passionate about" | a feeling, not an offer |
| "affordable", "cheap", "budget" | invites a discount conversation |
| "we", when it means one person | a headcount claim |
| "trusted by", "featured in" | a claim requiring evidence that does not exist |
| "limited time", "act now", "only N left" | manipulation; `GROWTH.md` refuses it |

**One exception, and it is deliberate:** the six documents use plain, long
sentences with real numbers. That is not padding — it is the proof, and it is
allowed to be slower to read than a slogan.

---

## How to check a new piece of copy

Three questions, in order. Any "no" means rewrite.

1. **Which of M1–M5 is this?** If it is none of them, it is decoration.
2. **Where is the proof?** If the answer is "everyone knows", it is a claim.
3. **Would a competitor be able to say the same sentence?** If yes, it is not a
   message — it is a category description.

That third question is the one that kills most drafts, and the one worth asking
first.
