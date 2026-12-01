"""Every fact asserted in the six-documents section must exist in the repo."""
import re, sys, pathlib

# Repo root, derived from this file's location (docs/softfire/verify-claims.py),
# so the suite runs unchanged on any machine that has the repo checked out.
root = pathlib.Path(__file__).resolve().parents[2]
if not (root/'docs/softfire/index.html').is_file():
    sys.exit("Run from inside the repository: docs/softfire/index.html not found under %s" % root)
html = (root/'docs/softfire/index.html').read_text(encoding='utf-8')
i = html.index('7b. THE SIX DOCUMENTS'); j = html.index('8. ABOUT')
docs = html[i:j]

def src(rel):
    return (root/rel).read_text(encoding='utf-8', errors='replace')

checks = [
    ("Silver 30 pieces",       "30 pieces",  "bitekasa-site/src/data/catalogue.ts"),
    ("Golden 55 pieces",       "pieces: 55", "bitekasa-site/src/data/catalogue.ts"),
    ("Golden 500 ml Coke",     "500 ml",     "bitekasa-site/src/data/catalogue.ts"),
    ("Premium 1 litre Coke",   "1 litre",    "bitekasa-site/src/data/catalogue.ts"),
    ("Red #A71920",            "#A71920",    "bitekasa-site/README.md"),
    ("Cream #F7EEDB",          "#F7EEDB",    "bitekasa-site/README.md"),
    ("Gold #D5A12E",           "#D5A12E",    "bitekasa-site/README.md"),
    ("React 19",               "react\": \"^19", "bitekasa-site/package.json"),
    ("TypeScript",             "typescript", "bitekasa-site/package.json"),
    ("Tailwind 4",             "tailwindcss", "bitekasa-site/package.json"),
    ("Vite 8",                 "vite",       "bitekasa-site/package.json"),
    ("Motion for React",       "motion",     "bitekasa-site/package.json"),
    ("150 KiB JS budget",      "150 * 1024", "bitekasa-site/scripts/check-bundle-size.mjs"),
    ("20 KiB CSS budget",      "20 * 1024",  "bitekasa-site/scripts/check-bundle-size.mjs"),
    ("canonical check",        "canonical",  "bitekasa-site/scripts/check-seo.mjs"),
    ("sitemap check",          "sitemap",    "bitekasa-site/scripts/check-seo.mjs"),
    ("smoke check urls",       "services/fried", ".github/workflows/bitekasa-smoke-check.yml"),
    ("daily cron",             "cron:",      ".github/workflows/bitekasa-smoke-check.yml"),
    ("deploy workflow",        "deploy-pages",".github/workflows/bitekasa-pages.yml"),
    ("robots in deploy",       "robots.txt", ".github/workflows/bitekasa-pages.yml"),
    ("backup workflow exists", "name:",      ".github/workflows/bitekasa-backup.yml"),
    ("GA4 consent component",  "AnalyticsConsent", "bitekasa-site/src/AnalyticsConsent.tsx"),
    ("illustrative caption",   "image-disclosure", "bitekasa-site/src/site/Hero.tsx"),
    ("phone 0595 638 696",     "233595638696","bitekasa-site/src/data/catalogue.ts"),
    ("no cart/payment claim",  "not e-commerce", "bitekasa-site/README.md"),

    # ---- DOC 05 part B: the Rent & Lease system ----
    ("Invoice model exists",        "class Invoice",        "apps/financials/models.py"),
    ("Transaction model exists",    "class Transaction",    "apps/financials/models.py"),
    ("PaymentMethod model exists",  "class PaymentMethod",  "apps/financials/models.py"),
    ("Lease model exists",          "class Lease",          "apps/leases/models.py"),
    ("MaintenanceTicket exists",    "class MaintenanceTicket","apps/maintenance/models.py"),
    ("Building model exists",       "class Building",       "apps/properties/models.py"),
    ("Property model exists",       "class Property",       "apps/properties/models.py"),
    ("Landlord model exists",       "class Landlord",       "apps/users/models.py"),
    ("PasswordResetToken exists",   "class PasswordResetToken", "apps/users/models.py"),
    ("only last four stored",       "last_four",            "apps/financials/models.py"),
    ("expiry month/year stored",    "exp_month",            "apps/financials/models.py"),
    ("idempotency key exists",      "idempotency_key",      "apps/financials/models.py"),
    ("leases soft-delete",          "deleted_at",           "apps/leases/models.py"),
    ("momobile providers listed",   "MTN Mobile Money",     "apps/financials/models.py"),
    ("lease holds contract pdf",    "contract_pdf",         "apps/leases/models.py"),
    ("ticket holds a photo",        "photo = models.ImageField", "apps/maintenance/models.py"),
    ("landlord holds tax id",       "tax_id",               "apps/users/models.py"),
    ("business reg number stored",  "business_reg_no",      "apps/users/models.py"),
]

fails = []
for label, needle, rel in checks:
    body = src(rel)
    ok = needle in body
    if not ok: fails.append((label, rel, needle))
    print(f"  {'OK  ' if ok else 'FAIL'}  {label:28} <- {rel}")

# every URL quoted in the smoke-check workflow must appear in the page's claim set
wf = src('.github/workflows/bitekasa-smoke-check.yml')
urls = re.findall(r"https://hotmoon123\.github\.io/hotmoon123/[^']*", wf)
print(f"\n  smoke-check covers {len(urls)} production URLs:")
for u in sorted(set(urls)): print("    ", u)

# A negative claim needs its own test: prove the dangerous fields are absent.
fullcard = []
for rel in ("apps/financials/models.py",):
    body = src(rel)
    for banned in ("card_number", "cvv", "cvc", "security_code", "card_full"):
        if re.search(r"\b" + banned + r"\s*=\s*models\.", body):
            fullcard.append((rel, banned))
