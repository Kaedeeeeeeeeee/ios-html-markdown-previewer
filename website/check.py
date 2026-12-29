#!/usr/bin/env python3
"""Check the built website: local links, hreflang pairs, canonicals and JSON-LD."""
import json, re, sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urldefrag, urlparse

ROOT = Path(__file__).resolve().parent / "public"
BASE = "https://htmlpreview.zhangshifeng.dev"
errors = []


class Page(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.links, self.ids, self.alternates, self.meta = [], set(), {}, {}
        self.canonical, self.blocks, self.words, self.tag, self.h1 = None, [], [], None, 0
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.tag = "ld" if a.get("type") == "application/ld+json" else tag
        self.h1 += tag == "h1"
        if "id" in a:
            self.ids.add(a["id"])
        if tag == "link" and a.get("rel") == "alternate":
            self.alternates[a["hreflang"]] = a["href"]
        elif tag == "link" and a.get("rel") == "canonical":
            self.canonical = a["href"]
        elif tag == "meta":
            self.meta[a.get("property") or a.get("name")] = a.get("content")
        elif tag == "script" and self.tag != "ld":
            errors.append("unexpected script")
        for key in ("href", "src"):
            if key in a and a.get("rel") not in ("alternate", "canonical"):
                self.links.append(a[key])
        if tag == "img" and "alt" not in a:
            errors.append(f"image without alt: {a.get('src')}")

    def handle_endtag(self, tag):
        self.tag = None

    def handle_data(self, data):
        (self.blocks if self.tag == "ld" else self.words).append(data)


def squash(value):
    return re.sub(r"\s+", "", value)


pages = {p: Page(p.read_text(encoding="utf-8")) for p in ROOT.rglob("*.html")}


def local(path, base):
    target = (ROOT / path.lstrip("/")) if path.startswith("/") else (base.parent / path)
    target = target.resolve()
    return target / "index.html" if target.is_dir() else target


def published(url):
    return local(urlparse(url).path or "/", ROOT / "index.html")


for path, page in pages.items():
    name = path.relative_to(ROOT)
    if page.h1 != 1:
        errors.append(f"{name}: expected one h1")
    for link in page.links:
        target, fragment = urldefrag(link)
        if urlparse(link).scheme:
            ct = r"guide_[a-z_]+" if "ja/guide/" in name.as_posix() else "website"
            if "apps.apple.com" in link and not re.search(rf"\?pt=128653551&ct={ct}&mt=8$", link):
                errors.append(f"{name}: App Store link without attribution")
            continue
        destination = local(target, path) if target else path
        if not destination.is_file():
            errors.append(f"{name}: broken link {link}")
        elif fragment and fragment not in pages[destination].ids:
            errors.append(f"{name}: missing anchor {link}")
    if str(name) == "404.html":
        continue
    guide = name.as_posix().startswith("ja/guide/")  # Japanese only
    if guide:
        if page.alternates:
            errors.append(f"{name}: hreflang on a Japanese-only page")
    elif set(page.alternates) != {"ja", "en", "zh-Hans", "x-default"}:
        errors.append(f"{name}: hreflang set {sorted(page.alternates)}")
    elif page.alternates["x-default"] != page.alternates["ja"]:
        errors.append(f"{name}: x-default is not the Japanese page")
    for url in page.alternates.values():
        other = pages.get(published(url))
        if not other or other.canonical != url or other.alternates != page.alternates:
            errors.append(f"{name}: hreflang is not reciprocal for {url}")
    own = {f"{BASE}/{name.parent.as_posix()}/"} if guide else page.alternates.values()
    if page.canonical not in own or page.meta.get("og:url") != page.canonical:
        errors.append(f"{name}: canonical mismatch")
    if not published(page.meta.get("og:image", "/missing")).is_file():
        errors.append(f"{name}: og:image is missing")
    for block in page.blocks:
        data = json.loads(block)
        for item in data if isinstance(data, list) else [data]:
            if "aggregateRating" in item:
                errors.append(f"{name}: rating in structured data")
            for q in item.get("mainEntity", []):
                for value in (q["name"], q["acceptedAnswer"]["text"]):
                    if squash(value) not in squash("".join(page.words)):
                        errors.append(f"{name}: FAQ text differs: {value[:40]}")

sitemap = re.findall(r"<loc>(.*?)</loc>", (ROOT / "sitemap.xml").read_text(encoding="utf-8"))
canonicals = {p.canonical for p in pages.values() if p.canonical}
if set(sitemap) != canonicals:
    errors.append("sitemap does not match the canonical pages")

if errors:
    sys.exit("\n".join(errors))
print(f"OK: {len(pages)} pages, {len(sitemap)} sitemap URLs")
