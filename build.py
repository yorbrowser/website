#!/usr/bin/env python3
"""Builds the site into dist/: every page in English and French, the sitemap, and the server's configuration."""
import base64, gzip, hashlib, html, json, pathlib, re, shutil, sys
import data as D
from data import SITE, REPO, DISCORD, SOCIAL, FILES, BASE
from pages import PAGES, T

HERE = pathlib.Path(__file__).parent
OUT = HERE / "dist"
e = html.escape
SRC = lambda n: (HERE / "static" / n).read_bytes()
stamp = lambda n: f"/{n}?v={hashlib.sha256(SRC(n)).hexdigest()[:8]}"
DC = '<svg viewBox="0 0 640 512" fill="currentColor" aria-hidden="true"><path d="M524.531 69.836a1.5 1.5 0 0 0-.764-.7A485.065 485.065 0 0 0 404.081 32.03a1.816 1.816 0 0 0-1.923.91 337.461 337.461 0 0 0-14.9 30.6 447.848 447.848 0 0 0-134.426 0 309.541 309.541 0 0 0-15.135-30.6 1.89 1.89 0 0 0-1.924-.91A483.689 483.689 0 0 0 116.085 69.137a1.712 1.712 0 0 0-.788.676C39.068 183.651 18.186 294.69 28.43 404.354a2.016 2.016 0 0 0 .765 1.375A487.666 487.666 0 0 0 176.02 479.918a1.9 1.9 0 0 0 2.063-.676A348.2 348.2 0 0 0 208.12 430.4a1.86 1.86 0 0 0-1.019-2.588 321.173 321.173 0 0 1-45.868-21.853 1.885 1.885 0 0 1-.185-3.126c3.082-2.309 6.166-4.711 9.109-7.137a1.819 1.819 0 0 1 1.9-.256c96.229 43.917 200.41 43.917 295.5 0a1.812 1.812 0 0 1 1.924.233c2.944 2.426 6.027 4.851 9.132 7.16a1.884 1.884 0 0 1-.162 3.126 301.407 301.407 0 0 1-45.89 21.83 1.875 1.875 0 0 0-1 2.611 391.055 391.055 0 0 0 30.014 48.815 1.864 1.864 0 0 0 2.063.7A486.048 486.048 0 0 0 610.7 405.729a1.882 1.882 0 0 0 .765-1.352C623.729 277.594 590.933 167.465 524.531 69.836ZM222.491 337.58c-28.972 0-52.844-26.587-52.844-59.239S193.056 219.1 222.491 219.1c29.665 0 53.306 26.82 52.843 59.239 0 32.652-23.41 59.239-52.843 59.239Zm195.38 0c-28.971 0-52.843-26.587-52.843-59.239S388.437 219.1 417.871 219.1c29.667 0 53.307 26.82 52.844 59.239 0 32.652-23.177 59.239-52.844 59.239Z"/></svg>'
GH = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 1.8a10.4 10.4 0 0 0-3.3 20.3c.5.1.7-.2.7-.5v-1.9c-2.9.6-3.5-1.2-3.5-1.2-.5-1.2-1.2-1.5-1.2-1.5-.9-.7.1-.7.1-.7 1 .1 1.6 1.1 1.6 1.1.9 1.6 2.5 1.1 3 .9.1-.7.4-1.1.7-1.4-2.3-.3-4.7-1.2-4.7-5.1 0-1.1.4-2.1 1.1-2.8-.1-.3-.5-1.3.1-2.8 0 0 .9-.3 2.9 1.1a9.8 9.8 0 0 1 5.2 0c2-1.4 2.9-1.1 2.9-1.1.6 1.5.2 2.5.1 2.8.7.7 1.1 1.7 1.1 2.8 0 4-2.4 4.8-4.7 5.1.4.3.7 1 .7 1.9v2.8c0 .3.2.6.7.5A10.4 10.4 0 0 0 12 1.8Z"/></svg>'
WIN = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M3 5.2 10.6 4v7.6H3zM11.8 3.8 21 2.4v9.2h-9.2zM3 12.6h7.6v7.6L3 19zM11.8 12.6H21v9.2l-9.2-1.4z"/></svg>'
TUX = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2.5" y="4" width="19" height="16" rx="3.5"/><path d="m7 9.5 3 2.5-3 2.5M12.5 15H17"/></svg>'
LENS = '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="8.5" cy="8.5" r="5.5"/><path d="m13 13 4.5 4.5"/></svg>'
MENU = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 8.5h16M4 15.5h16" stroke-linecap="round"/></svg>'
GLYPH = {  # The little squares beside the tabs, drawn as the sites' icons in the app's pictures.
    "home": ("#103ddf", '<path d="M14 31 32 16l18 15M20 28v20h24V28"/>'), "features": ("#7948cf", '<path d="M20 15v34M32 15v20M44 15v28" stroke-width="8"/>'),
    "compare": ("#15162c", '<rect x="13" y="16" width="16" height="32" rx="4"/><rect x="36" y="16" width="16" height="32" rx="4"/>'),
    "arc-windows": ("#1677d2", '<path d="M16 18h13v13H16zM35 18h13v13H35zM16 36h13v12H16zM35 36h13v12H35z" fill="#fff" stroke="none"/>'),
    "arc-mac": ("#7c7f95", '<rect x="13" y="16" width="38" height="25" rx="5"/><path d="M24 50h16"/>'), "arc-linux": ("#2b2f45", '<path d="m18 22 11 10-11 10M34 44h13"/>'), "move": ("#d9379f", '<path d="M14 32h32M34 19l13 13-13 13"/>'),
    "keys": ("#0b6a5c", '<rect x="11" y="19" width="42" height="26" rx="6"/><path d="M22 37h20"/>'), "download": ("#103ddf", '<path d="M32 14v26M20 30l12 12 12-12M18 50h28"/>'),
    "tiling": ("#0f8f7a", '<path d="M16 18h32v28H16zM30 18v28M30 32h18"/>'),
    "faq": ("#e29a00", '<path d="M23 25c0-13 19-12 19-1 0 7-10 7-10 14M32 47v1"/>'), "news": ("#d3336b", '<path d="M18 20h28M18 32h28M18 44h16"/>'),
    "arc-end": ("#b3261e", '<circle cx="32" cy="32" r="18"/><path d="M32 21v12l8 5"/>'), "legal": ("#5a5e78", '<path d="M32 14v35M20 49h24M15 22h34M15 22l-5 13h11zM49 22l-6 13h11z" stroke-width="4"/>'),
    "privacy": ("#1f9d6b", '<path d="M32 13 48 19v13c0 10-7 16-16 20-9-4-16-10-16-20V19z"/>'),
}
glyph = lambda k: f'<svg viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="15" fill="{GLYPH[k][0]}"/><g fill="none" stroke="#fff" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round">{GLYPH[k][1]}</g></svg>'