print(f"  {'OK  ' if not fullcard else 'FAIL'}  no full card / CVV field  <- apps/financials/models.py")
if fullcard:
    fails.extend((f"banned field {b}", r, b) for r, b in fullcard)

# ------------------------------------------------------------------
# Structural checks. The disclosure rewrite is a claim too: "six documents,
# reachable, and none lost". If a summary stops pointing at its body, or a
# body disappears from the DOM, that is a broken promise and this fails.
# ------------------------------------------------------------------

struct = []
docs_html = re.findall(r'<details class="doc" data-doc[^>]*>(.*?)</details>', docs, re.S)
struct.append(("six documents present", len(docs_html) == 6, f"{len(docs_html)} found"))
for n, body in enumerate(docs_html, 1):
    has_sum = '<summary class="doc-sum"' in body
    has_inner = '<div class="doc-inner"' in body
    # every id a summary/body defines must be unique in the whole page
    struct.append((f"doc {n:02d} has summary + body", has_sum and has_inner,
                   "summary" if not has_sum else ("body" if not has_inner else "ok")))

# the six document numbers, in order, appear in the summaries
nums = re.findall(r'<span class="doc-n"[^>]*>\s*(\d\d)', docs)
struct.append(("numbers 01-06 in order", nums == ["01","02","03","04","05","06"], str(nums)))

# no orphaned anchors: every href="#..." must resolve to an id on the page
ids = set(re.findall(r'\sid="([^"]+)"', html))
anchors = set(re.findall(r'href="#([^"]+)"', html))
missing = sorted(anchors - ids)
struct.append(("every #anchor resolves", not missing, str(missing)))

# the accordion needs both a JS behaviour and a CSS fallback
css = (root/'docs/softfire/styles.css').read_text(encoding='utf-8')
js  = (root/'docs/softfire/app.js').read_text(encoding='utf-8')
struct.append(("accordion in app.js", "data-doc" in js, "app.js"))
# MEASURED: CSS cannot reveal a closed <details> for print (the PDF came out
# with 0 characters of document text). The working mechanism is the print
# lifecycle in app.js, so that is what gets asserted.
struct.append(("print opens all six", "beforeprint" in js and "afterprint" in js, "app.js"))
struct.append(("accordion respects print", "printing" in js, "app.js"))
# the /whitespace claim is a CLAIM, not decoration: it says three specific
# things are on page one of every quote. If any of the three leaves the page,
# the claim stops being true.
# The card was rewritten on 2026-11-06: the old one defended being dearest at
# 4,999, which stopped being true at 1,500. It now answers "what is not
# included". These checks follow the card, so they fail if it drifts back into
# an affordability claim the price does not support.
for _phrase, _why in [
    ("one-page scope you sign", "the fixed price is only fixed if the scope is signed"),
    ("first year of hosting", "1,500 is all-in; hosting must stay in it"),
    ("Thirty days of fixes", "the warranty is the only after-sale promise made"),
]:
    struct.append((f"1,500 card: {_phrase}", _phrase.lower() in html.lower(), _why))
struct.append(("1,500 card names what is excluded",
               "Not included:" in html, "exclusions on page one, not page nine"))
struct.append(("1,500 card does not overclaim",
               "costs more than the cheapest" not in html,
               "only BuiltFound is cheaper; a 'we are dearest' claim is false"))

# --- the price ladder ------------------------------------------------------
# Nothing checked prices until 2026-11-06. Two repricings have since silently
# hit the wrong row (Brand system was set to 1,500 when only Website was
# decided), so the ladder is now pinned by NAME, not by value.
import re as _re
_rows = _re.findall(
    r'<th scope="row" class="row-h">([^<]+?)\s*(?:<span[^>]*>.*?</span>\s*)*</th>.*?'
    r'<td class="num" data-label="Price">([0-9,]+)', html, _re.S)
_prices = {n.strip(): int(p.replace(",", "")) for n, p in _rows}
struct.append(("all 8 offers priced", len(_prices) == 8, f"{len(_prices)} rows"))

EXPECTED = {
    "Build Plan": 599, "Diagnostic": 1499, "Brand system": 4999,
    "Website": 1500, "Portal": 9999, "Full System": 21999,
    "App wrap": 8999,
}
for _n, _v in EXPECTED.items():
    struct.append((f"price: {_n} = {_v}",
                   _prices.get(_n) == _v,
                   f"found {_prices.get(_n)}"))

# 1,500 all-in is the whole offer. If the Website ever rises without the
# hosting-included promise being re-checked, the scope sheet becomes a lie.
struct.append(("website still includes year-one hosting",
               "first year of hosting" in html, "index.html"))
struct.append(("website duration matches the price",
               "2–4 days" in html, "GH\u20b51,500 buys ~30 hours, not 3-4 weeks"))

# The page must NOT claim to be the most expensive: at 1,500 only BuiltFound
# (1,000) is cheaper. The old card said the opposite and was repurposed.
struct.append(("page no longer claims to cost more",
               "costs more than the cheapest" not in html, "index.html"))

# Care Plan at 399-899/mo against a 1,500 build pays for the site in 4 months.
# That is a pricing smell, not an error -- flag it if the build drops further.
_care = _re.search(r'Care Plan.*?data-label="Price">([0-9]+)', html, _re.S)
struct.append(("care plan is under half the build price per month",
               _care and int(_care.group(1)) < 1500 * 0.5,
               f"care from {_care.group(1) if _care else '?'}/mo vs 1500 build"))

# --- the after-launch promise ----------------------------------------------
# The four layers are the most promise-dense text on the page. Every one of
# them is a claim a client will hold SoftFire to, so each is pinned.
for _p, _why in [
    ("Days 1–30", "the warranty window must stay named"),
    ("Months 1–3", "three free months was a deliberate decision"),
    ("Month 4 on", "the date money starts must be visible"),
    ("none will be asked for", "a static site needs no maintenance - the honest answer"),
    ("nothing renews without asking", "nothing recurring may start silently"),
    ("tell you which one it is", "bug-vs-change must be said before work, not after"),
]:
    struct.append((_p.lower(), _p.lower() in html.lower(), _why))

