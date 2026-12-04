# -*- coding: utf-8 -*-
"""Renders the bootwax.ca blog from articles.py. Static output, no build step on the server."""
import os, json, html, re, datetime

SITE   = "https://bootwax.ca"
OUT    = "/home/claude/bootwax"
TODAY  = "2026-12-03"

HEADER_NAV = '''<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="/" aria-label="OAKMERE Leather Care, home">
      <svg class="brand-mark" viewBox="0 0 48 48" aria-hidden="true" focusable="false">
        <path d="M24 44c-1 0-1.6-.6-1.6-1.6V30.6c-2.4.3-4.2-.6-5.3-2.3-2.9.6-5.4-.3-6.9-2.3-1.6-2.1-1.6-4.8-.2-6.8-1.7-1.7-2.2-4.1-1.2-6.2 1-2.2 3.2-3.5 5.6-3.4.5-2.6 2.6-4.6 5.3-5 2.5-.4 4.9.7 6.2 2.7 1.4-1.3 3.4-1.9 5.3-1.4 2.4.6 4.1 2.5 4.4 4.8 2.4.2 4.4 1.8 5.1 4 .7 2.2 0 4.5-1.8 6 1.1 2 .9 4.4-.5 6.2-1.5 2-4 2.9-6.6 2.3-1 1.7-2.9 2.6-5.2 2.4v11.8c0 1-.6 1.6-1.6 1.6z"/>
        <rect x="14" y="43" width="20" height="2.6" rx="1.3"/>
      </svg>
      <span class="brand-text">
        <span class="brand-name">OAKMERE</span>
        <span class="brand-sub">Leather Care</span>
      </span>
    </a>
    <nav class="site-nav" aria-label="Primary">
      <ul>
        <li><a href="/#why">Why it works</a></li>
        <li><a href="/#how-to-use">How to use</a></li>
        <li><a href="/blog/">Guides</a></li>
        <li><a href="/#faq">FAQ</a></li>
      </ul>
    </nav>
    <a class="btn btn-sm js-cta" href="/#signup" data-cta="header">Get notified at launch</a>
  </div>
</header>'''

FOOTER = '''<footer class="site-footer">
  <div class="wrap footer-inner">
    <div class="footer-brand">
      <svg class="brand-mark" viewBox="0 0 48 48" aria-hidden="true" focusable="false">
        <path d="M24 44c-1 0-1.6-.6-1.6-1.6V30.6c-2.4.3-4.2-.6-5.3-2.3-2.9.6-5.4-.3-6.9-2.3-1.6-2.1-1.6-4.8-.2-6.8-1.7-1.7-2.2-4.1-1.2-6.2 1-2.2 3.2-3.5 5.6-3.4.5-2.6 2.6-4.6 5.3-5 2.5-.4 4.9.7 6.2 2.7 1.4-1.3 3.4-1.9 5.3-1.4 2.4.6 4.1 2.5 4.4 4.8 2.4.2 4.4 1.8 5.1 4 .7 2.2 0 4.5-1.8 6 1.1 2 .9 4.4-.5 6.2-1.5 2-4 2.9-6.6 2.3-1 1.7-2.9 2.6-5.2 2.4v11.8c0 1-.6 1.6-1.6 1.6z"/>
        <rect x="14" y="43" width="20" height="2.6" rx="1.3"/>
      </svg>
      <p class="footer-tagline">Care for things worth keeping.</p>
    </div>
    <nav class="footer-nav" aria-label="Footer">
      <ul>
        <li><a href="/blog/">Leather care guides</a></li>
        <li><a href="https://oakmerewoodcare.com" rel="noopener">Shop wood &amp; kitchen care</a></li>
        <li><a href="mailto:hello@oakmerewoodcare.com">hello@oakmerewoodcare.com</a></li>
        <li><a href="https://pin.it/2ZcLnbKUu" rel="noopener nofollow">Pinterest</a></li>
      </ul>
    </nav>
  </div>
  <div class="wrap footer-legal">
    <p>An Oakmere product &middot; Denejo Inc., Kingston, Ontario, Canada</p>
    <p>&copy; <span id="year">2026</span> Denejo Inc. All rights reserved.</p>
  </div>
</footer>

<div class="mobile-cta" id="mobileCta">
  <a class="btn js-cta" href="/#signup" data-cta="sticky">Get notified at launch</a>
</div>'''