mark = re.sub(r"<title>.*?</title>|\n", "", (HERE / "mark.svg").read_text()).replace(' xmlns="http://www.w3.org/2000/svg" width="64" height="64"', "")
defs = re.search(r"<defs>.*?</defs>", mark, re.S)[0]
part = {k: re.search(rf'<path id="{k}" d="([^"]+)"', mark)[1] for k in ("keyline", "left", "right", "stem")}
# Under the stem, the arms end round, so that they are whole when they part.
part["left"] = part["left"].replace("32 21Z", "32 21C37 23.2 40 27.1 40 32.5Q38 36.6 32 37Z"); part["right"] = part["right"].replace("32 21Z", "32 21C27 23.2 24 27.1 24 32.5Q26 36.6 32 37Z")
FROM = {"left": (-46, -30), "right": (46, -30), "stem": (0, 52)}
def pieces(uid):
    """The logo in its three pieces, each with its share of the white edge, so that they can part."""
    d = re.sub(r'id="(\w+)"', rf'id="{uid}\1"', defs)
    fill = {"left": "blue", "right": "pink", "stem": "violet"}
    seg = lambda k, inner: f'<g class="seg" style="--x:{FROM[k][0]};--y:{FROM[k][1]}">{inner}</g>'
    return d + "".join(seg(k, f'<path d="{part[k]}" fill="#fff" stroke="#fff" stroke-width="4" stroke-linejoin="round"/>') for k in FROM) + "".join(seg(k, f'<path d="{part[k]}" fill="url(#{uid}{fill[k]})"/>') for k in FROM)