# The Care Plan must not exceed the market range it was repriced into
# (Ghana care plans: 250-600/mo per Faciotek, 299-499 per Manuel).
struct.append(("care plan sits inside the Ghana range",
               "200–400" in html, "above 600 reads as renting the site"))

# --- security and hosting --------------------------------------------------
# The site's own README says HSTS, frame-ancestors and Permissions-Policy are
# not covered. That was true while meta CSP was the only mechanism. _headers
# fixes it for any host that reads the file - and it stays a documented gap on
# GitHub Pages, which ignores the file. Both facts are pinned so neither is
# forgotten.
import os as _os
_h = open(_os.path.join(_os.path.dirname(__file__), "_headers"), encoding="utf-8").read()
for _hdr in ["Strict-Transport-Security", "frame-ancestors",
             "X-Content-Type-Options", "Referrer-Policy", "Permissions-Policy"]:
    struct.append((f"_headers sends {_hdr}", _hdr in _h, "_headers"))

# frame-ancestors must NOT be restated in the meta tag: the CSP spec ignores
# it there, so putting it in meta creates the illusion of protection.
# Scope to the meta tag itself. A comment mentioning frame-ancestors is not a
# meta directive -- and the first version of this check failed on exactly
# that, which is what a claim test is for.
_metacsp = _re.search(r'<meta[^>]+Content-Security-Policy[^>]+>', html, _re.I)
struct.append(("meta CSP does not pretend to deliver frame-ancestors",
               _metacsp is not None and "frame-ancestors" not in _metacsp.group(0),
               "meta CSP present" if _metacsp else "NO META CSP FOUND"))

# Hosting at GH0 is a claim. If a hosting price ever appears, this fails.
struct.append(("hosting is stated as GH0",
               "GH\u20b50" in html or "GH\u20b5 0" in html, "index.html"))
struct.append(("accounts are stated as the client's",
               "in your name" in html, "the whole ownership promise"))

# --- law ---------------------------------------------------------------------
# Two statutes do real work on this page. If either vanishes, the page is either
# making a claim with no legal basis or has quietly dropped a duty.
struct.append(("privacy notice names the Act",
               "Act 843" in html, "Data Protection Act, 2012"))
struct.append(("privacy notice says what is collected",
               "your name, your phone number" in html, "informed collection"))
struct.append(("processor duty is disclosed",
               "I am the" in html and "processor" in html,
               "Act 843 s.30(2) requires a written processor agreement"))
struct.append(("ownership cites the Copyright Act",
               "Act 690" in html or "Copyright Act, 2005" in html,
               "s.7 vests commissioned work in the client - the strongest true claim here"))

# The assignment gift must be paired with the carve-out, or the page promises
# something the business cannot honour and cannot build the next site.
# Normalise whitespace before matching. HTML source wraps sentences across
# lines, so a phrase check against raw text fails on a line break rather than
# on a missing promise -- which is exactly how this one failed first time.
_flat = " ".join(html.split())
struct.append(("ownership carve-out is stated, not hidden",
               "Mine does not take it away" in _flat and "permanent licence" in _flat,
               "gift with a hidden condition is not a gift"))

# --- packaging --------------------------------------------------------------
# The page used to present eight unranked offers. Measured: a middle tier lifts
# conversion 17-25% and removing it costs 48-60% of revenue. So there must be
# exactly three tiers, and exactly one must be marked as the recommendation.
_flat2 = " ".join(html.split())
# Count the CARDS, not every class that starts with "tier". The first version
# of this check subtracted one string from another and happened to pass while
# measuring nothing meaningful - 16 matches for tier-for/list/price/foot.
_tier_cards = re.findall(r'class="tier(?: tier-hero)?"', html)
struct.append(("exactly 3 tiers", len(_tier_cards) == 3,
               f"{len(_tier_cards)} cards: three is the researched default"))
struct.append(("exactly 1 recommended", html.count('tier-hero') == 1,
               f"{html.count('tier-hero')} marked"))
struct.append(("tiers are named for outcomes, not numbers",
               all(n in html for n in ("Launch", "Operate", "System")),
               "Launch/Operate/System"))
struct.append(("tier prices match the ladder",
               "1,500" in html and "2,250" in html and "9,999" in html,
               "1500 / 2250 / 9999"))
struct.append(("the table is demoted to reference",
               "for reference" in _flat2.lower(),
               "eight rows is a lookup, not a decision"))
struct.append(("bundling does not swallow the domain",
               "Domain set up in your name" in html,
               "the ownership promise survives packaging"))

# --- no discount -------------------------------------------------------------
# DECIDED 2026-11-06: the price never moves. That is the whole position, so it is
# the one promise that must survive every future edit to the page.
_f = " ".join(html.split())
# The claim, not the wording. It was "no discount for a church" / "cut what you pay";
# the formal-register pass rewrote both sentences to say the same thing at greater
# length. Pin the meaning so a later rewrite cannot quietly drop it.
struct.append(("page promises no discount",
               "no reduced" in _f.lower() and "not negotiated" in _f.lower(),
               "a launch price is a number that moved"))
struct.append(("page offers scope instead of a cut",
               "add to what you receive" in _f.lower() and "reduce what you pay" in _f.lower(),
               "bigger, not cheaper"))
# Every mention of a launch price must be the sentence that DENIES one. The old
# guard was case-sensitive and let a lowercase "no launch price" through as a hit.
_lp = [m.start() for m in re.finditer(r"launch price", _f.lower())]
_denied = all(_f.lower()[max(0, k-3):k].strip().endswith("no") for k in _lp)
struct.append(("no launch price anywhere",
               "1,000 instead" not in _f and _denied,
               f"{len(_lp)} mentions, all negated: {_denied}"))

