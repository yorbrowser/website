#!/usr/bin/env python3
"""Checks dist/ after build.py: titles, descriptions, headings, links, anchors, languages and structured data."""
import json, pathlib, re, sys
from html.parser import HTMLParser
D = pathlib.Path(__file__).parent / "dist"; SITE = "https://yorbrowser.com"; bad = []
class P(HTMLParser):
    def __init__(s): super().__init__(); s.tags = []; s.text = ""; s.data = {}; s.now = None
    def handle_starttag(s, t, a): a = dict(a); s.tags.append((t, a)); s.now = (t, a)
    def handle_endtag(s, t): s.now = None
    def handle_data(s, d):
        if s.now and s.now[0] == "title" and "title" not in s.data: s.data["title"] = d
        if s.now and s.now[1].get("type") == "application/ld+json": s.data["ld"] = d
pages = {}
for f in sorted(D.rglob("*.html")):
    p = P(); p.feed(f.read_text()); u = "/" + str(f.relative_to(D))[:-5]; pages["/" if u == "/index" else u] = p
find = lambda p, t, **k: [a for x, a in p.tags if x == t and all(a.get(n.rstrip("_")) == v for n, v in k.items())]
seen = {}
for u, p in pages.items():
    say = lambda m: bad.append(f"{u}: {m}")
    title = p.data.get("title", ""); desc = (find(p, "meta", name="description") or [{}])[0].get("content", "")
    if not 5 < len(title) <= 65: say(f"title of {len(title)}: {title}")
    for what in (title, desc):
        if what in seen: say(f"the same words as {seen[what]}")
        seen[what] = u
    if "404" not in u:
        if not 110 <= len(desc) <= 160: say(f"description of {len(desc)}")
        if (find(p, "link", rel="canonical") or [{}])[0].get("href") != SITE + u: say("canonical")
        alts = {a["hreflang"]: a["href"] for a in find(p, "link", rel="alternate")}
        if set(alts) != {"en", "fr", "x-default"} or SITE + u not in alts.values(): say("hreflang")
        for l, h in alts.items():
            q = pages.get(h.removeprefix(SITE)); back = q and [a["href"] for a in find(q, "link", rel="alternate")]
            if not q or SITE + u not in back: say(f"{h} doesn't point back")
        types = [x["@type"] for x in json.loads(p.data["ld"])["@graph"]]
        if "WebPage" not in types: say("structured data")
    if len(find(p, "h1")) != 1: say("h1")
    level = 1
    for t, _ in p.tags:
        if re.fullmatch("h[2-6]", t):
            if int(t[1]) > level + 1: say(f"{t} after h{level}")
            level = int(t[1])
    ids = [a["id"] for _, a in p.tags if "id" in a]
    if len(ids) != len(set(ids)): say(f"twice the same id: {sorted({i for i in ids if ids.count(i) > 1})}")
    for t, a in p.tags:
        if t == "img" and ("alt" not in a or not a.get("width")): say(f"image {a.get('src')}")
        for v in [a.get("href"), a.get("src"), *[x.split()[0] for x in a.get("srcset", "").split(", ") if x]]:
            if not v or v.startswith(("https://", "data:")): continue
            path, _, hash = v.partition("#"); path = path.split("?")[0] or u
            if path in pages:
                if hash and hash not in [b.get("id") for _, b in pages[path].tags]: say(f"no anchor {v}")
            elif not (D / path.lstrip("/")).is_file(): say(f"no {v}")
    if "{{" in (D / ("index" if u == "/" else u.lstrip("/") + "")).with_suffix(".html").read_text(): say("a gap left in the text")
for u in ("/shortcuts", "/fr/raccourcis"):
    if len([1 for t, a in pages[u].tags if t == "tr"]) < 10: bad.append(f"{u}: the list of shortcuts is missing")
out = sorted({a["href"] for p in pages.values() for t, a in p.tags if t == "a" and a.get("href", "").startswith("https://")})
print(*bad, sep="\n"); print(f"{len(pages)} pages, {len(bad)} faults"); (pathlib.Path("/dev/stdout") if "--links" in sys.argv else pathlib.Path("/dev/null")).write_text("\n".join(out) + "\n")
sys.exit(bool(bad))