def small(uid):
    """In the bar the white edge is thicker, without its grey line: at this size it would be lost."""
    d = re.sub(r'id="(\w+)"', rf'id="{uid}\1"', defs)
    return f'<svg viewBox="-1 -2 66 67" aria-hidden="true">{d}<path d="{part["keyline"]}" fill="#fff" stroke="#fff" stroke-width="4" stroke-linejoin="round"/>' + "".join(f'<path d="{part[k]}" fill="url(#{uid}{c})"/>' for k, c in (("left", "blue"), ("right", "pink"), ("stem", "violet"))) + "</svg>"
bigy = lambda uid: f'<svg class="bigy" viewBox="0 0 64 64" aria-hidden="true">{pieces(uid)}</svg>'
# The loading screen draws the Y: each part shows where its line has passed.
LINES = {"left": "M13 11C14.3 22 21 29 32 29", "right": "M51 11C49.7 22 43 29 32 29", "stem": "M32 29V53"}
line = lambda k, w: f'<path class="draw{" last" if k == "stem" else ""}" pathLength="1" d="{LINES[k]}" fill="none" stroke="#fff" stroke-width="{w}" stroke-linecap="round"/>'
MASKS = "".join(f'<mask id="m{k}" maskUnits="userSpaceOnUse" x="-20" y="-20" width="104" height="104">{line(k, 17.5)}</mask>' for k in LINES) + f'<mask id="medge" maskUnits="userSpaceOnUse" x="-20" y="-20" width="104" height="104">{"".join(line(k, 23) for k in LINES)}</mask>'
LOAD = f'<div id="load" aria-hidden="true"><svg viewBox="-40 -40 144 144"><defs>{MASKS}</defs>{re.sub(r'id="([a-z]+)"', r'id="l\1"', defs)}<path class="hole" fill-rule="evenodd" d="M-900-900H1000V1000H-900Z{part["keyline"]}"/><path class="under" d="{part["keyline"]}"/><g class="all"><path mask="url(#medge)" d="{part["keyline"]}" fill="#fff"/>{"".join(f'<path mask="url(#m{k})" d="{part[k]}" fill="url(#l{c})"/>' for k, c in (("left", "blue"), ("right", "pink"), ("stem", "violet")))}</g></svg></div>'

BOOT = """(()=>{const d=document.documentElement,k="space";let s;try{s=localStorage.getItem(k)}catch{}d.dataset.space=["blue","pink","violet","forest","night"].includes(s)?s:matchMedia("(prefers-color-scheme:dark)").matches?"night":"blue";if(!matchMedia("(prefers-reduced-motion:reduce)").matches){d.classList.add("anim");const n=performance.getEntriesByType("navigation")[0]?.type;if(!location.hash&&(n==="reload"||n!=="back_forward"&&!document.referrer.startsWith(location.origin))){d.classList.add("loading");setTimeout(()=>d.classList.remove("loading"),1500)}}})()"""

