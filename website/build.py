#!/usr/bin/env python3
"""Build the static website into website/public. Standard library only.

    python3 website/build.py          write the pages
    python3 website/build.py --check  fail if the committed pages are stale
"""
import html, json, re, sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from content import en, guides_ja, ja, zh_hans  # noqa: E402

OUT = HERE / "public"
BASE = "https://htmlpreview.zhangshifeng.dev"
UPDATED = "2026-12-29"
APP_ID = "6785794966"
LANGS = [ja, en, zh_hans]
KINDS = {"home": "", "support": "support/", "privacy": "privacy/"}
EMAIL = "f.shera.09@gmail.com"


def store(c, ct="website"):
    return f"https://apps.apple.com/{c.STORE}/app/id{APP_ID}?pt=128653551&ct={ct}&mt=8"


def url(c, kind):
    return f"{BASE}/{c.PATH}/{KINDS[kind]}"


def text(fragment):
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", fragment))).strip()


def schema(c, kind):
    if kind != "home":
        return ""
    data = [
        {"@context": "https://schema.org", "@type": "MobileApplication", "name": c.APP,
         "url": url(c, "home"), "description": text(c.LEAD), "image": f"{BASE}/assets/og-{c.PATH}.png",
         "operatingSystem": "iOS 17.0+, iPadOS 17.0+", "applicationCategory": "UtilitiesApplication",
         "inLanguage": ["ja", "en", "zh-Hans", "zh-Hant"],
         "installUrl": f"https://apps.apple.com/{c.STORE}/app/id{APP_ID}",
         "author": {"@type": "Person", "name": "Shifeng Zhang"},
         "offers": {"@type": "Offer", "price": c.PRICE[0], "priceCurrency": c.PRICE[1]}},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": text(q), "acceptedAnswer": {"@type": "Answer", "text": text(a)}}
            for q, a in c.FAQ]},
    ]
    body = json.dumps(data, ensure_ascii=False, indent=1).replace("</", "<\\/")
    return f'<script type="application/ld+json">\n{body}\n</script>\n'


def fill(c, body, up):
    for key, value in {"%STORE%": html.escape(store(c)), "%UP%": up, "%EMAIL%": EMAIL, "%L%": c.PATH}.items():
        body = body.replace(key, value)
    return body


def faq(items):
    return '<div class="faq">' + "\n".join(
        f"<details><summary>{q}</summary><div>{a}</div></details>" for q, a in items) + "</div>"


def page(c, kind, root=False):
    depth = 0 if root else 1 + (kind != "home")
    up = "../" * depth or "./"
    title, desc = c.META[kind]
    home = f"{up}{c.PATH}/"
    alternates = "".join(
        f'<link rel="alternate" hreflang="{x.LANG}" href="{url(x, kind)}">\n' for x in LANGS
    ) + f'<link rel="alternate" hreflang="x-default" href="{url(ja, kind)}">\n'
    langs = "".join(
        f'<a href="{up}{x.PATH}/{KINDS[kind]}" lang="{x.LANG}" hreflang="{x.LANG}"'
        + (' aria-current="true"' if x is c else "") + f">{x.LABEL}</a>" for x in LANGS)
    body = c.home(faq) if kind == "home" else (
        f'<main id="main" class="wrap doc">\n{c.support(faq) if kind == "support" else c.privacy()}\n</main>')
    n = c.NAV
    guide = f'<a href="{home}guide/">ガイド</a>' if c is ja else ""
    out = f"""<!doctype html>
<html lang="{c.LANG}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url(c, kind)}">
{alternates}<meta name="apple-itunes-app" content="app-id={APP_ID}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{c.APP}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url(c, kind)}">
<meta property="og:locale" content="{c.OG_LOCALE}">
<meta property="og:image" content="{BASE}/assets/og-{c.PATH}.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{html.escape(c.OG_ALT)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0067eb">
<link rel="icon" href="{up}assets/icon.png">
<link rel="apple-touch-icon" href="{up}assets/icon.png">
<link rel="stylesheet" href="{up}assets/site.css">
{schema(c, kind)}</head>
<body>
<a class="skip" href="#main">{n['skip']}</a>
<header class="top"><div class="wrap">
<a class="brand" href="{home}"><img src="{up}assets/icon.png" width="34" height="34" alt="">{c.APP}</a>
<nav class="nav" aria-label="{n['menu']}"><a href="{home}#files">{n['files']}</a><a href="{home}#open">{n['open']}</a><a href="{home}support/">{n['support']}</a></nav>
<nav class="langs" aria-label="{n['lang']}">{langs}</nav>
</div></header>
{fill(c, body, up)}
<footer><div class="wrap"><span>© 2026 Shifeng Zhang</span>{guide}<a href="{home}support/">{n['support']}</a><a href="{home}privacy/">{n['privacy']}</a><a href="mailto:{EMAIL}">{n['contact']}</a></div></footer>
</body>
</html>
"""
    return out


