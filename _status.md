# iAAWG status

Technical status of the generator: what changed, how it was measured, what is still open.

## Current state (2026-12-07)

The website pipeline was improved in a pilot loop to remove manual edits an operator made
on every generated site, and the OpenAI models were moved off models that are shut down
(`gpt-4.1-mini` on 2027-01-14, `gpt-image-1` already on 2026-10-23). Merged into `main` and
pushed 2026-12-07.

**Next step (2026-12-24):** package 1 (next section) is merged into the local `main` and not
pushed yet. Push it, then tell the operator to `git pull` and restart; no plugin update or
`pip install` is needed.

## Sites in Google vs not (2026-12-24) and package 1

**Question:** what should the generator do better, judging by the sites Google shows and the
ones it does not? 46 of the 79 brand sites checked on 2026-12-23 are in Google, 33 are not.
Method: public pages of every site (REST API, one snapshot on 2026-12-24), a Google `site:`
search for the sites whose status was not noted yet, and raters who did not know a site's
status. The snapshot and scripts are kept outside the repo.

**Result: nothing measured on the pages separates the two groups.**

| Measure | In Google | Not in Google |
|---|---|---|
| Text quality, blind, max 25 (22 + 22 sites) | 15.7 | 15.5 |
| Look of the homepage, blind, max 25 (11 + 12 sites) | 15.6 | 15.8 |
| Homepage text shared word for word with other sites, mean | 11.5% | 10.9% |

Word count, pages, posts, images and internal links are alike too. The samples are small and
each set had one rater, so a small difference could be missed. What does differ is the crawl
history: the 11 sites Google had never crawled all got in once their sitemap was submitted;
of the 30 it had crawled and refused, none has. The refused sites have no page at all in
Google, so the judgement looks site-wide (inference). Google says improvements can take
several months to count (developers.google.com/search/updates/core-updates). So the changes
below are worth making for the reader, but are not a promised fix for indexing.

**Generator weaknesses found** (91 sites, the 79 plus 12 newer ones):

- Prompt examples copied into the output: "Solusi Industri & Bisnis" on 55 sites, "telah
  dipercaya oleh" on 25, "Proteksi Data Kritis" on 27 (15 of the 33 not in Google, 10 of the
  46 in Google; a weak hint, one of about 40 comparisons).
- Product pages are thin: `key_specs` is generated but no product template shows it, and the
  source text is cut at 6,000 characters.
- **Cookie text instead of product text** (found while building part 3). On sites with a
  Cookiebot banner, the first 15,000 to 20,000 characters of the scraped page are cookie
  descriptions, so nothing about the product was left within 6,000. Aryaka's pages were
  written from little more than the page title, also in every pilot run so far. Two live
  product pages are about cookies: `aryaka` /solusi/cookie-consent-solution/ and `horizon3`
  /solusi/cookie-management/ (both still live and in the menu on 2026-12-24).
- No buying information: warranty on 1 site, regulations on 3, FAQ on 18.
- No SEO title or meta description: 88 of 91 home titles are "Beranda - ...". The base
  tagline "STP iLogo Indonesia" is on 80 sites and goes into the JSON-LD; the base "Sample
  Page" is live on 74. Google documents none of these as a cause of non-indexing.
- Homepages are almost all rebuilt by hand, so the generator's own text lives mainly on the
  product and solution pages.

**Package 1** (branch `generator-package-1`, one commit per part, tested on the local pilot;
merged into the local `main` on 2026-12-24):

- [x] 1. Security Audit slide only for network and security brands (blocks the update to the
  operator). The home prompt returns `brand_field`; no extra LLM call. Tested with the real
  prompt on 41 brands: right on all 30 with a clear field (16 network or security, 14 other).
  Borderline brands follow their main product line, SIEM counted as security: Splunk,
  Graylog, Akamai, Sumo Logic and Commvault get the slide; ManageEngine, Veeam, Elastic,
  Keysight, VIGI and Tapo do not (Commvault went the other way in one run, so look at the
  slider for such a brand). Old output without the field gets no slide.
