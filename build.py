#!/usr/bin/env python3
"""coconutfertilizer.in static build: python3 build.py -> dist/ (+ docs/media-inventory.csv).

Skeleton stage: every page except the home page is a DRAFT placeholder. Draft pages carry noindex, stay out of the
sitemap and contain NO agronomy facts, doses or prices. Facts arrive only after the reviewed research file is in.
Set status="live" on a page in pages.py once its content has a named reviewer."""
import csv, html, json, os, shutil
from urllib.parse import quote

SITE = "https://coconutfertilizer.in"
ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, "dist")
GTM_ID = "GTM-PDZCCQXJ"
GA_ID = "G-S7D0QKBY6W"
WA = "919978791167"
PHONE = "+91 99787 91167"
TODAY = "2026-11-28"
esc = html.escape
SITEMAP, MEDIA = [], []

LEAF = ('<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 30c0-9 1-16 9-24-9 2-14 8-15 15" fill="none" stroke="#6D9B61" stroke-width="2.6" stroke-linecap="round"/>'
        '<path d="M10 21c-4-3-6-8-5-15 5 3 8 8 9 14" fill="#347A50"/></svg>')
ICON = {
    "home": '<svg viewBox="0 0 24 24"><path d="M3 11l9-8 9 8M5 10v10h14V10"/></svg>',
    "diag": '<svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="M21 21l-5-5"/></svg>',
    "calc": '<svg viewBox="0 0 24 24"><rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 12h2M14 12h2M8 16h2M14 16h2"/></svg>',
    "farm": '<svg viewBox="0 0 24 24"><path d="M12 21V9M12 9c0-4 3-6 7-6 0 4-3 6-7 6zM12 13c0-3-2-5-6-5 0 3 2 5 6 5z"/></svg>',
    "ask": '<svg viewBox="0 0 24 24"><path d="M4 5h16v11H9l-5 4z"/></svg>',
}

from pages import PAGES, HOME_PROBLEMS, HOME_TOOLS, JOURNEY, BENTO, NAV, BOTTOM
import page_calc
import article
import content_whitefly, content_buttons, content_smallnuts, content_noflower, content_slowgrowth, content_yellow, content_biostim, content_organic, content_fruitset, content_budrot, content_rootwilt, content_rpw, content_mite, content_varieties, content_spacing
ARTICLES = [content_fruitset, content_whitefly, content_buttons, content_smallnuts, content_noflower, content_slowgrowth, content_yellow, content_biostim, content_organic, content_budrot, content_rootwilt, content_rpw, content_mite, content_varieties, content_spacing]

BUILT_PAGES = {page_calc.PATH} | {a.PATH for a in ARTICLES}   # paths with a real content builder; everything else in PAGES is a draft placeholder


def wa(text):
    return f"https://wa.me/{WA}?text={quote(text)}"


def media(kind, page, subject, orient="landscape", framing="", caption="", prio="P2"):
    pid = f"{'IMG' if kind == 'image' else 'VID'}-{len(MEDIA) + 1:03d}"
    MEDIA.append([pid, page, subject, orient, framing, caption, "en", "Photo" if kind == "image" else "Video", prio])
    label = "IMAGE PLACEHOLDER" if kind == "image" else "VIDEO PLACEHOLDER"
    return (f'<div class="media-placeholder media-placeholder--{kind}" data-id="{pid}"><span>{label}</span>'
            f'<small>{esc(subject)}</small></div>')