def guide_page(path, title, desc, body, og_type, ld=""):
    """Japanese only, so there are no hreflang links."""
    up = "../" * (path.count("/"))
    n = ja.NAV
    address = f"{BASE}/{path}"
    return f"""<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}｜{ja.APP}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{address}">
<meta name="apple-itunes-app" content="app-id={APP_ID}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{ja.APP}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{address}">
<meta property="og:locale" content="{ja.OG_LOCALE}">
<meta property="og:image" content="{BASE}/assets/og-ja.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{html.escape(ja.OG_ALT)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0067eb">
<link rel="icon" href="{up}assets/icon.png">
<link rel="apple-touch-icon" href="{up}assets/icon.png">
<link rel="stylesheet" href="{up}assets/site.css">
{ld}</head>
<body>
<a class="skip" href="#main">{n['skip']}</a>
<header class="top"><div class="wrap">
<a class="brand" href="{up}ja/"><img src="{up}assets/icon.png" width="34" height="34" alt="">{ja.APP}</a>
<nav class="nav" aria-label="{n['menu']}"><a href="{up}ja/guide/">ガイド</a><a href="{up}ja/#files">{n['files']}</a><a href="{up}ja/support/">{n['support']}</a></nav>
</div></header>
<main id="main" class="wrap doc">
{body}
</main>
<footer><div class="wrap"><span>© 2026 Shifeng Zhang</span><a href="{up}ja/support/">{n['support']}</a><a href="{up}ja/privacy/">{n['privacy']}</a><a href="mailto:{EMAIL}">{n['contact']}</a></div></footer>
</body>
</html>
"""


def guide_article(g):
    path = f"ja/guide/{g['slug']}/"
    data = {"@context": "https://schema.org", "@type": "Article", "headline": g["title"], "description": g["desc"],
            "inLanguage": "ja", "datePublished": g["published"], "dateModified": g["modified"],
            "image": f"{BASE}/assets/og-ja.png", "mainEntityOfPage": f"{BASE}/{path}",
            "author": {"@type": "Person", "name": "Shifeng Zhang"}}
    ld = f'<script type="application/ld+json">\n{json.dumps(data, ensure_ascii=False, indent=1)}\n</script>\n'
    y, m, d = (int(x) for x in g["modified"].split("-"))
    sources = "\n".join(f'<li><a href="{html.escape(u)}">{html.escape(t)}</a></li>' for t, u in g["sources"])
    body = f"""<h1>{g['title']}</h1>
<p class="date">更新：<time datetime="{g['modified']}">{y}年{m}月{d}日</time></p>
{g['body'].strip()}
<p><a class="get" href="{html.escape(store(ja, g['ct']))}">App Storeで見る</a></p>
<p class="note">{ja.FACTS}</p>
<h2>参考にした資料</h2>
<ul>
{sources}
</ul>
<p><a href="../">ガイド一覧</a>　<a href="../../">{ja.APP}のトップへ</a></p>"""
    return guide_page(path, g["title"], g["desc"], body, "article", ld)


def guide_index():
    items = "\n".join(f'<li><a href="{g["slug"]}/">{g["title"]}</a></li>' for g in guides_ja.GUIDES)
    body = f"""<h1>{guides_ja.INDEX_TITLE}</h1>
<p>{guides_ja.INDEX_DESC}</p>
<ul>
{items}
</ul>
<p><a href="../">{ja.APP}のトップへ</a></p>"""
    return guide_page("ja/guide/", guides_ja.INDEX_TITLE, guides_ja.INDEX_DESC, body, "website")


def not_found():
    links = "".join(f'<p lang="{c.LANG}">{c.NOT_FOUND} <a href="/{c.PATH}/">{c.APP}</a></p>' for c in LANGS)
    return f"""<!doctype html>
<html lang="ja">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>404｜{ja.APP}</title><meta name="robots" content="noindex">
<link rel="icon" href="/assets/icon.png"><link rel="stylesheet" href="/assets/site.css"></head>
<body><main class="wrap doc"><h1>404</h1>{links}</main></body>
</html>
"""


def outputs():
    files = {}
    for c in LANGS:
        for kind, path in KINDS.items():
            files[f"{c.PATH}/{path}index.html"] = page(c, kind)
    files["index.html"] = page(ja, "home", root=True)  # canonical points to /ja/
    files["404.html"] = not_found()
    urls = "".join(f"  <url><loc>{url(c, k)}</loc><lastmod>{UPDATED}</lastmod></url>\n" for k in KINDS for c in LANGS)
    files["ja/guide/index.html"] = guide_index()
    guide_dates = {"": max(g["modified"] for g in guides_ja.GUIDES)}
    for g in guides_ja.GUIDES:
        files[f"ja/guide/{g['slug']}/index.html"] = guide_article(g)
        guide_dates[f"{g['slug']}/"] = g["modified"]
    urls += "".join(f"  <url><loc>{BASE}/ja/guide/{p}</loc><lastmod>{d}</lastmod></url>\n" for p, d in guide_dates.items())
    files["sitemap.xml"] = ('<?xml version="1.0" encoding="UTF-8"?>\n'
                            f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    files["robots.txt"] = f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n"
    return files


if __name__ == "__main__":
    check, stale = "--check" in sys.argv, []
    for name, data in outputs().items():
        target = OUT / name
        if check:
            if not target.is_file() or target.read_text(encoding="utf-8") != data:
                stale.append(name)
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(data, encoding="utf-8")
    if stale:
        sys.exit("Stale pages, run python3 website/build.py: " + ", ".join(stale))
    print("up to date" if check else "built")