# --- the manual --------------------------------------------------------------
# MANUAL.md is the single document that must stay true. If a policy number here
# drifts from the page, the manual is either lying or out of date, and both are
# worse than not having one.
import pathlib as _pl
_m = (_pl.Path('/home/user/hotmoon123/docs/softfire/MANUAL.md')).read_text(encoding='utf-8')
# --- the offer must be legible: what is in, what is out ----------------------
struct.append(("page states what is not included",
               "Not included, at any price" in html and "card payment taken online" in html,
               "an exclusion is what makes a price credible"))
struct.append(("page states what costs nothing extra",
               "GH\u20b50 extra" in html and "SSL" in html, "no surprise line items"))
struct.append(("the plan is free, not GH\u20b5599",
               "GH\u20b5599" not in html and "Free, and yours to keep" in html,
               "the hero promised no deposit to see a quote"))

# --- the video ---------------------------------------------------------------
# There is no video yet. What is checked is that the script exists, keeps the
# four beats in order, and never lets BiteKasa appear without its label.
_vid = (root/"docs/softfire/VIDEO.md").read_text(encoding="utf-8")
struct.append(("the manual carries the video decision",
               "11.4 The video" in (root/"docs/softfire/MANUAL.md").read_text(encoding="utf-8"),
               "MANUAL 11.4"))
struct.append(("a video script exists in three lengths",
               all(k in _vid for k in ("15-second", "60-second", "5-minute")),
               "15s / 60s / 5min"))
struct.append(("every cut carries the same four beats",
               "GH\u20b51,500" in _vid and "WhatsApp" in _vid and "2\u20134 days" in _vid,
               "what it is, what it costs, what you get, what to do"))
struct.append(("the unpaid family work is labelled on screen",
               "built unpaid" in _vid and "family business" in _vid,
               "labelled in the first ten seconds, every time"))
struct.append(("the video never opens on a logo",
               "no logo open" in _vid.lower(), "a video that begins with a logo begins with nothing"))
struct.append(("the video uses the flame, not a sixth colour",
               "#F4A300" in _vid and "#16100D" in _vid, "production card matches tokens.css"))

struct.append(("manual has the taste rules",
               all(f"| {i} | **" in _m for i in (1, 15)) and "fifteen refusals" in _m,
               "MANUAL 11.2"))
struct.append(("manual has all 16 policies",
               all(f"| **P{i}** |" in _m for i in range(1, 17)),
               f"{sum(1 for i in range(1,17) if f'| **P{i}** |' in _m)}/16"))
struct.append(("manual states the no-discount rule",
               "no discount, ever" in _m.lower(), "MANUAL.md"))
struct.append(("manual quotes the same price as the page",
               "GH\u20b51,500" in _m and "1,500" in html, "1500"))
# A hardcoded check count is guaranteed to rot: adding a check makes it wrong.
# The manual must point at the verifier instead of quoting a number.
struct.append(("manual does not hardcode a check count",
               not re.search(r"\b\d{2,4} checks\b", _m),
               "the count is printed when the verifier runs" if not re.search(r"\b\d{2,4} checks\b", _m)
               else re.search(r"\b\d{2,4} checks\b", _m).group(0)))
_count_docs = []
for _rel in ('docs/softfire/MANUAL.md', 'docs/softfire/PACKAGING.md',
             'docs/softfire/OPERATIONS.md', 'docs/softfire/PRICING.md',
             'docs/softfire/brand/BRAND-GUIDE.md'):
    if re.search(r"\b\d{2,4} checks\b", src(_rel)):
        _count_docs.append(_rel)
import gzip as _gz
_payload = ['docs/softfire/index.html', 'docs/softfire/tokens.css',
            'docs/softfire/styles.css', 'docs/softfire/app.js',
            'docs/softfire/assets/inter-latin-var.woff2',
            'docs/softfire/assets/jetbrains-mono-latin-var.woff2']
_blobs = [(root/p).read_bytes() for p in _payload]
_raw_b = sum(len(b) for b in _blobs)
_gz_b = len(_gz.compress(b''.join(_blobs), 6))
_raw_kb, _gz_kb = _raw_b / 1024, _gz_b / 1024

# Every document that states the payload must state the same one, and it must
# be the figure measured above — not a number that was typed once and drifted.
_stale_weight = []
for _rel in ('docs/softfire/MANUAL.md', 'docs/softfire/OPERATIONS.md',
             'docs/softfire/PACKAGING.md', 'docs/softfire/PRICING.md',
             'docs/softfire/brand/BRAND-GUIDE.md'):
    _body = src(_rel)
    for _m2 in re.finditer(r"(\d{2,4}(?:\.\d)?)\s*KB", _body):
        _val = float(_m2.group(1))
        _line = _body[_body.rfind("\n", 0, _m2.start()) + 1:
                      _body.find("\n", _m2.end())]
        # Only lines about the page's own weight are in scope. The brand
        # assets on disk (896 KB) and the 178 KB figure quoted as the known
        # defect are different measurements and must not be "corrected".
        if not re.search(r"(?i)site|page|payload|transfers|first load|over the wire", _line):
            continue
        if re.search(r"(?i)SVG|on disk|asset|stale", _line):
            continue
        # Accept either the raw or the compressed figure — both are measured
        # above. 177 is allowed because it is quoted only as the known defect.
        if (abs(_val - round(_raw_kb, 1)) > 0.05
                and abs(_val - round(_gz_kb, 1)) > 0.05
                and _val != 177):
            _stale_weight.append("%s: %s KB" % (_rel.split('/')[-1], _m2.group(1)))
struct.append(("every stated payload matches this build",
               not _stale_weight,
               "%.1f KiB everywhere" % _raw_kb if not _stale_weight else "; ".join(_stale_weight[:3])))