def url(key, lang): return PAGES[key][lang]["url"]
def link(m, lang, key=None):
    """{{home}} in a page's text is the address of that page, in its language."""
    k = m[1]
    if k in PAGES: return url(k, lang)
    if k.startswith("file:"): return BASE + FILES[k[5:]][0]
    if k.startswith("name:"): return FILES[k[5:]][0]
    if k.startswith("mb:"): return f"{FILES[k[3:]][1]} {'Mo' if lang == 'fr' else 'MB'}"
    if k.startswith("shot:"): return shot(*k[5:].split("|"), lang=lang)
    if k == "table": return table(lang)
    if k == "keylist": return keys(lang)
    if k in ("qa", "homefaq"): return faq(PAGES[key][lang]["qa"])
    if k.startswith("get"): return get(lang, k[3:])
    if k.startswith("bigy"): return bigy(k)
    return {"repo": REPO, "version": D.VERSION, "alpha": D.ALPHA, "tag": D.TAG, "win": WIN, "tux": TUX, "lens": LENS, "sums": BASE + "SHA256SUMS", "release": f"{REPO}/releases/tag/{D.TAG}"}.get(k) or glyph(k[2:])
def fill(s, lang, key=None):
    for _ in range(3): s = re.sub(r"\{\{([^{}]+)\}\}", lambda m: link(m, lang, key), s)
    return s
def shot(name, alt, lazy="lazy", space="", lang="en"):
    pri = ' fetchpriority="high"' if lazy == "eager" else ""
    return f'<figure class="shot"{f" data-space={space}" if space else ""}><img src="/img/{name}-1400.webp" srcset="/img/{name}-800.webp 800w, /img/{name}-1400.webp 1400w, /img/{name}-2400.webp 2400w" sizes="(max-width: 900px) 92vw, 1000px" width="2400" height="1500" alt="{e(alt)}" loading="{lazy}" decoding="async"{pri}></figure>'
def get(lang, more=""):
    t = T[lang]
    return f'<a class="btn{more}" data-get href="{url("download", lang)}" data-windows="{BASE + FILES["win"][0]}" data-linux="{url("download", lang)}#linux" data-windows-text="{t["getwin"]}" data-linux-text="{t["getlin"]}"><svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 3v10M5.5 9 10 13.5 14.5 9M4 17h12"/></svg><span>{t["get"]}</span></a>'
def table(lang):
    i = lang == "fr"; words = T[lang]["state"]; out = ""
    cell = lambda s, note=None: f'<span class="{dict(y="yes", p="part", n="no")[s]}">{note[i] if note else words[s]}</span>'
    for title, rows in D.TABLE:
        out += f'<h2 id="{slug(title[0])}">{title[i]}</h2><div class="tw" tabindex="0" role="region" aria-label="{title[i]}"><table><thead><tr><th scope="col"><span class="sr">{T[lang]["feature"]}</span></th><th scope="col">Arc</th><th scope="col">Yor</th></tr></thead><tbody>' + "".join(f'<tr><th scope="row">{n[i]}</th><td>{cell(a)}</td><td>{cell(y, note)}</td></tr>' for n, a, y, note in rows) + "</tbody></table></div>"
    return out
def keys(lang):
    return f'<div class="tw" tabindex="0" role="region" aria-label="{T[lang]["keys"]}"><table class="keys"><thead><tr><th scope="col">{T[lang]["keys"]}</th><th scope="col">{T[lang]["does"]}</th></tr></thead><tbody>' + "".join(f'<tr><td>{" ".join(x if x == "…" else f"<kbd>{x}</kbd>" for x in k.split())}</td><td>{fr if lang == "fr" else en}</td></tr>' for k, en, fr in D.KEYS) + "</tbody></table></div>"
def faq(qa): return '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div>{a}</div></details>" for q, a in qa) + "</div>"
slug = lambda s: re.sub(r"[^a-z]+", "-", s.lower()).strip("-")
strip = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()