def slugify(t):
    return re.sub(r'[^a-z0-9]+','-',t.lower()).strip('-')

def shell(title, desc, canonical, body, schema, og_image="/images/product-combo.jpg"):
    return f'''<!DOCTYPE html>
<html lang="en-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canonical}">
<meta name="theme-color" content="#5C1A1B">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta property="og:type" content="article">
<meta property="og:site_name" content="OAKMERE Leather Care">
<meta property="og:locale" content="en_CA">
<meta property="og:url" content="{canonical}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{SITE}{og_image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(title)}">
<meta name="twitter:description" content="{html.escape(desc)}">
<meta name="twitter:image" content="{SITE}{og_image}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/images/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="stylesheet" href="/styles.css">
<script src="/config.js"></script>
<script type="application/ld+json">
{json.dumps(schema, indent=2, ensure_ascii=False)}
</script>
</head>
<body>
<a class="skip-link" href="#main">Skip to main content</a>
{HEADER_NAV}
<main id="main">
{body}
</main>
{FOOTER}
<script src="/main.js" defer></script>
</body>
</html>
'''

def render_article(a, all_articles):
    url = f"{SITE}/blog/{a['slug']}/"
    secs = a["sections"]
    toc = "\n".join(
        f'          <li><a href="#{slugify(h)}">{h}</a></li>' for h, _ in secs)

    callout = '''        <aside class="product-callout">
          <div class="pc-media">
            <img src="/images/product-combo.jpg" alt="OAKMERE Boot Wax &amp; Leather Conditioner, 200 g tin with foam applicator and microfibre cloth." width="1000" height="1000" loading="lazy" decoding="async">
          </div>
          <div class="pc-copy">
            <p class="pc-kicker">Made for this job</p>
            <p class="pc-name">OAKMERE Boot Wax &amp; Leather Conditioner</p>
            <p class="pc-text">{pitch}</p>
            <ul class="pc-points">
              <li>Beeswax, plant oil, carnauba, vitamin E</li>
              <li>No mink oil, petroleum, silicone or PFAS</li>
              <li>Big 200&nbsp;g (7&nbsp;oz) tin, applicator and cloth included</li>
              <li>Small-batch made in Kingston, Ontario</li>
            </ul>
            <p class="pc-cta"><a class="btn js-cta" href="/#signup" data-cta="callout">Get notified at launch</a></p>
          </div>
        </aside>'''.replace("{pitch}", a["pitch"])

    body_parts = []
    for idx, (h, blocks) in enumerate(secs):
        body_parts.append(f'        <h2 id="{slugify(h)}">{h}</h2>')
        for blk in blocks:
            body_parts.append("        " + blk)
        if idx == 1:
            body_parts.append(callout)
    body_html = "\n".join(body_parts)

    faq_html = ""
    if a.get("faqs"):
        rows = "\n".join(
            f'''          <details>
            <summary><h3>{q}</h3></summary>
            <div class="faq-body"><p>{ans}</p></div>
          </details>''' for q, ans in a["faqs"])
        faq_html = f'''
        <h2 id="faq">Common questions</h2>
        <div class="faq">
{rows}
        </div>'''

    rel = [x for x in all_articles if x["slug"] in a.get("related", [])]
    rel_html = ""
    if rel:
        items = "\n".join(
            f'            <li><a href="/blog/{r["slug"]}/">{r["h1"]}</a></li>' for r in rel)
        rel_html = f'''
      <nav class="related" aria-label="Related guides">
        <h2>Keep reading</h2>
        <ul>
{items}
        </ul>
      </nav>'''

    answer_paras = "\n".join(f'          <p>{p}</p>' for p in a["answer"])

    body = f'''  <article class="post section" itemscope itemtype="https://schema.org/BlogPosting">
    <div class="wrap wrap-narrow">

      <nav class="crumbs" aria-label="Breadcrumb">
        <ol>
          <li><a href="/">Boot Wax</a></li>
          <li><a href="/blog/">Guides</a></li>
          <li>{a["crumb"]}</li>
        </ol>
      </nav>

      <header class="post-head">
        <h1>{a["h1"]}</h1>
        <p class="post-meta">OAKMERE Leather Care &middot; {a["read"]} min read</p>
      </header>

      <div class="answer">
{answer_paras}
      </div>

      <nav class="toc" aria-label="On this page">
        <p>On this page</p>
        <ol>
{toc}
        </ol>
      </nav>

      <div class="post-body">
{body_html}
{faq_html}
      </div>

      <aside class="post-cta">
        <h2>OAKMERE Boot Wax &amp; Leather Conditioner</h2>
        <p>All-natural beeswax that waterproofs and conditions in one step. 200&nbsp;g (7&nbsp;oz) tin, made in Canada.</p>
        <a class="btn js-cta" href="/#signup" data-cta="post">Get notified at launch</a>
      </aside>
{rel_html}
    </div>
  </article>
'''

    graph = [
        {
            "@type": "BlogPosting",
            "@id": url + "#article",
            "headline": a["title_seo"],
            "name": a["h1"],
            "description": a["desc"],
            "inLanguage": "en-CA",
            "image": SITE + a.get("image", "/images/product-combo.jpg"),
            "datePublished": a.get("published", TODAY),
            "dateModified": a.get("updated", TODAY),
            "author": {"@id": f"{SITE}/#organization"},
            "publisher": {"@id": f"{SITE}/#organization"},
            "mainEntityOfPage": {"@type": "WebPage", "@id": url},
            "about": a["about"],
            "keywords": ", ".join(a["keywords"]),
            "articleSection": a["crumb"],
            "wordCount": a["_wc"],
        },
        {
            "@type": "Organization",
            "@id": f"{SITE}/#organization",
            "name": "OAKMERE",
            "legalName": "Denejo Inc.",
            "url": SITE + "/",
            "logo": {"@type": "ImageObject", "url": f"{SITE}/images/tin-label.jpg"},
            "slogan": "Care for things worth keeping.",
            "email": "hello@oakmerewoodcare.com",
            "address": {"@type": "PostalAddress", "addressLocality": "Kingston",
                        "addressRegion": "ON", "addressCountry": "CA"},
            "sameAs": ["https://oakmerewoodcare.com", "https://pin.it/2ZcLnbKUu"],
        },
        {
            "@type": "BreadcrumbList",
            "@id": url + "#crumbs",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Boot Wax", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": "Guides", "item": SITE + "/blog/"},
                {"@type": "ListItem", "position": 3, "name": a["crumb"], "item": url},
            ],
        },
    ]
    if a.get("faqs"):
        graph.append({
            "@type": "FAQPage",
            "@id": url + "#faq",
            "mainEntity": [
                {"@type": "Question", "name": strip(q),
                 "acceptedAnswer": {"@type": "Answer", "text": strip(ans)}}
                for q, ans in a["faqs"]
            ],
        })
    if a.get("howto"):
        graph.append({
            "@type": "HowTo",
            "@id": url + "#howto",
            "name": a["howto"]["name"],
            "description": a["howto"]["desc"],
            "totalTime": a["howto"]["time"],
            "supply": [{"@type": "HowToSupply", "name": x} for x in a["howto"]["supply"]],
            "tool": [{"@type": "HowToTool", "name": x} for x in a["howto"]["tool"]],
            "step": [{"@type": "HowToStep", "position": i + 1, "name": n,
                      "text": t, "url": url + "#" + slugify(n)}
                     for i, (n, t) in enumerate(a["howto"]["steps"])],
        })

    schema = {"@context": "https://schema.org", "@graph": graph}
    return shell(a["title_seo"], a["desc"], url, body, schema, a.get("image", "/images/product-combo.jpg"))

def strip(t):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', t)).strip()

def wordcount(a):
    txt = " ".join(b for _, bl in a["sections"] for b in bl) + " ".join(a["answer"])
    return len(strip(txt).split())