def shell(path, title, desc, body, crumbs=None, live=False, schemas=None, scripts=""):
    nav = "".join(f'<a href="{h}"{" aria-current=page" if h == path else ""}>{esc(t)}</a>' for h, t in NAV)
    bot = "".join(f'<a href="{h}"{" aria-current=page" if h == path else ""}>{ICON[i]}<span>{esc(t)}</span></a>' for h, t, i in BOTTOM)
    sch = list(schemas or [])
    crumbh = ""
    if crumbs:
        crumbh = '<p class="crumb">' + " / ".join(f'<a href="{h}">{esc(t)}</a>' for h, t in crumbs) + f" / {esc(title.split('|')[0].strip())}</p>"
        items = [{"@type": "ListItem", "position": i + 1, "name": t, "item": SITE + h} for i, (h, t) in enumerate(crumbs)]
        items.append({"@type": "ListItem", "position": len(items) + 1, "name": title.split("|")[0].strip(), "item": SITE + path})
        sch.append({"@type": "BreadcrumbList", "itemListElement": items})
    ld = "".join(f'<script type="application/ld+json">{json.dumps(dict({"@context": "https://schema.org"}, **s), ensure_ascii=False)}</script>' for s in sch)
    robots = "" if live else '<meta name="robots" content="noindex,nofollow">'
    fonts = "https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Manrope:wght@700;800&display=swap"
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><link rel="canonical" href="{SITE}{path}">{robots}
<meta property="og:type" content="website"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{SITE}{path}"><meta property="og:site_name" content="CoconutFertilizer.in"><meta property="og:locale" content="en_IN">
<meta name="theme-color" content="#174B36"><link rel="icon" href="/icon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<script src="/gtm-init.js" async></script><script src="/ga-init.js" async></script><link rel="stylesheet" href="{fonts}"><link rel="stylesheet" href="/styles.css?v={TODAY}">{ld}
</head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="container"><a class="brand" href="/">{LEAF}CoconutFertilizer.in</a><nav class="nav" aria-label="Main">{nav}</nav></div></header>
<main id="main">{crumbh and '<div class="container">' + crumbh + '</div>'}{body}</main>
<footer class="foot"><div class="container"><div class="grid">
<div><b>CoconutFertilizer.in</b>A free coconut farming guide for Indian farmers, by <a href="https://www.gujaratbio.com/">Gujarat Bio Organics Pvt. Ltd.</a>, Bhavnagar, Gujarat. Working with farmers since 2006.</div>
<div><b>Grow</b><a href="/grow-coconut/">Grow coconut</a><br><a href="/varieties-and-planting/">Varieties and planting</a><br><a href="/coconut-fertilizer/">Coconut fertilizer</a><br><a href="/irrigation-and-soil/">Irrigation and soil</a></div>
<div><b>Protect and earn</b><a href="/pests-and-diseases/">Pests and diseases</a><br><a href="/harvest-and-processing/">Harvest and processing</a><br><a href="/intercropping-and-income/">Intercropping and income</a><br><a href="/market-and-schemes/">Market and schemes</a></div>
<div><b>Help</b><a href="{wa('Hello, I grow coconut. I have a question:')}" rel="nofollow">WhatsApp {PHONE}</a><br><a href="/farmer-tools/">Farmer tools</a><br><a href="/learn-and-ask/">Learn and ask an expert</a><br><a href="/about/">About this site</a><br><a href="https://www.gujaratbio.com/crops/coconut">GBO coconut page</a></div>
</div><p>General guidance from published research and official recommendations. Always follow the product label and your local KVK or state agriculture department. Results vary with soil, water, weather and care. No yield or income is guaranteed.</p></div></footer>
<nav class="bottom" aria-label="Quick">{bot}</nav>
{scripts}</body></html>"""


def write(path, text, live=False):
    out = os.path.join(DIST, path.strip("/"), "index.html") if path.endswith("/") else os.path.join(DIST, path.strip("/"))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(text)
    if live:
        SITEMAP.append(path)


def draft_page(p):
    path = p["path"]
    crumbs = [("/", "Home")] + ([(p["parent"], PAGES[p["parent"]]["nav"])] if p.get("parent") else [])
    qs = "".join(f"<li>{esc(q)}</li>" for q in p["questions"])
    tools = ""
    if p.get("tools"):
        tools = '<h2>Planned tools</h2><div class="grid g3">' + "".join(
            f'<div class="card"><span class="tag">Planned</span><h3>{esc(t)}</h3><p>Built after the reviewed research is published.</p></div>' for t in p["tools"]) + "</div>"
    kids = [c for c in PAGES.values() if c.get("parent") == path]
    rel = ""
    if kids:
        rel = '<h2>In this section</h2><div class="grid g3">' + "".join(
            f'<a class="card" href="{c["path"]}"><span class="tag">Draft</span><h3>{esc(c["nav"])}</h3><p>{esc(c["summary"])}</p></a>' for c in kids) + "</div>"
    kw = "".join(f'<span class="pill">{esc(k)}</span>' for k in p.get("keywords", []))
    m = "".join(media(k, path, s, prio=pr) for k, s, pr in p.get("media", []))
    body = f"""<div class="container reading section"><h1>{esc(p['h1'])}</h1>
<p class="lead">{esc(p['summary'])}</p>
<div class="draft"><b>Draft page.</b> This page is being built from reviewed primary sources (ICAR-CPCRI, Coconut Development Board, state agricultural universities). It holds no doses, prices or recommendations yet and is hidden from search engines until a named reviewer signs it off.</div>
<h2>This page will answer</h2><ul class="qlist">{qs}</ul>{tools}{rel}{m}
<h2>Sources and reviewer</h2><p>Sources pending. <b>Technical reviewer:</b> Gafar Laiya, Founder and CEO, Gujarat Bio Organics (sign-off pending). Each published page will show its sources, years, regional applicability and last reviewed date.</p>
{('<h2>Search topics (internal)</h2><p>' + kw + '</p>') if kw else ''}</div>"""
    write(path, shell(path, f"{p['h1']} | CoconutFertilizer.in", p["summary"], body, crumbs, live=False))


def home():
    problems = "".join(f'<a class="card problem" href="{h}"><span class="n">{i + 1}</span>{esc(t)}</a>' for i, (t, h) in enumerate(HOME_PROBLEMS))
    tools = "".join((f'<a class="card" href="{h}"><span class="tag">{st}</span><h3>{esc(t)}</h3><p>{esc(d)}</p></a>' if st in ("Beta", "Guide")
                     else f'<div class="card"><span class="tag">Coming soon</span><h3>{esc(t)}</h3><p>{esc(d)}</p></div>') for t, d, h, st in HOME_TOOLS)
    journey = "".join(f"<li>{esc(s)}</li>" for s in JOURNEY)
    bento = "".join(f'<a class="card {w}" href="{h}"><h3>{esc(t)}</h3><p>{esc(d)}</p></a>' for t, d, h, w in BENTO)
    body = f"""<section class="hero"><div class="container"><div>