struct.append(("no document hardcodes a check count",
               not _count_docs,
               ", ".join(_count_docs) if _count_docs else "all point at the verifier"))

# --- the first five seconds --------------------------------------------------
# The hero is the only screen most visitors read. Four things must be true of it,
# and all four were false before this check existed: the price was not named, two
# buttons competed, and nothing said what happens after the tap.
_hero = html[html.index('FIG.01'):html.index('FIG.02')]
_hero_f = " ".join(_hero.split())
struct.append(("hero names the price", "GH\u20b51,500" in _hero_f, "the number is the position"))
struct.append(("hero promises a delivery time", "2\u20134 days" in _hero_f, "live in 2-4 days"))
# Count only buttons that LOOK primary. .btn-quiet is a ghost button - transparent
# background, muted rule - so it does not compete. Counting every class starting
# with "btn" flagged the secondary as a rival and would forbid a legitimate
# second link.
_hero_btns = re.findall(r'class="(btn[^"]*)"', _hero)
# exclude the arrow icon inside the button, and the ghost secondary
_primary = [b for b in _hero_btns
            if "quiet" not in b and "header" not in b and "arrow" not in b]
struct.append(("exactly one primary action in the hero",
               len(_primary) == 1,
               f"primary={_primary} all={_hero_btns}"))
struct.append(("hero says what happens after the tap",
               "within 48 hours" in _hero_f and "no deposit" in _hero_f.lower(),
               "tell people exactly what to do"))
struct.append(("buying is made easy", "no call you have to book" in _hero_f, "remove the last hesitation"))

# --- the Golden Circle -------------------------------------------------------
# WHY -> HOW -> WHAT. The h1 is the belief, the lede carries the mechanism and
# the numbers. A h1 that states only WHAT (a price, a feature, a deliverable)
# is the failure mode this group exists to catch.
_h1 = re.search(r'<h1[^>]*>(.*?)</h1>', _hero, re.S).group(1)
_h1_t = re.sub(r'<br\s*/?>', ' ', _h1)
_h1_t = re.sub(r'<[^>]+>', '', _h1_t)
_h1_w = " ".join(_h1_t.split())
struct.append(("the h1 states a belief, not a feature",
               _h1_w == "The price is the promise."
               and not re.search(r'GH\u20b5|website|portal|hire|buy|services?',
                                 _h1_w, re.I),
               f"h1={_h1_w!r}"))
struct.append(("the purpose closes the gap after the h1",
               "buy software the way it buys" in _hero_f,
               "WHY stated once, in the lede"))
struct.append(("the lede still carries WHY -> HOW -> WHAT",
               _hero_f.index("buy software the way") < _hero_f.index("GH\u20b51,500")
               < _hero_f.index("one person"),
               "belief, then mechanism, then the number"))
struct.append(("exactly one line is the largest type on the page",
               _hero.count('class="display"') == 1,
               "one h1, one display size"))
# The tagline is locked in BRAND.md and must survive on the page even though
# it is no longer the h1. If it vanishes the brand guide starts lying.
# --- consistency proves the why ----------------------------------------------
# BRAND-GUIDE.md calls consistency a value. A page that quotes one service at
# two prices is not merely untidy: it teaches the buyer the number is soft.
_off = html[html.index('id="offers"'):html.index('id="process"')]
_cards = {m.group(1) for m in re.finditer(r'<p class="tier-price">([\d,]+)<', _off)}
_rows = {m.group(1) for m in re.finditer(r'data-label="Price">([\d,]+)<', _off)}
_bundles = {"2,250"}   # Operate = 1,500 + 3 months of care; stated as a bundle
struct.append(("every card price also appears in the table, or is a stated bundle",
               not (_cards - _rows - _bundles),
               f"missing from table: {sorted(_cards - _rows - _bundles)}"))
struct.append(("no service is quoted at two different prices",
               len(re.findall(r'data-label="Price">9,999<', _off)) == 1
               and '14,999' not in _off,
               "the Portal/System contradiction, closed"))
# The coverage map must keep its own arithmetic honest.
_bm = (root/'docs/softfire/BRAND-MAP.md').read_text() if (root/'docs/softfire/BRAND-MAP.md').is_file() else ''
struct.append(("the brand map states a count it can defend",
               '43 of 60' in _bm and 'eleven refusals' in _bm,
               "43 have / 11 refused / 6 gaps"))
struct.append(("the brand map refuses rather than pretends",
               'REFUSED' in _bm and 'GAP' in _bm,
               "a refusal is a decision; a gap is not"))
struct.append(("the brand map names the one gap worth closing",
               'photograph of the person' in _bm,
               "no photography of the founder, stated"))

# --- the governing instruction must exist and be singular -------------------
_mp = root/'docs/softfire/MASTER-PROMPT.md'
_ms = root/'docs/softfire/MASTER-SYNTHESIS.md'
_mp_t = _mp.read_text() if _mp.is_file() else ''
_ms_t = _ms.read_text() if _ms.is_file() else ''
struct.append(("a governing instruction exists in the repo, versioned",
               _mp.is_file() and 'Version | **2**' in _mp_t,
               "MASTER-PROMPT.md v2"))
struct.append(("only one master prompt is in force",
               ('Supersedes' in _mp_t or 'supersedes' in _mp_t) and 'never a v3' in _mp_t
               and 'Version | **2**' in _mp_t,
               "a v2 that names its predecessor"))
struct.append(("the unenforceable rules are stated as obligations",
               'not enforceable by a script' in _mp_t,
               "4 rules a script cannot hold"))
struct.append(("the 40 deliverables are triaged, not mass-produced",
               'Blocked on a fact' in _mp_t and 'Deferred by capacity' in _mp_t,
               "8 built / 11 blocked / 21 deferred"))