- [x] 2. Prompts: remove the examples that get copied. Also a rule that facts come only from
  the source, and the fixed `/produk/` intro is now written from the products (one short
  LLM call). Old and new prompts on the same 10 brands (home, solusi, contact): "Solusi
  Industri & Bisnis" 10 to 0, five-word runs shared with another brand 2.2% to 1.4%, no
  number that is not in the source in either. The Solusi page is 15% shorter (257 words
  instead of 304), with about the same number of solutions.
- [x] 3. Product pages: `key_specs` in a row under the hero, a FAQ section only when the
  source has the answers, source limit 6,000 to 15,000 characters, and the cookie banner
  removed from the source text (blog pipeline too). Five real products, old against new:
  Aryaka Unified SASE 324 to 749 words, Teltonika RUTX50 223 to 438, Redis Cloud 505 to 663;
  the new text has no number that is missing from the source except "6 benua", written
  "six" there.
- [x] 4. SEO title, meta description and tagline; remove the base's Sample Page. Fields checked
  on the pilot with AIOSEO 5.0.1.1 (the live sites have 5.0.6.2, whose REST schema lists the
  same field for pages). On 11 real brand pages: titles 39 to 55 characters, descriptions 127
  to 156, all naming the brand.
- [x] 5. Full pilot runs (Aryaka, Redis, Splunk): c17, a redeploy with fixes (c18), a review of
  c18 by a reader without context, and a full run after its fixes (c19). In c19 every
  automatic check is 0, the slide is on Aryaka and Splunk and not on Redis, every page made
  by the generator has a title (41 to 57 characters) and one description, the tagline names
  the brand and the Sample Page is gone. Product pages against c14: Aryaka 428-521 to 701-727
  words, Splunk 509-614 to 602-679, Redis 481-554 to 519-640; Home is 11 to 18% shorter on
  Redis and Splunk. Cost US$0.004 to 0.005 per site (c16: 0.003). Output from before
  package 1 was tested with a fake WordPress client only. The pilot's
  WordPress updated itself to 7.2 before c17, so c17 to c19 differ from c16 in that too.

Fixed after the c18 review: buttons that promised a product tour but opened the contact page,
the Produk intro naming a difference that was none, numbers without their scope, a hero button
that was invisible on a very dark brand color, FAQ answers that repeat the page.

The same review also led to iLogo being named in the Home profile and on Kontak (c19 to c21).
Taken back on 2026-12-24, the brand position stays as it was: the profile says "<Brand>
Indonesia" and never names iLogo, Kontak says "kami". The rule that facts come only from the
source did not change.

**Added before the merge (2026-12-24):**