def schema(key, lang):
    p, t = PAGES[key][lang], T[lang]; here = SITE + p["url"]
    graph = [
        {"@type": "Organization", "@id": f"{SITE}/#org", "name": "Yor Browser", "alternateName": ["Yor", "yorbrowser"], "url": f"{SITE}/", "logo": {"@type": "ImageObject", "url": f"{SITE}/img/icon-512.png", "width": 512, "height": 512}, "sameAs": ["https://github.com/yorbrowser", REPO, DISCORD, *(u for _, u in SOCIAL)]},
        {"@type": "WebSite", "@id": f"{SITE}/#site", "name": "Yor Browser", "alternateName": ["Yor", "yorbrowser", "yorbrowser.com"], "url": f"{SITE}/", "inLanguage": ["en", "fr"], "publisher": {"@id": f"{SITE}/#org"}},
        {"@type": "WebPage", "@id": here, "url": here, "name": p["title"], "description": p["desc"], "inLanguage": lang, "isPartOf": {"@id": f"{SITE}/#site"}, "dateModified": D.BUILT},
    ]
    if key in ("home", "download", "arc-windows", "arc-linux"):
        graph.append({"@type": "SoftwareApplication", "@id": f"{SITE}/#app", "name": "Yor Browser", "alternateName": "Yor", "description": t["app"], "applicationCategory": "BrowserApplication", "operatingSystem": "Windows 10, Windows 11, Linux", "processorRequirements": "x86-64", "softwareVersion": D.VERSION, "datePublished": D.DATE, "downloadUrl": f"{SITE}{url('download', lang)}", "license": "https://opensource.org/license/mit", "isAccessibleForFree": True, "screenshot": f"{SITE}/img/home-1400.webp", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}, "publisher": {"@id": f"{SITE}/#org"}})
    if key != "home":
        graph.append({"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Yor", "item": SITE + url("home", lang)}, {"@type": "ListItem", "position": 2, "name": p["tab"], "item": here}]})
    if p.get("qa"):
        graph.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": strip(q), "acceptedAnswer": {"@type": "Answer", "text": strip(fill(a, lang))}} for q, a in p["qa"]]})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")

