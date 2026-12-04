# -*- coding: utf-8 -*-
"""Checks every phrase from the autocomplete research against the built site."""
import re, glob, html, json, os

# Every suggestion captured in the Google and Amazon autocomplete screenshots.
TARGETS = {
"Google autocomplete": [
 "boot wax","boot wax vs conditioner","otter wax boot conditioner","leather boot wax vs conditioner",
 "leather boot wax and conditioner","how to apply boot wax","boot wax near me","otter wax boot wax review",
 "boot wax canada","boot wax canadian tire","boot wax for blundstones","leather boot wax polish",
 "leather boot shoe polish","black leather boot shoe polish","how to polish leather boots without polish",
 "can you polish leather boots","how to polish leather","can you polish leather with beeswax",
 "wax polish boots","polish boots with beeswax","leather boot wax","leather boot waterproofing",
 "leather boot waterproof spray","leather boot waterproofing wax","leather boot waterproof treatment",
 "leather boot waterproofing products","leather boot conditioner","leather boot cleaner","leather boot care",
 "leather boot oil","leather boot repair","leather boot protector","leather boot laces",
 "boot wax polish","boot polish wax cotton balls","boot shoe polish","boot shoe polish kit",
 "boots shoe polish kiwi","boot wax vs polish","black boot polish wax","brown boot wax polish",
 "boot wax warmer","boot wax vs mink oil","boot wax for waterproofing","boot wax amazon",
 "boot wax woolworths","leather boot wallet","leather boot men","leather boot repair near me",
 "best boot wax","winter boot care","how to store leather boots","how to fix cracked leather boots",
 "how to wax a canvas jacket","sno seal","obenauf's",
],
"Amazon autocomplete": [
 "leather shoe polish wax","wax shoe polish for leather","red wax shoe polish leather",
 "brown wax shoe polish leather","waterproof boot wax","boot waterproofing wax","work boot waterproof wax",
 "leather boot waterproofing wax","brown leather boot wax","waxed boot laces leather boots",
 "leather boot polish","leather boot polish kit","leather boot polish brown","leather boot polisher",
 "leather boot polish black","clear leather boot polish","leather luster boot polish",
 "leather boots polishing kit","leather boots cleaner","leather boots cleaning kit",
 "leather cleaner and conditioner for boots","leather boots cleaning","leather cleaner for boots",
 "brown leather boots cleaner","suede leather boots cleaner","leather cowboy boots cleaner",
 "black leather boots cleaning kit","wax boot laces","boot wax waterproof","boot wax kit",
 "wax polish for boots","boot wax brush","boot shine wax","boot wax applicator","red wax boot polish",
 "black boot polish wax","beeswax boot wax","beeswax boot polish","beeswax based work boot wax",
 "beeswax boot waterproofing wax","beeswax for leather boots","beeswax boot","beeswax boots",
 "beeswax boot cream","kenetrek boot wax","otter wax boot wax","wax work boot laces",
],
}

def page_text(path):
    s = open(path, encoding="utf-8").read()
    body = s.split("<body", 1)[-1]
    body = re.sub(r'<script.*?</script>', ' ', body, flags=re.S)
    body = re.sub(r'<style.*?</style>', ' ', body, flags=re.S)
    txt = re.sub(r'<[^>]+>', ' ', body)
    return re.sub(r'\s+', ' ', html.unescape(txt)).lower()

def meta_of(path):
    s = open(path, encoding="utf-8").read()
    t = re.search(r'<title>(.*?)</title>', s, re.S).group(1)
    d = re.search(r'name="description" content="(.*?)"', s).group(1)
    h1 = re.findall(r'<h1[^>]*>(.*?)</h1>', s, re.S)
    h2 = re.findall(r'<h2[^>]*>(.*?)</h2>', s, re.S)
    kw = re.findall(r'"keywords": "(.*?)"', s)
    clean = lambda x: re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',x))).lower()
    return (clean(t)+" "+clean(d)+" "+" ".join(clean(x) for x in h1+h2)+" "+" ".join(clean(x) for x in kw))

pages = {}
for f in ["index.html","blog/index.html"]+sorted(glob.glob("blog/*/index.html")):
    pages[f] = (page_text(f), meta_of(f))

rows=[]
for group, phrases in TARGETS.items():
    for p in phrases:
        exact = [f for f,(t,m) in pages.items() if p in t]
        prom  = [f for f,(t,m) in pages.items() if p in m]          # in title/desc/H1/H2/keywords
        words = p.split()
        partial = [f for f,(t,m) in pages.items() if all(w in t for w in words)]
        rows.append((group,p,exact,prom,partial))

strong = [r for r in rows if r[3]]
exact  = [r for r in rows if r[2] and not r[3]]
part   = [r for r in rows if not r[2] and r[4]]
gap    = [r for r in rows if not r[2] and not r[4]]

print(f"phrases tested: {len(rows)}")
print(f"  targeted (phrase in a title/description/heading/keywords): {len(strong)}")
print(f"  present verbatim in body copy only: {len(exact)}")
print(f"  all words present, phrase not verbatim: {len(part)}")
print(f"  NOT COVERED: {len(gap)}")
if gap:
    print("\ngaps:")
    for g in gap: print("   -", g[1])
if part:
    print("\nword-level only (no verbatim phrase):")
    for g in part: print("   -", g[1])

open("/home/claude/gen/_audit.json","w").write(json.dumps(
    {"rows":[[g,p,e,pr,pa] for g,p,e,pr,pa in rows]}, indent=1))