<h1>Everything You Need to Grow a Better Coconut Farm.</h1>
<p class="lead">Scientific cultivation guidance, fertilizer planning, disease diagnosis, irrigation, farm economics and market information, all in one place.</p>
<div class="actions"><a class="btn btn-primary" href="/farmer-tools/">Explore farmer tools</a><a class="btn btn-ghost" href="/learn-and-ask/">Find a Farming Solution</a></div></div>
{media('image', '/', 'Wide coconut plantation landscape, natural light', prio='P1')}</div></section>
<section class="section"><div class="container"><h2>What do you need help with today?</h2><div class="grid g6">{problems}</div></div></section>
<section class="section alt"><div class="container"><h2>Farmer tools</h2><div class="grid g3">{tools}</div></div></section>
<section class="section"><div class="container"><h2>Your crop journey</h2><ol class="journey">{journey}</ol></div></section>
<section class="section alt"><div class="container"><h2>Knowledge centres</h2><div class="bento">{bento}</div></div></section>
<section class="section"><div class="container grid g2">
<div class="notice"><b>Seasonal advice.</b> Shown only when your state and season are known. Coming with the farm profile.</div>
<div class="notice"><b>Market and scheme updates.</b> Shown only with a source and a date. No stale or invented prices.</div></div></section>
<section class="section"><div class="container"><h2>Ask the coconut expert</h2><p>Questions about your palms? Send photos and details to the GBO team on WhatsApp. A verified knowledge assistant will follow once the reviewed knowledge base is ready.</p>
<div class="actions"><a class="btn btn-primary" href="{wa('Hello, I grow coconut. I have a question:')}" rel="nofollow">WhatsApp {PHONE}</a></div></div></section>"""
    org = {"@type": "Organization", "@id": SITE + "/#org", "name": "CoconutFertilizer.in (by Gujarat Bio Organics)", "url": SITE + "/",
           "logo": SITE + "/icon.svg", "telephone": PHONE,
           "parentOrganization": {"@type": "Organization", "name": "Gujarat Bio Organics Pvt. Ltd.", "url": "https://www.gujaratbio.com/"},
           "sameAs": ["https://www.gujaratbio.com/", "https://www.gujaratbio.com/crops/coconut", "https://bananafarming.in/", "https://mangofarming.in/"]}
    site = {"@type": "WebSite", "name": "CoconutFertilizer.in", "url": SITE + "/", "inLanguage": "en-IN", "publisher": {"@id": SITE + "/#org"}}
    write("/", shell("/", "Coconut Farming in India: Guide, Fertilizer and Tools | CoconutFertilizer.in",
                     "Coconut cultivation, fertilizer planning, pests and diseases, irrigation and farm economics for Indian farmers. Built from ICAR-CPCRI, Coconut Development Board and state agricultural university sources.",
                     body, None, live=True, schemas=[org, site]), live=True)


if __name__ == "__main__":
    if os.path.exists(DIST):
        shutil.rmtree(DIST)
    os.makedirs(DIST)
    shutil.copy(os.path.join(ROOT, "src", "styles.css"), DIST)
    open(os.path.join(DIST, "icon.svg"), "w").write(LEAF.replace('aria-hidden="true"', 'xmlns="http://www.w3.org/2000/svg"').replace("<svg ", '<svg width="64" height="64" ', 1)
                                                      .replace("<path", '<rect width="32" height="32" rx="7" fill="#F8F7F1"/><path', 1))
    open(os.path.join(DIST, "gtm-init.js"), "w").write("window.dataLayer=window.dataLayer||[];window.dataLayer.push({'gtm.start':new Date().getTime(),event:'gtm.js'});var s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtm.js?id=%s';document.head.appendChild(s);\n" % GTM_ID)
    open(os.path.join(DIST, "ga-init.js"), "w").write("window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}gtag('js',new Date());gtag('config','%s');window.addEventListener('load',function(){setTimeout(function(){var s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id=%s';document.head.appendChild(s)},800)});\n" % (GA_ID, GA_ID))
    home()
    for p in PAGES.values():
        if p["path"] not in BUILT_PAGES:
            draft_page(p)
    cp = PAGES[page_calc.PATH]
    write(page_calc.PATH, shell(page_calc.PATH, page_calc.TITLE, page_calc.DESC, page_calc.body(), [("/", "Home"), (cp["parent"], PAGES[cp["parent"]]["nav"])],
                                live=True, schemas=page_calc.schemas(SITE),
                                scripts='<script src="/calc.js"></script><script src="/calc-ui.js"></script>\n'), live=True)
    for a in ARTICLES:
        ap = PAGES[a.PATH]
        write(a.PATH, shell(a.PATH, a.TITLE, a.DESC, article.render(vars(a), media), [("/", "Home"), (ap["parent"], PAGES[ap["parent"]]["nav"])],
                            live=True, schemas=article.schemas(SITE, vars(a))), live=True)
    RED = [("/pests-and-diseases/rugose-spiralling-whitefly/", "/whitefly/"), ("/pests-and-diseases/coconut-bud-rot/", "/bud-rot/"), ("/pests-and-diseases/coconut-root-wilt/", "/root-wilt/"),
           ("/pests-and-diseases/red-palm-weevil/", "/red-palm-weevil/"), ("/pests-and-diseases/coconut-eriophyid-mite/", "/eriophyid-mite/"),
           ("/coconut-fertilizer-schedule-and-calculator/", "/coconut-fertilizer/"), ("/nutrition-and-fertilizer/", "/coconut-fertilizer/"),
           ("/coconut-button-shedding-and-nut-fall/", "/fruit-dropping/"), ("/button-shedding/", "/fruit-dropping/"), ("/coconut-small-nuts-and-poor-nut-size/", "/small-nuts/"),
           ("/coconut-tree-not-flowering-or-bearing/", "/not-flowering/"), ("/coconut-slow-growth-and-stunted-palms/", "/slow-growth/"),
           ("/coconut-nutrient-deficiency-and-yellowing/", "/yellow-leaves/"), ("/organic-coconut-and-biostimulants/", "/coconut-biostimulant/")]
    open(os.path.join(DIST, "_redirects"), "w").write("".join(f"{a} {b} 301\n" for a, b in RED))
    for f in ("calc.js", "calc-ui.js"):
        shutil.copy(os.path.join(ROOT, "src", f), DIST)
    write("/404.html", shell("/404.html", "Page not found | CoconutFertilizer.in", "This page does not exist.",
                             '<div class="container reading section"><h1>This page does not exist</h1><p>Try the <a href="/">home page</a> or <a href="/learn-and-ask/">ask an expert</a>.</p></div>'))
    # Content pages are live (indexable, in sitemap). Skeleton pages stay noindex and out of the sitemap.
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(
        f"<url><loc>{SITE}{p}</loc><lastmod>{TODAY}</lastmod></url>" for p in SITEMAP) + "</urlset>\n"
    open(os.path.join(DIST, "sitemap.xml"), "w").write(sm)
    open(os.path.join(DIST, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    csp = "; ".join(["default-src 'self'", "script-src 'self' https://www.googletagmanager.com", "style-src 'self' https://fonts.googleapis.com", "font-src https://fonts.gstatic.com",
                     "img-src 'self' data: https://www.google-analytics.com https://*.google-analytics.com https://www.googletagmanager.com", "connect-src 'self' https://*.google-analytics.com https://*.analytics.google.com https://*.googletagmanager.com", "object-src 'none'", "base-uri 'self'", "form-action 'self'", "frame-ancestors 'none'"])
    hdr = ["/*", "  X-Content-Type-Options: nosniff", "  Referrer-Policy: strict-origin-when-cross-origin",
           "  Strict-Transport-Security: max-age=31536000; includeSubDomains", "  X-Frame-Options: DENY",
           "  Permissions-Policy: camera=(), microphone=(), geolocation=()", "  Content-Security-Policy: " + csp,
           "/styles.css", "  Cache-Control: public, max-age=86400", "/calc.js", "  Cache-Control: public, max-age=86400", "/calc-ui.js", "  Cache-Control: public, max-age=86400"]
    open(os.path.join(DIST, "_headers"), "w").write("\n".join(hdr) + "\n")
    os.makedirs(os.path.join(ROOT, "docs"), exist_ok=True)
    with open(os.path.join(ROOT, "docs", "media-inventory.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Placeholder ID", "Page", "Required subject", "Orientation", "Suggested framing", "Caption", "Language", "Photo or video", "Production priority"])
        w.writerows(MEDIA)
    print("built", len(PAGES) + 2, "pages,", len(MEDIA), "media placeholders,", len(SITEMAP), "in sitemap")