- [x] 6. Numbers in specs and FAQ keep the context of the source (c19 had "Latensi di bawah
  30 ms" for Aryaka SD-WAN; the source says that for over 95% of the world's business
  population). Every text with a number is compared with the source around it, twice, and
  kept, rewritten or removed; a digit that is not in the source never stays. Labelled test
  on real product pages, final version, 10 runs: all 190 wrong texts changed or removed (an
  earlier version with one round missed 6 of 216). It also rewords about a third of the
  correct texts, without making them wrong but sometimes narrower or stiffer ("40+ PoP
  global untuk traffic tanpa ANAP"); a milder prompt reworded fewer and missed 3 of 190, so
  the strict one stays. In the c20 runs all 25 texts with a number were compared by hand
  with a fresh copy of the source page: all match. The Groq fallback is weaker (one round:
  14 of 18), so read the specs when the log shows that Groq wrote a product. Numbers in the
  description and the feature list are not checked.
- [x] 7. Catalog Mode and Append Mode on the real pilot WordPress (c20; Append Mode again in
  c21 after the last fixes):
  - Append Mode (Redis, two products first, then one appended): one new page under /produk/,
    one new menu item, no existing page, menu item, template or tagline changed. Skip
    Generation afterwards deploys all three products.
  - Catalog Mode (Aryaka, two categories, one with "&" in its name): overview and category
    pages live, links from Home and the menu all answer.
  - Normal mode (Splunk, three products); every automatic check is 0 in all runs, US$0.002
    (append) to 0.006 per run.
  - Found and fixed: Append Mode with template "auto" could pick another template than the
    site has (6 of 20 past pilot outputs), so the template is now saved in `brand.json`;
    Append Mode overwrote `produk.json` with only the new product, so a later Skip
    Generation would have dropped the others; category pages had no SEO title or description.

Known and left as is (seen in the review, older than package 1 or small):

- The cards on the /produk/ page have no link, in both modes; visitors open a product or
  category from the menu or from Home. After Append Mode, Home and /produk/ do not show the
  new product (those pages are not deployed again); only the menu does.
- Clarity product pages have one contact button, at the very bottom.
- Product cards touch each other; three products leave an empty fourth cell on Produk.
- "Implementasi & Industri" is a fixed heading on the momentum Solusi page.
- The contact form's phone field has no style of its own; its button says "Submit" on the pilot.

**Package 2, after the results of pilots C and D:** a form field for what iLogo supplies and
supports locally, because the LLM cannot know it. The pilots are read 2 and 6 weeks after
their changes are live.

## Live comparison (2026-12-07)

The Redis pilot (run c7) was compared section by section with the live Redis site (deployed
by iAAWG 2026-11-10; Beranda edited by hand until 11-12, Kontak and every product page on
11-11, Solusi and Produk never edited), then each pattern was checked on the 10 newest live
sites (redis, djienterprise, schneider, quest, omnissa, infosec, dassecurity, confluent,
keyence, aryaka). From outside the office network the sites answer scripts normally.

Every live site is a clone of one base WordPress (the same "Sample Page" from 2026-07-20
07:24:40 on all of them). Some things that look like hand edits come from that base:

- **Astra footer bar** ("Powered by Astra"): absent on every live page; set on the base, so
  not a generator issue. It still shows on the pilot, whose WordPress is a fresh install.
- **Contact form:** every live Kontak page uses CF7 form ID 6 from the base, which has
  Indonesian fields (Nama Lengkap, Email, No.Telepon, Subjek, Pesan). The generator picks the
  first form on the site, so this already works. This branch had added a step that created a
  "Hubungi Kami" form when the title was missing, but CF7's REST API saves only when the
  request carries `context=save` (checked in CF7 6.1.5 and 6.2.6), so that step never saved
  anything; it was reverted to the `main` code. The pilot snapshot's form 6 now has the same
  fields as the base.

Hand edits found on the live sites, and what happens with each:

| Edit on the live sites | Seen on | Status |
|---|---|---|
| Menu order Beranda, Produk, Solusi, Blog, Kontak (generator: Solusi before Produk) | 10 of 10 | Changed in cycle c8 |
| Brand logo in the footer instead of the "<Brand> Indonesia" text; white footer behind dark logos | 10 of 10 | Changed in cycle c9: with a logo the footer shows it on white (dark bottom bar kept); without one it stays navy with the brand name as text |
| iLogo promo slide `Security-Audit_ilogo.jpg` in the home slider (the file is already in each site's media library, inherited from the base) | 10 of 10 | Changed in cycle c10: the last slide when the file is in the media library (since package 1 only for network and security brands); a fresh WordPress keeps the brand images |
| Slides shown whole ("blurfit": the image with a blurred copy filling the sides); the generator's template used "fill", which cropped the promo's text lines and Aryaka's wordmark | 10 of 10 | Changed in cycle c11 |
| Menu text 18 to 20 px (generator: 14 px) | 5 of 5 checked | Changed in cycle c13: 18 px |
| Industry pages (Financial Services, Retail, Telco, ...) as a dropdown under Solusi | 2 of 5 checked (Redis, Confluent) | Open: depends on which URLs the operator enters; not automated |
| An AI illustration on Home, made by the operator from the section text (file names `thumbnail_<section text>`) | 9 of 10 | Stays manual (2026-12-07): operators make it with Google Gemini or ask the graphic designer, so the website pipeline keeps no paid image generation |
| Logo "<Brand> Indonesia", made by iLogo's graphic designer (similar to the brand's logo, not the same) | 10 of 10 | The operator uploads it at generate time; it goes in the header and the footer, never shown larger than its file (c12). Since c15 the brand's own logo is never shown: without an upload, both show the brand name as text (section "Correction" below) |
| Slides in the brand's style with the brand's campaign text (Redis: "Your agents are about to get smarter"; Aryaka: "Aryaka is built to win in the age of AI"), all 1905 px wide | Redis, Aryaka | Stays manual: made by the graphic designer or with Gemini, not copied from the brand's site (section "Correction") |

A fresh-eyes review of the c10 screenshots found the slider crop (fixed in c11), the
upscaled Redis logo (fixed in c12) and the menu text size (fixed in c13). Each cycle is a
redeploy of the c7 output on all three pilots; every automatic check stayed at 0.

**Screen test (2026-12-07).** One full run through the Web UI, filled in as an operator
would, for a brand outside the pilots (Confluent) into the pilot WordPress: progress bar to
100%, 204 s, US$0.0035, every page checked. The first run found three gaps, all fixed and
checked in a second Confluent run and in run c14 (full run of all three pilots, every check
0):

- Home showed one picture twice (slider slide 2 = the Confluent Platform product card):
  with only 5 brand images, a product's banner filled a slider slot. Product banners no
  longer fill a slot Home shows; that slot gets a stock photo.
- The header and footer logo was a dark box: confluent.io's header fades its background over
  0.3 s, and the logo screenshot caught it at 77% black. Transitions are turned off first
  now. Confluent's logo is white, so the header shows the brand name as text (the existing
  light-logo rule) unless the operator uploads a dark logo.