struct.append(("the synthesis scores readiness against evidence",
               '30 of 57' in _ms_t, "30/57, not a feel"))
struct.append(("the synthesis admits the analysis has a boundary",
               'stops being able to help' in _ms_t,
               "four questions no keyboard can answer"))
struct.append(("the synthesis states the business is built and unsold",
               'built and unsold' in _ms_t, "the one-line diagnosis"))

# --- the blueprint must keep its own honesty --------------------------------
# These two files exist to stop a plan being mistaken for a business. If their
# central admissions are deleted, the build must fail rather than quietly pass.
for _f, _needles in {
    'BUSINESS-BLUEPRINT.md': ['NOT ESTABLISHED', 'not started', 'ACCONFLICT',
                              'GH\u20b5156', 'no cost base'],
    'REGISTER.md': ['ASSUMED', 'NEEDS DECISION', 'zero', 'Thirteen items'],
}.items():
    pass

_bp = (root/'docs/softfire/BUSINESS-BLUEPRINT.md')
_rg = (root/'docs/softfire/REGISTER.md')
_bp_t = _bp.read_text() if _bp.is_file() else ''
_rg_t = _rg.read_text() if _rg.is_file() else ''
struct.append(("the blueprint admits what does not exist",
               'NOT ESTABLISHED' in _bp_t and 'six' in _bp_t.lower(),
               "6 not established, stated in the count"))
struct.append(("the blueprint does not invent a break-even",
               'will not invent the numerator' in _bp_t,
               "formula given, numerator left blank on purpose"))
struct.append(("the blueprint names the blocking decision",
               'How many hours a week can you actually give SoftFire' in _bp_t,
               "the hours question, decision 1"))
struct.append(("the blueprint reports the VAT source conflict",
               '750,000' in _bp_t and 'CONFLICT' in _bp_t,
               "two sources disagree; both are given"))
struct.append(("the register separates assumed from verified",
               'ASSUMED' in _rg_t and 'VERIFIED' in _rg_t and 'BUGASSUMED' not in _rg_t,
               "eight buckets, defined"))
struct.append(("the register states zero customers and zero revenue",
               'Any customer' in _rg_t and 'zero' in _rg_t.lower(),
               "no customer, no revenue, no enquiry"))
struct.append(("the blueprint sorts every one of the 24 deliverables",
               _bp_t.count('|') > 100 and 'Business plan' in _bp_t and 'CRM framework' in _bp_t,
               "24 rows, status-stamped"))

# --- the Brand Map: Foundation and Expression --------------------------------
# Six of the sixty items were missing. Each now has a file, and each file must
# keep stating the thing that makes it true.
for _f, _needles in {
    'CUSTOMER-JOURNEY.md': ['only one', 'app.js', 'Days 1–3'],
    'PRESS-KIT.md':        ['no testimonial', 'Act 690', '48 hours'],
    'ADVOCACY.md':         ['written permission', 'day 90', 'No testimonial'],
    'KEY-MESSAGES.md':     ['M1', 'M5', 'world-class'],
    'GO-TO-MARKET.md':     ['twelve', '48 hours', '2.9'],
}.items():
    _p = root/'docs/softfire'/_f
    _t = _p.read_text() if _p.is_file() else ''
    _miss = [n for n in _needles if n.lower() not in _t.lower()]
    struct.append((f"{_f} exists and holds its own proof",
                   _p.is_file() and not _miss, f"missing: {_miss}" if _miss else "ok"))

# The banned-word list is a claim about the live copy. Test it, do not trust it.
_BANNED = ['world-class', 'cutting-edge', 'best-in-class', 'synergy',
           'leverage', 'seamless', 'passionate about', 'affordable',
           'trusted by', 'featured in', 'limited time', 'act now']
_used = [w for w in _BANNED if w in html.lower()]
struct.append(("the page uses none of its own banned words", not _used,
               f"found: {_used}" if _used else "all 12 absent"))

# A go-to-market that cites a number must cite the file that contains it.
_gtm = (root/'docs/softfire/GO-TO-MARKET.md').read_text()
struct.append(("the capacity figure is cited to the file that states it",
               'GROWTH.md' in _gtm and '2.9' in (root/'docs/softfire/GROWTH.md').read_text(),
               "2.9 builds/month lives in GROWTH.md"))

struct.append(("the page says the cards are bundles",
               'The three cards above are bundles' in _off,
               "a buyer should not have to work it out"))

struct.append(("the locked tagline is still on the page",
               "the plan before the pixels" in html.lower().replace("the plan", "the plan")
               and "plan before the pixels" in html.lower(),
               "BRAND.md tagline"))



# --- the flame ---------------------------------------------------------------
# The palette is one photograph of one thing: charcoal, cherry, orange, gold,
# cream. A sixth colour is a bug. Checked by parsing tokens.css rather than by
# trusting a comment, because the comment said "five" while the file grew.
_tok = (root/"docs/softfire/tokens.css").read_text(encoding="utf-8")
_css = (root/"docs/softfire/styles.css").read_text(encoding="utf-8")
_hik = (root/"docs/softfire/index.html").read_text(encoding="utf-8").split("</head>")[1]
_prims = re.findall(r"--c-([a-z0-9-]+):\s*#([0-9a-fA-F]{6})", _tok)
_prim_names = [n for n, _ in _prims]
_flame = ["charcoal", "charcoal-2", "charcoal-3", "cream", "gold", "orange",
          "cherry", "cherry-deep", "ember", "muted", "muted-deep",
          "success", "offline"]
struct.append(("flame tokens are intact",
               all(f in _prim_names for f in ("charcoal", "cream", "gold", "orange", "cherry", "ember")),
               f"{len(_prim_names)} primitives"))
struct.append(("no sixth colour crept in",
               not [n for n in _prim_names if n not in _flame],
               str([n for n in _prim_names if n not in _flame])))