ARC = ("arc-end", "arc-windows", "arc-linux", "arc-mac", "move")
PINNED, TODAY = ("home", "features", "compare", "arc-end", "arc-windows", "arc-linux", "arc-mac", "move", "keys"), ("faq", "news", "privacy", "legal")
def page(key, lang):
    p, t = PAGES[key][lang], T[lang]; other = "fr" if lang == "en" else "en"; real = key != "404"
    row = lambda k: f'<li><a class="row" href="{url(k, lang)}"{" aria-current=page" if k == key else ""}>{glyph(k)}{PAGES[k][lang]["tab"]}</a></li>'
    menu = lambda name, keys, pic: f'<details><summary>{name}</summary><div class="drop"><ul>{"".join(f"""<li><a href="{url(k, lang)}"{" aria-current=page" if k == key else ""}>{glyph(k)}<span><b>{PAGES[k][lang]["tab"]}</b>{t["about"][k]}</span></a></li>""" for k in keys)}</ul><img src="/img/{pic}-800.webp" width="800" height="500" alt="" loading="lazy" decoding="async"></div></details>'
    plain = lambda k: f'<a href="{url(k, lang)}"{" aria-current=page" if k == key else ""}>{PAGES[k][lang]["tab"]}</a>'
    spaces = "".join(f'<button type="button" data-to="{k}" style="--c:{c}" title="{n}" aria-label="{t["wear"]} {n}" aria-pressed="false"><i></i></button>' for k, c, n in zip(("blue", "pink", "violet", "forest", "night"), ("#103ddf", "#f660c8", "#7948cf", "#218b74", "#15162c"), t["spaces"]))
    find = "".join(f'<li><a class="res" href="{url(k, l)}" data-find="{e(PAGES[k][l]["tab"] + " " + PAGES[k][l]["title"])}">{glyph(k)}{PAGES[k][l]["tab"]}<span>{t["goto"] if l == lang else T[l]["name"]}</span></a></li>' for l in (lang,) for k in (*PINNED, "download", *TODAY)) + f'<li><a class="res" href="{REPO}" data-find="GitHub source code issues bug">{GH}GitHub<span>{t["goto"]}</span></a></li>'
    alt = "".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{url(key, l)}">' for l in ("en", "fr")) + f'<link rel="alternate" hreflang="x-default" href="{SITE}{url(key, "en")}">' if real else ""
    title, desc, intro = (fill(p[k], lang) for k in ("title", "desc", "intro"))
    head = f"""<!doctype html>
<html lang="{lang}" data-space="blue">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(p["title"])}</title>
<meta name="description" content="{e(p["desc"])}">
{f'<link rel="canonical" href="{SITE}{p["url"]}">' if real else '<meta name="robots" content="noindex">'}{alt}
<meta property="og:type" content="website"><meta property="og:site_name" content="Yor Browser"><meta property="og:title" content="{e(p["title"])}"><meta property="og:description" content="{e(p["desc"])}"><meta property="og:url" content="{SITE}{p["url"]}"><meta property="og:image" content="{SITE}/img/og-{lang}.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{e(t["og"])}"><meta property="og:locale" content="{t["locale"]}"><meta property="og:locale:alternate" content="{T[other]["locale"]}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#9db6ff">
<link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="/fonts/gabarito.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="/fonts/inter.woff2" as="font" type="font/woff2" crossorigin>
<script>{BOOT}</script>
<link rel="stylesheet" href="{stamp("style.css")}">
<script src="{stamp("site.js")}" defer></script>
<script defer src="{D.STATS}/script.js" data-website-id="{D.SITE_ID}" data-domains="yorbrowser.com" data-do-not-track="true"></script>
<script type="application/ld+json">{schema(key, lang) if real else "{}"}</script>
</head>
<body>
{LOAD}
<a class="skip" href="#page">{t["skip"]}</a>
<header class="top"><div class="brand"><a href="{url("home", lang)}">{small("t")}Yor</a></div>
<nav aria-label="{t["nav"]}"><i class="glide"></i>{menu(t["product"], ("features", "keys", "news"), "commandbar")}{menu(t["arc"], ARC, "split")}{plain("compare")}{plain("faq")}</nav>
<button type="button" class="addr" data-ask>{LENS.replace("<svg", '<svg width="14" height="14"')}<span>yorbrowser.com<b>{p["url"] if len(p["url"]) > 1 else ""}</b><i class="sr"> · {t["find"]}</i></span><small>Ctrl K</small><i class="read"></i></button>
<a class="ico" href="{url(key, other)}" hreflang="{other}" lang="{other}" aria-label="{other.upper()}, {T[other]["name"]}">{other.upper()}</a><a class="ico" href="{REPO}" aria-label="GitHub" title="GitHub">{GH}</a><a class="ico" href="{DISCORD}" aria-label="Discord" title="Discord">{DC}</a>
<a class="get" href="{url("download", lang)}">{t["getit"]}</a><button type="button" id="menu" aria-expanded="false" aria-controls="side" aria-label="{t["menu"]}">{MENU}</button></header>
<div class="veil"></div>
<div class="frame" aria-hidden="true"></div>
<div class="side" id="side" role="region" aria-label="{t["links"]}">
<div class="brand"><a href="{url("home", lang)}">{small("s")}Yor</a><a class="lang" href="{url(key, other)}" hreflang="{other}" lang="{other}">{T[other]["name"]}</a></div>
<nav aria-label="{t["links"]}"><ul>{"".join(map(row, PINNED))}</ul><hr><ul>{row("download")}{"".join(map(row, TODAY))}<li><a class="row" href="{REPO}">{GH}GitHub</a></li><li><a class="row" href="{DISCORD}">{DC}Discord</a></li></ul></nav>
</div>
<main id="page" tabindex="-1">
"""
    foot = f"""</main>
<footer><div class="wrap foot"><p>{fill(t["foot"], lang)}</p><div class="dock" role="group" aria-label="{t["dock"]}">{spaces}</div><ul>{"".join(f'<li><a href="{url(k, lang)}">{PAGES[k][lang]["tab"]}</a></li>' for k in ("download", "features", "compare", *ARC, "keys", "faq", "support", "privacy", "legal", "news"))}<li><a href="{REPO}">GitHub</a></li><li><a href="{DISCORD}">Discord</a></li>{"".join(f'<li><a href="{u}" rel="me">{n}</a></li>' for n, u in SOCIAL)}<li><a href="{REPO}/issues">{t["bug"]}</a></li></ul></div></footer>
<dialog class="k" aria-label="{t["find"]}"><input type="text" placeholder="{t["ask"]}" aria-label="{t["find"]}" autocomplete="off" spellcheck="false"><ul>{find}</ul></dialog>
</body></html>"""
    curl = lambda x: re.sub(r"(?<=[^\W\d_])'(?=[^\W\d_])", "\u2019", x)
    body = p["body"]
    if p.get("h1"):
        crumb = f'<nav class="crumb" aria-label="{t["crumb"]}"><a href="{url("home", lang)}">Yor</a> / {p["tab"]}</nav>' if real else ""
        body = f'<div class="head"><div class="wrap">{crumb}<h1>{p["h1"]}</h1><p>{intro}</p></div>{bigy("h")}</div><div class="wrap prose">{body}</div>'
    return re.sub(r"(<script.*?</script>|<[^>]*>)|([^<]+)", lambda m: m[1] or curl(m[2]), head + fill(body, lang, key) + foot, flags=re.S)