- One Unsplash download failed with an empty error (httpx's default 5 s timeout); the
  timeout is 30 s now and the log shows the error type.

c14 also gave the first prestige-template run (Splunk): Home is clean; its product pages
show the banner as the hero background, so the check counts one image there instead of two.
A third Confluent run with a logo uploaded in the form: the logo shows in the header and the
footer, every check 0. A near-black upload also makes the theme color near-black (#141414);
that is the existing rule for uploaded logos (`main` used an upload only for its color).

**Correction (2026-12-07, run c15).** Up to c14 the generator put the brand's own logo and
images on the sites, on the assumption that the live sites use the brand's official
banners. They do not. The images on the live Aryaka and Redis Home pages (downloaded and
compared 2026-12-07) are all made for iLogo: the five Aryaka product banners share one
layout (1203x387, title in capitals, tagline, no buttons) that aryaka.com's banners do not
have (they carry English "Learn More" / "Download Datasheet" buttons); the slides are
1905 px wide brand-style banners; the Home illustrations are Gemini output (1376x768). The
logos are the designer's "<Brand> Indonesia" versions. The user's rule: a site must not pass
for the brand's official site, and an exact copy duplicates the brand's site (CLAUDE.md,
"Brand positioning"). Since c15: the brand's logo only gives the theme color, and brand
images are off (`USE_BRAND_IMAGES = False`), so every image slot is an Unsplash placeholder
until the designer's or Gemini's image replaces it; Home's hero column gets a photo of its
own so it does not repeat slide 1. Run c15 (3 pilots) had one repeated photo on Aryaka and Splunk:
the stock-photo dedupe compared URLs, and the same photo has a different URL per search; it
now compares photo IDs. Run c16 (Aryaka, Splunk): every check 0, no repeated image, about
US$0.003 per site.

Where the pilot is already ahead of the live Redis site: brand name casing ("redis
Indonesia" and a "Redis Indoensia" typo on live), no repeated "Mengapa" intro, the Produk
Redis section on Home, brand colors instead of iLogo green.

## What changed

The gap list came from comparing raw generator output with the live, hand-edited Aryaka
site (made by iAAWG on 2026-07-22, edited by hand until 2026-10-21).

| Area | Before | Now |
|---|---|---|
| Header/footer | Deployed but not active: the site showed the theme's default header until someone activated the templates in wp-admin | Activated by the pipeline through ElementsKit's own endpoint (needs a WordPress user with `manage_options`, i.e. an administrator; otherwise the log says to activate by hand) |
| Logo | Not on the site (an uploaded logo was only used for its color) | The uploaded "<Brand> Indonesia" logo in the header and the footer; without an upload the brand name as text (never the brand's own logo). The form label says which logo to upload: an operator who uploaded the brand's original logo for its color would now put it on the site |
| Images | Pollinations AI banner (402 since 2026) or one Unsplash photo, often the same photo in several places; product pages without images | Unsplash placeholders in every slot, never the same photo twice in a run, Home's hero column with its own photo; no Pollinations. The brand's own images are off (Brand positioning) |
| Produk catalog page | Name and tagline cards under a generic banner | Cards with each product's image |
| Brand color | Logo upload only, else iLogo green | Also from the brand site's logo |
| Brand name | Operator input as typed ("aryaka Indonesia") | The brand's own spelling from the site |
| Home | No product section, 2 buttons | "Produk <Brand> Indonesia" cards, "Lihat Produk" in the hero, a button after the value cards |
| Duplicate text | Closing sentence repeated as the "Mengapa" intro; prestige Solusi repeated its intro | Separate `why_intro`; no repeats; product prompts see the taglines already used |
| Icons | Elementor eicons render as empty circles on the public page | Mapped to Font Awesome |
| Menu, footer, slider (from the live comparison) | Solusi before Produk, 14 px menu text; footer with the brand name as text; slides cropped to the frame; no iLogo promo | Produk before Solusi, 18 px; the logo in a white footer, never upscaled; whole slides (blurfit) with iLogo's promo as the last slide when the site has it |
| Text model | `gpt-4.1-mini` | `gpt-6-luna` (a retired model still saved in Settings is replaced at run time) |
| AI featured image (blog) | `gpt-image-1` (shut down) | `gpt-image-2.5-flare` |

## How it was measured

A pilot loop (`tools/pilot/`, setup in its README; its data, with WordPress credentials and a
database snapshot, stays in the gitignored `output/_pilot/`): a local WordPress with the live plugin stack (Elementor, ElementsKit Lite, Smart
Slider 3, Contact Form 7, the iAAWG bridge plugins), reset from a database snapshot before
every run. Three pilots: Aryaka, Redis (one of the newest live sites) and Splunk (a brand
not built yet; its site blocks headless browsers, so it runs with the real-browser option).
One change per cycle, each with full-page screenshots of every page and an automatic check.
The baseline screenshots have their header/footer activated by the loop itself, standing in
for the operator's manual wp-admin step, so the pages can be compared.

Totals over all pages of each pilot site (baseline = `main` before this work; final = all
changes on `gpt-6-luna`, run c7; Splunk final is run c7 on a second laptop, set up fresh
from the README):

| Pilot | Run time | Tokens in / out | LLM cost | Header logo | Empty icons | Lowercase brand | Repeated sentences | Repeated images |
|---|---|---|---|---|---|---|---|---|
| Aryaka baseline | 259 s | 11,814 / 3,902 | US$0.0110 | no | 3 | 8 | 2 | 1 |
| Aryaka final | 226 s | 12,702 / 4,186 | US$0.0034 | yes | 0 | 0 | 0 | 0 |
| Redis baseline | 198 s | 8,764 / 3,581 | US$0.0092 | no | 0 | 1 | 2 | 0 |
| Redis final | 250 s | 9,076 / 3,912 | US$0.0029 | yes | 0 | 0 | 0 | 0 |
| Splunk baseline | 214 s | 12,895 / 3,744 | US$0.0111 | no | 13 | 3 | 4 | 1 |
| Splunk final | 659 s | 12,457 / 4,293 | US$0.0034 | yes | 0 | 0 | 0 | 0 |

- **Checks.** Per page: images in the header, empty icon widgets, the brand name in
  lowercase (also at a sentence end), sentences that appear twice (ignoring case and final
  punctuation), and the same picture shown twice (by file hash). Not checked automatically:
  whether an image fits the topic, text baked into images, and the mobile view; those were
  judged on the screenshots.
- **Cost.** LLM cost uses OpenAI's prices (developers.openai.com/api/docs/pricing, read
  2026-12-07): `gpt-4.1-mini` US$0.40 / 1.60 and `gpt-6-luna` US$0.10 / 0.50 per 1M input /
  output tokens. Text costs about 70% less per site.
- **Run time** depends on the brand site. Collecting images adds a scroll and up to 30 s of
  downloads per scraped page, so up to about 2.5 minutes for a homepage plus 3 product pages
  when the brand's CDN is slow; the same Splunk pages took 243 s to 867 s across runs.
- **Model.** In one run the main Aryaka product page on `gpt-6-luna` named none of the
  product's own terms (OnePASS, ANAP, MyAryaka) that `gpt-4.1-mini` used; the other product
  pages kept them. One sample, so it is a thing to watch, not a measured trend.

Blog Autopost, same Aryaka material, 3 articles:

| Model | Words per article | LLM calls | Time | Cost per article |
|---|---|---|---|---|
| `gpt-4.1-mini` | 676 / 982 / 1021 | 9 | 206 s | US$0.0136 |
| `gpt-6-luna` | 1090 / 1263 / 1115 | 6 | 83 s | US$0.0033 |

AI featured image (`gpt-image-2.5-flare`, 1536x1024, one call per quality): low US$0.005,
medium US$0.011, high US$0.042.

## Open items

- **Images stay manual.** Every image slot is an Unsplash placeholder; the operator
  replaces it with the graphic designer's or Gemini's image, as before this work. The code
  that takes the brand's images is kept but off (`USE_BRAND_IMAGES`).
- **Unsplash demo key: 50 searches per hour** (`X-Ratelimit-Limit`, seen 2026-12-07). A site
  needs about 8, so about 6 sites per hour; past the limit every slot gets the same default
  image. A higher limit needs a production key approved by Unsplash (from memory of their
  API terms, not checked today).
- **Black or white logos give no color.** Splunk's logo is black, so the theme stays iLogo
  green unless the operator uploads a colored logo.
- **Button labels repeat on Home** (the same CTA text in the hero, after the value cards and
  at the end), and the product card buttons sit at different heights when taglines differ in
  length.
- **Blog length.** `gpt-6-luna` lands above `MAX_ARTICLE_WORDS` (1050) instead of below the
  850 floor; the soft cap only warns. Not changed.
- `visual/banner_gen.py` (Pollinations) is no longer called; it can be removed.

## Handoff 2026-12-07

- **Done:** everything in "What changed", merged into `main` and pushed 2026-12-07. The last fix (stock-photo keywords with the
  brand name found nothing on Unsplash, so every empty slot got the same default image;
  Redis: 9 slots) is checked in run c7: Redis repeated images 0.
- **Reproduced on a second laptop (2026-12-07):** pilot set up fresh from
  `tools/pilot/README.md`, then c0e-baseline and c7-final for all three pilots. Final: 0 on
  every check and the logo in the header on every pilot, US$0.0029 to 0.0034 per site.
  Baseline: the same gaps as in the table (no header logo; Aryaka 3 empty icons; 2 to 13
  lowercase brand names and 2 repeated sentences per pilot). The Splunk final row above is
  from this run.
- **Where things are:** the harness is in `tools/pilot/`. Its data (local WordPress,
  snapshot, run reports, before/after screenshots) exists only on the laptops where the
  one-time setup in `tools/pilot/README.md` was done (two so far); another laptop needs that
  setup, then a baseline run (`--code` on commit 870ddd6) and a final run to compare.
- **Next:**
  1. Done: the Splunk c7 row is filled and the before/after screenshots are rebuilt on the
     second laptop. The office laptop only needs to rebuild its own
     (`before_after.py c0e-baseline c7-final`) if the review happens there.
  2. Done 2026-12-07: live comparison (section "Live comparison"). Cycles from it, each a
     redeploy of the c7 output (`run_cycle.sh <cycle> --from c7-final`, no LLM calls):
     all done and checked: c8-menu (menu order; CF7 now takes form 6 directly), c9-footer-logo,
     c10-promo-slide, c11-blurfit, c12-logo-size, c13-nav-font. The Home illustration stays
     manual (Gemini or the graphic designer). Before/after sheets (baseline vs the last cycle)
     are in `output/_pilot/review/` on the second laptop. Then the screen test through the
     Web UI (section "Live comparison") and c14-images-logo (full run, its fixes).
  3. Done 2026-12-07: merged into `main` and pushed (759be59). Then the brand positioning fix
     (section "Correction", runs c15 and c16) in the next commit on `main`, pushed by the user
     (auto mode blocks Claude's push to `main`). Left: tell the operator (2026-12-08), only
     after that push. If asked: without a logo upload the header and footer show the brand
     name as text and the color comes from the brand site's logo; stock placeholders can be
     off-topic (c16 Aryaka: one product card shows another app's screen with English text,
     one a ceiling lamp) and are replaced by hand as before; Unsplash's 50 searches per hour
     (Open items).
- **Open decisions:** none in the code. Whether to remove `visual/banner_gen.py`:
  recommended yes, in the same merge (decide by 2026-12-18).
- **To resume:** "Read _status.md, section Handoff 2026-12-07, and continue from Next."