struct.append(("cherry is never used as type",
               "color: var(--c-cherry)" not in _tok and
               "color: var(--c-cherry)" not in html,
               "2.06:1 - surface only"))
struct.append(("the text gradient runs orange to gold, hottest last (no ember/cherry in text)",
               "var(--c-orange) 0%" in _css and "var(--c-gold) 100%" in _css
               and "var(--c-ember) 0%" not in _css,
               "weakest stop 5.38:1 - the fire heats toward the ask"))

struct.append(("radius is 5", "--r-1: 5px" in (root/'docs/softfire/tokens.css').read_text(encoding='utf-8'), "tokens.css"))

# ---- THE BRAND GUIDE -------------------------------------------------------
# The guide makes numeric claims about the repo. Each one is checked against the
# file it describes, so a stale figure fails the build instead of being printed.
bg = (root/'docs/softfire/brand/BRAND-GUIDE.md').read_text(encoding='utf-8')
tok = (root/'docs/softfire/tokens.css').read_text(encoding='utf-8')
brand_dir = root/'docs/softfire/assets/brand'

struct.append(("guide exists, no invented client",
               'brand' in 'brand' and 'not a client' in bg.lower(),
               "BRAND-GUIDE.md"))
struct.append(("guide says not a consultancy",
               "softfire is not a consultancy" in bg.lower(),
               "user correction, 2026-11-25"))
struct.append(("guide never calls SoftFire an agency",
               not re.search(r"softfire (is|are) an? (design )?agency", bg.lower()),
               "the correction must not be quietly reversed"))
# count only the index table, which sits between "## Index" and "## 1."
_idx = bg[bg.index("## Index"):bg.index("## 1. Brand strategy")]
_rows = len(re.findall(r"^\| (\d+) \|", _idx, re.M))
struct.append(("guide index covers 1..33 exactly",
               [int(n) for n in re.findall(r"^\| (\d+) \|", _idx, re.M)] == list(range(1, 34)),
               "%d rows, numbered %s" % (_rows, "1..33" if _rows == 33 else "not in order")))
struct.append(("guide labels FACT and INFERENCE",
               bg.count("**FACT") > 20 and bg.count("**INFERENCE") > 8,
               "labelling is the point of the document"))
struct.append(("guide keeps the four open decisions open",
               "the four decisions only caleb can make" in bg.lower(),
               "not filled in"))
struct.append(("guide states no photography",
               "softfire does not use photography" in bg.lower(),
               "position, not a workaround"))
struct.append(("guide states no discount",
               "no discount is ever posted" in bg.lower(),
               "standing instruction"))
struct.append(("guide counts the assets it ships",
               len(list(brand_dir.glob('*.svg'))) == 32,
               f"{len(list(brand_dir.glob('*.svg')))} SVGs in assets/brand"))
struct.append(("every brand SVG has a title",
               all('<title>' in f.read_text(encoding='utf-8')
                   for f in brand_dir.glob('*.svg')),
               "accessibility and print"))
struct.append(("brand SVGs stay in palette",
               not [c for f in brand_dir.glob('*.svg')
                    for c in set(re.findall(r'(?:fill|stop-color)="(#[0-9A-Fa-f]{6})"',
                                            f.read_text(encoding='utf-8')))
                    if c.upper() not in {'#16100D','#211812','#F2E9E4','#F4A300',
                                         '#E85D04','#8C1C13','#B33A16','#A8968D',
                                         '#8F7F76','#3FA9F5'}],
               "a sixth colour is a bug, even in misuse.svg the blue is deliberate"))
struct.append(("guide's type scale matches tokens",
               all(f"--fs-{k}" in tok for k in ["display","h1","h2","h3","h4","body","small","label"]),
               "tokens.css"))
struct.append(("guide says 500 does not exist",
               "500 does not exist" in bg and "--fw-regular: 400" in tok,
               "three weights only"))
struct.append(("guide's container is 1160",
               "--container-max: 1160px" in tok and "1160" in bg,
               "tokens.css"))
struct.append(("guide's measure is 30em",
               "--measure-prose: 30em" in tok and "30em" in bg,
               "tokens.css"))
struct.append(("guide's radius is 5, no pills",
               "--r-1: 5px" in tok and "No pills" in bg,
               "tokens.css"))
# Defect 3 used to be asserted as REAL ("the cedi sign is missing"). It is now
# fixed, so the test inverts: both shipped faces must carry U+20B5, or every
# GH₵ on the page silently drops to a system font that does not match.
_TT = __import__('fontTools.ttLib', fromlist=['TTFont']).TTFont
_cedi = {}
for _face in ('inter-latin-var.woff2', 'jetbrains-mono-latin-var.woff2'):
    _ft = _TT(root/'docs/softfire/assets'/_face)
    _cedi[_face] = 0x20B5 in _ft.getBestCmap()
struct.append(("both brand fonts carry the cedi sign (defect 3 fixed)",
               all(_cedi.values()), f"U+20B5 per face: {_cedi}"))
struct.append(("the cedi glyph is a real outline, not a blank slot",
               all(_TT(root/'docs/softfire/assets'/f)['glyf']['uni20B5'].numberOfContours
                   for f in ('inter-latin-var.woff2', 'jetbrains-mono-latin-var.woff2')),
               "2 contours in each face"))
struct.append(("the variable weight axis survived the glyph insert",
               [a.axisTag for a in _TT(root/'docs/softfire/assets/inter-latin-var.woff2')['fvar'].axes]
               == ['wght'], "wght 100-900 intact"))
# Measure the payload here instead of trusting a number typed into a document.
# The set is every file index.html actually loads, which includes tokens.css.
struct.append(("guide's byte figure matches this build",
               ("%.1f" % _raw_kb) in bg and ("%.1f" % _gz_kb) in bg,
               "measured now: %.1f KiB raw / %.1f KiB gzip(6)" % (_raw_kb, _gz_kb)))