def llms():
    """The site in one text, for the programs that read rather than look: llmstxt.org. Made of the pages' own words."""
    line = lambda k: f"- [{PAGES[k]['en']['title']}]({SITE}{PAGES[k]['en']['url']}): {PAGES[k]['en']['desc']}"
    qa = "\n\n".join(f"### {strip(q)}\n{strip(fill(a, 'en'))}" for q, a in PAGES["faq"]["en"]["qa"])
    return f"""# Yor Browser

> {T["en"]["app"]}

- Website: {SITE}
- Source code: {REPO} (MIT licence)
- Current version: {D.VERSION}, {D.DATE}
- Systems: Windows 10 and 11, Linux (.deb, .rpm, Arch package, AppImage), 64-bit Intel or AMD
- Price: free, no account
- Engine: Chromium
- Origin: an unofficial fork of Cra, Victor Kildahl's open-source browser for Mac. Not made by The Browser Company, and not related to Tor Browser

## Pages
{chr(10).join(line(k) for k in PAGES if k not in ("404", "legal"))}

## Questions
{qa}
"""

def main():
    if OUT.exists(): shutil.rmtree(OUT)
    shutil.copytree(HERE / "static", OUT)
    urls = ""
    for key, both in PAGES.items():
        for lang in ("en", "fr"):
            u = both[lang]["url"]; f = OUT / ((u + "index.html" if u.endswith("/") else u + ".html").lstrip("/"))
            f.parent.mkdir(parents=True, exist_ok=True); f.write_text(page(key, lang))
            if key != "404": urls += f"<url><loc>{SITE}{u}</loc><lastmod>{D.BUILT}</lastmod>" + "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{SITE}{both[x]["url"]}"/>' for l, x in (("en", "en"), ("fr", "fr"), ("x-default", "en"))) + "</url>\n"
    (OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n{urls}</urlset>\n')
    (OUT / "llms.txt").write_text(llms())
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    (OUT / "site.webmanifest").write_text(json.dumps({"name": "Yor Browser", "short_name": "Yor", "icons": [{"src": "/img/icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "/img/icon-512.png", "sizes": "512x512", "type": "image/png"}], "theme_color": "#9db6ff", "background_color": "#ffffff", "start_url": "/", "display": "browser"}))
    sha = base64.b64encode(hashlib.sha256(BOOT.encode()).digest()).decode()
    (HERE / "nginx.conf").write_text((HERE / "nginx.conf.in").read_text().replace("@BOOT@", sha))
    for f in OUT.rglob("*"):
        if f.suffix in (".html", ".css", ".js", ".svg", ".xml", ".txt", ".webmanifest"): (f.parent / (f.name + ".gz")).write_bytes(gzip.compress(f.read_bytes(), 9, mtime=0))
    print(f"{len(PAGES) * 2} pages")
if __name__ == "__main__": sys.exit(main())
