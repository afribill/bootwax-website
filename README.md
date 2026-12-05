# bootwax.ca

One-page static landing site for **OAKMERE Boot Wax & Leather Conditioner**.
Plain HTML/CSS/JS. No frameworks, no build step.

## Deploy (Cloudflare Pages)

1. Push this folder to a GitHub repo.
2. Cloudflare dashboard → **Workers & Pages** → **Create** → **Pages** → **Connect to Git**.
3. Pick the repo. Settings:
   - Framework preset: **None**
   - Build command: *(leave empty)*
   - Build output directory: `/`
4. Deploy, then **Custom domains** → add `bootwax.ca` and `www.bootwax.ca`.
5. Send www to the apex: Cloudflare dashboard → the bootwax.ca zone → **Rules →
   Redirect Rules** → create a rule, hostname equals `www.bootwax.ca`, dynamic
   redirect to `concat("https://bootwax.ca", http.request.uri.path)`, status 301.
   Do this in the dashboard rather than with a `_redirects` file; a domain-level
   rule in `_redirects` can fail validation before the domain is attached.

Every push to `main` redeploys automatically.

## Flipping from "coming soon" to "buy now"

Edit **`config.js` only**:

```js
launchStatus: "live",                                  // was "coming-soon"
amazonUrl:    "https://www.amazon.ca/dp/YOUR-ASIN",
price:        "29.99",                                 // the wax on its own
```

The kit has its own switch, so you can launch the wax first and the kit later:

```js
kitStatus:    "live",
kitAmazonUrl: "https://www.amazon.ca/dp/YOUR-KIT-ASIN",
kitPrice:     "34.99",
```

Each switch changes its buttons to **Buy on Amazon.ca**, points them at Amazon,
shows that product's price, and flips its Product schema from `PreOrder` to
`InStock`. Prices stay hidden until the matching status is `"live"`.

## MailerLite

**This is the one thing you must do before launch.** Until it is done the sign-up
form on the home page looks finished but captures nothing.

In `index.html`, find the two marker comments:

```html
<!-- MAILERLITE EMBED START -->
<!-- MAILERLITE EMBED END -->
```

Replace the `<div id="mailerlite-embed">…</div>` between them with your MailerLite
embedded form code (MailerLite → Forms → Embedded form → Copy code). Nothing else
on any page needs editing.

## Star ratings in Google

Google shows stars for a product only when the page carries real customer
reviews. Add them to `reviews` in `config.js`:

```js
reviews: [
  { author: "Marc T.", rating: 5, date: "2027-01-12",
    title: "Survived a Kingston winter",
    body: "Waxed my work boots in December and the salt wiped straight off." }
],
```

The page then renders a review section and emits `AggregateRating` and `Review`
markup automatically. An empty list renders nothing and emits no rating markup.

Never put entries in this list that are not from real customers. Fabricated
review markup is a Google spam policy violation that can strip rich results from
the whole domain, and under Canada's Competition Act false testimonials carry
penalties.

Do not copy Amazon reviews here either. They belong to Amazon and to the people
who wrote them, and republishing them breaches Amazon's terms.

The legitimate route: email the MailerLite list and early buyers after purchase
and ask for a review, then paste the genuine ones into `reviews`.

## Merchant data

`config.js` holds `returnDays`, `returnFeeFree`, `shippingCost`, `handlingDays`
and `transitDays`. The committed values match Amazon.ca's standard terms, which
is where the product sells. Confirm them against your Seller Central settings.
If they differ, update both `config.js` and the matching values in the
`hasMerchantReturnPolicy` and `shippingDetails` blocks in `index.html`.

## Images

Swap any file in `/images/` keeping the same filename. Current files:

| File | Used for | Suggested size |
|---|---|---|
| `hero-boots.jpg` | Hero, desktop | 1600 × 900 |
| `hero-boots-mobile.jpg` | Hero, phones | 800 × 900 |
| `product-combo.jpg` | Main product shot, "What it's for" + Product schema | 1000 × 1000 |
| `kit.jpg` | Boot Care Kit section | 900 × 900 |
| `how-to.jpg` | "How to use" | 900 × 900 |
| `tin-label.jpg` | logo in schema, touch icon | 700 × 700 |
| `og-image.jpg` | Facebook/X share card | 1200 × 630 |

Keep JPEGs under ~300 KB. Hero images load eagerly; everything else is lazy-loaded.

## Mobile behaviour

- Below 860 px the header nav and its button hide and a **sticky call-to-action bar**
  appears at the bottom of the screen. It hides itself while the hero and the sign-up
  form are on screen, so it never sits on top of the thing it points at.
  It lives in `index.html` as `<div class="mobile-cta" id="mobileCta">`.
- The guide is **six accordion sections** (`<div class="faq guide-accordion">`). All the
  text is in the HTML, so Google indexes every word; it just is not all on screen at once.
  To show a section open by default, add `open` to its `<details>` tag.

## The blog

Ten guides live under `/blog/`. They are generated, not hand-written HTML:

```
gen/articles.py   the article content (one Python dict per article)
gen/build.py      page template, schema, header/footer
gen/render.py     writes /blog/ and regenerates sitemap.xml
```

To add articles: append to `gen/articles.py`, then

```bash
cd bootwax && python3 gen/render.py
```

`CONTENT-PLAN.md` lists the keyword clusters already covered and the next sets
to write. `KEYWORD-MAP.md` maps every researched search phrase to the page that
targets it; regenerate it, and check for gaps, with:

```bash
cd bootwax && python3 gen/audit.py
```

Add new phrases to `TARGETS` in `gen/audit.py` as Search Console surfaces them.
Anything reported NOT COVERED needs a new article or a paragraph in an existing one. The `gen/` folder ships with the repo for reference; Cloudflare Pages
ignores it because there is no build step. You can delete it if you would rather
edit the HTML by hand from here.

## Files

```
index.html     the whole page (all 10 sections + JSON-LD schema)
styles.css     design system — colours are CSS variables at the top
main.js        reads config.js, sets button labels/links, smooth scroll
config.js      ← the only file you edit to launch
404.html       not-found page
robots.txt     allows everything, points to the sitemap
sitemap.xml    update <lastmod> when you make real content changes
llms.txt       product facts + guide index for AI assistants
blog/          10 leather care guides, each with Article + FAQ + Breadcrumb schema
gen/           the generator that writes blog/ (not served, no build step)
CONTENT-PLAN.md keyword clusters covered and what to write next
_headers       Cloudflare Pages cache + security headers
favicon.svg    oak-tree mark on oxblood
images/        swap these for your own photos
```

## After launch, do these

- Submit `https://bootwax.ca/sitemap.xml` in Google Search Console.
- Re-run the Rich Results Test on the live URL (Product, FAQ, Article).
- Update `<lastmod>` in `sitemap.xml` and `dateModified` in the Article schema
  whenever the guide changes.

© Denejo Inc., Kingston, Ontario