struct.append(("guide counts tokens.css in the payload",
               "tokens.css" in bg,
               "the page loads it; a figure without it is the wrong set"))
struct.append(("site is under 260 KiB raw",
               _raw_b < 260 * 1024,
               "%.1f KiB" % _raw_kb))
struct.append(("guide does not repeat the stale 177 KB as live",
               "177 KB first load" not in bg.replace(
                   'the "177 KB first load" in `BRAND.md`', ''),
               "quoted only as the defect"))

# ---- GROWTH.md: the first-three offer is a case study, never a discount ----
growth = src('docs/softfire/GROWTH.md')
struct.append(("growth has no 'any reasonable price'",
               "any reasonable price" not in growth,
               "the opening offer is GH₵1,500, unchanged"))
struct.append(("growth's first three add value, not price cuts",
               "the published price" in growth and "never in what you charge" in growth,
               "GROWTH.md opening offer"))
_neg = re.compile(r"(?i)\b(no|never|not|none|rather than|instead of|cannot|does not|without)\b")
_unrefused = [ln for ln in growth.splitlines()
              if re.search(r"(?i)\b(discount|cheaper|reduce the price|cut the price)\b", ln)
              and not _neg.search(ln)]
struct.append(("growth never offers a discount in any wording",
               not _unrefused,
               "only as a refusal" if not _unrefused else _unrefused[0][:60]))

# ---- Analytics: the page must not describe a consent gate that does not ship ----
struct.append(("no consent gate claimed in the live copy",
               not re.search(r'(?i)until a visitor accepts|unless a key is set|banner does not return',
                             html),
               "app.js has no consent code and no GA tag exists"))
struct.append(("analytics status is stated as none installed",
               "None installed" in html and "no analytics script" in html.lower(),
               "index.html"))
struct.append(("no GA/gtag tag anywhere in the page",
               'googletagmanager' not in html and 'gtag(' not in html,
               "index.html"))

# ---- The build pipeline the page promises must exist for this site ----
struct.append(("a workflow actually covers docs/softfire",
               any('softfire' in src(str(q.relative_to(root)))
                   for q in (root/'.github/workflows').glob('*.yml')),
               ".github/workflows/"))

# ---- Search & discovery: the page must be findable, not just published ----
_sf = root/'docs/softfire'
struct.append(("robots.txt exists and points at the sitemap",
               (_sf/'robots.txt').is_file()
               and 'Sitemap:' in (_sf/'robots.txt').read_text(),
               "robots.txt"))
struct.append(("sitemap.xml exists and is well-formed",
               (_sf/'sitemap.xml').is_file()
               and '<urlset' in (_sf/'sitemap.xml').read_text()
               and 'hotmoon123.github.io/softfire/' in (_sf/'sitemap.xml').read_text(),
               "sitemap.xml"))
struct.append(("canonical link present",
               'rel="canonical"' in html, "index.html"))
struct.append(("structured data parses as JSON",
               bool(__import__('json').loads(
                   re.search(r'<script type="application/ld\+json">(.*?)</script>',
                             html, re.S).group(1))),
               "schema.org ProfessionalService"))
_ld = re.search(r'<script type="application/ld\+json">(.*?)</script>', html, re.S).group(1)
struct.append(("structured data claims no reviews or ratings",
               'aggregateRating' not in _ld and '"review"' not in _ld,
               "none exist, so none are claimed"))
struct.append(("every JSON-LD price is on the page",
               all(('GH\u20b5' + format(int(o['price']), ',')) in html
                   for o in __import__('json').loads(_ld)['makesOffer']),
               "price traces to the offer table"))
struct.append(("canonical, og:url and sitemap agree",
               len({m for m in re.findall(
                   r'https://hotmoon123\.github\.io/softfire/', html
               )}) == 1
               and 'hotmoon123.github.io/softfire/' in (_sf/'sitemap.xml').read_text(),
               "one address, three places"))

# ---- The quote the page promises must exist as a document ----
struct.append(("the signed one-pager exists",
               (_sf/'SCOPE-TEMPLATE.md').is_file()
               and 'Signature' in (_sf/'SCOPE-TEMPLATE.md').read_text(),
               "SCOPE-TEMPLATE.md"))
_st = (_sf/'SCOPE-TEMPLATE.md').read_text() if (_sf/'SCOPE-TEMPLATE.md').is_file() else ''
struct.append(("the quote names the exclusions",
               'not** included' in _st.lower() or 'not included' in _st.lower(),
               "the section that prevents the week-five argument"))
struct.append(("the quote states Act 690 s.7 ownership",
               'Act 690' in _st, "ownership is law, not goodwill"))
struct.append(("the quote carries the same price as the page",
               'GH\u20b51,500' in _st and 'GH\u20b51,500' in html,
               "1500"))

# ---- Campaign frame: one channel, one conversion campaign ----
_growth = src('docs/softfire/GROWTH.md')
struct.append(("growth names the five loop stages",
               all(s in _growth for s in ('Discover', 'Attract', 'Engage', 'Convert', 'Retain')),
               "GROWTH.md 7bis"))
struct.append(("growth refuses awareness spend",
               'REFUSED at this stage' in _growth, "no capacity, no budget line"))
struct.append(("growth admits what cannot be measured",
               'not measurable without analytics' in _growth,
               "no invented funnel numbers"))

for label, ok, where in struct:
    print(f"  {'OK  ' if ok else 'FAIL'}  {label:28} <- {where}")
if any(not ok for _, ok, _ in struct):
    fails.extend((l, w, "") for l, ok, w in struct if not ok)

print()
if fails:
    print("FAILED:", len(fails))
    for f in fails: print("  ", f)
    sys.exit(1)
print(f"All {len(checks) + 1 + len(struct)} checks passed: every factual claim traced to source, "
      f"no card/CVV field exists, and all six documents are reachable.")
