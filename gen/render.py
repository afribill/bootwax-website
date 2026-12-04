# -*- coding: utf-8 -*-
import sys, os, re, html, json
sys.path.insert(0,'/home/claude/gen')
from build import *
from articles import ARTICLES

OUTROOT = "/home/claude/bootwax"

def expand_tables(a):
    """Turn {'table':{...}} blocks into HTML."""
    for h, blocks in a["sections"]:
        for i, b in enumerate(blocks):
            if isinstance(b, dict) and "table" in b:
                t = b["table"]
                head = "".join(f"<th scope=\"col\">{c}</th>" for c in t["head"])
                rows = ""
                for r in t["rows"]:
                    cells = "".join(
                        (f"<th scope=\"row\">{c}</th>" if j == 0 and c else f"<td>{c}</td>")
                        for j, c in enumerate(r))
                    rows += f"<tr>{cells}</tr>"
                blocks[i] = (f'<div class="post-table-wrap"><table class="post-table">'
                             f'<thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>')

for a in ARTICLES:
    expand_tables(a)
    a["_wc"] = wordcount(a)

# ---------- article pages ----------
for a in ARTICLES:
    d = os.path.join(OUTROOT, "blog", a["slug"])
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(render_article(a, ARTICLES))

# ---------- blog index ----------
DEKS = {
 "how-to-waterproof-leather-boots-with-beeswax":"Four steps, and how often to re-coat through a Canadian winter.",
 "boot-wax-vs-conditioner":"One seals the surface, the other feeds the fibres. Which your leather needs.",
 "boot-wax-vs-polish":"Protection or shine. Where each belongs, and how to use both.",
 "boot-wax-vs-mink-oil":"Why over-oiling costs a work boot its structure.",
 "how-to-apply-boot-wax":"How much to use, where leaks start, and why heat is not needed.",
 "polish-leather-boots-with-beeswax":"Yes, and here is the finish to expect from it.",
 "boot-wax-canada-where-to-buy":"Where to buy it, and what to check on the tin first.",
 "boot-wax-for-blundstones":"Which models take wax, and the rand everyone forgets.",
 "leather-boot-care-guide":"Clean, dry, feed, seal. The full routine and the mistakes that kill boots.",
 "how-to-clean-leather-boots":"Everyday cleaning, and getting white salt lines off for good.",
 "do-you-need-a-boot-wax-warmer":"Short answer: no. Longer answer: here is what heat does to leather.",
 "how-to-waterproof-work-boots":"Where work boots actually leak, and the routine that holds on a site.",
 "black-brown-or-neutral-boot-wax":"Why one neutral tin beats a shelf of colour-matched ones.",
 "boot-care-kit-what-you-actually-need":"Four things matter. The rest is padding to raise the item count.",
 "how-to-clean-suede-and-nubuck-boots":"Brush, erase, and keep every kind of wax well away from it.",
 "oakmere-vs-otter-wax-boot-wax":"Lanolin or plant oil, 4 oz or 7 oz, and what a Canadian pays.",
 "what-beeswax-does-for-leather":"Why it has protected leather for centuries, and what it cannot do alone.",
 "how-to-waterproof-hiking-boots":"Mixed materials, membranes, and the four places they leak.",
 "resole-or-replace-leather-boots":"Which boots are worth saving, what it costs, and what ends one.",
 "waxed-boot-laces":"Why they grip, and how to wax a pair yourself in two minutes.",
 "how-to-polish-leather-boots":"Satin or mirror. How to get either, and which your boots want.",
 "waterproofing-spray-vs-wax":"Wax on leather, spray on suede. Why the seams decide it.",
 "cowboy-boot-care":"Smooth, roughout or exotic, and why the vamp cracks first.",
 "how-to-break-in-leather-boots":"The method that works, and the shortcuts that ruin a good pair.",
 "leather-jacket-and-bag-care":"Same tin, far less of it. How often, and how little.",
 "best-boot-wax-brands-compared":"Five natural brands on ingredients, size, heat and price.",
 "winter-boot-care-canada":"Salt is the enemy, not snow. The weekly habit that saves boots.",
 "how-to-wax-a-canvas-jacket":"The one place heat genuinely helps, and why.",
 "how-to-store-leather-boots":"Cedar trees, breathable bags, and never a sealed plastic bin.",
 "how-to-fix-cracked-leather-boots":"What recovers, what does not, and how to tell in ten seconds.",
}

def dek(a):
    return DEKS.get(a["slug"], a["desc"].split(". ")[0] + ".")

cards = "\n".join(f'''        <li><a href="/blog/{a["slug"]}/">
          <span class="pl-kicker">{a["crumb"]}</span>
          <span class="pl-title">{a["h1"]}</span>
          <span class="pl-dek">{dek(a)}</span>
        </a></li>''' for a in ARTICLES)

body = f'''  <section class="section" aria-labelledby="blog-title">
    <div class="wrap">
      <nav class="crumbs" aria-label="Breadcrumb">
        <ol><li><a href="/">Boot Wax</a></li><li>Guides</li></ol>
      </nav>
      <p class="eyebrow eyebrow-dark">OAKMERE Leather Care</p>
      <h1 id="blog-title" class="section-title">Leather care guides</h1>
      <p class="section-intro">Straight answers on waxing, waterproofing, cleaning and caring for leather boots. Written for Canadian winters.</p>
      <ul class="post-list">
{cards}
      </ul>
    </div>
  </section>
'''

idx_schema = {"@context":"https://schema.org","@graph":[
 {"@type":"CollectionPage","@id":f"{SITE}/blog/#page","name":"Leather care guides",
  "description":"Guides on waxing, waterproofing, cleaning and caring for leather boots.",
  "inLanguage":"en-CA","isPartOf":{"@id":f"{SITE}/#website"},
  "publisher":{"@id":f"{SITE}/#organization"}},
 {"@type":"BreadcrumbList","@id":f"{SITE}/blog/#crumbs","itemListElement":[
   {"@type":"ListItem","position":1,"name":"Boot Wax","item":SITE+"/"},
   {"@type":"ListItem","position":2,"name":"Guides","item":f"{SITE}/blog/"}]},
 {"@type":"ItemList","@id":f"{SITE}/blog/#list","itemListOrder":"https://schema.org/ItemListOrderDescending",
  "numberOfItems":len(ARTICLES),
  "itemListElement":[{"@type":"ListItem","position":i+1,"url":f"{SITE}/blog/{a['slug']}/","name":a["h1"]}
                     for i,a in enumerate(ARTICLES)]}]}

os.makedirs(os.path.join(OUTROOT,"blog"), exist_ok=True)
open(os.path.join(OUTROOT,"blog","index.html"),"w",encoding="utf-8").write(
  shell("Leather Care Guides | Boot Wax & Waterproofing | OAKMERE",
        "Guides on waxing and waterproofing leather boots, boot wax vs conditioner and polish, cleaning salt stains, and caring for work, winter and hiking boots.",
        f"{SITE}/blog/", body, idx_schema))

print(f"{len(ARTICLES)} articles + index rendered")
for a in ARTICLES:
    print(f"  {a['_wc']:>5} words  /blog/{a['slug']}/")
print("total words:", sum(a["_wc"] for a in ARTICLES))
