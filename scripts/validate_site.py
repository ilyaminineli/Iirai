#!/usr/bin/env python3
"""Validate public HTML links, canonical URLs, hreflang pairs and sitemap coverage."""
import json, re, sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlparse, unquote
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
manifest = json.loads((ROOT / "metadata/public-pages.json").read_text(encoding="utf-8"))
SITE = manifest["site"].rstrip("/") + "/"
errors, warnings = [], []

class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links, self.canonicals, self.hreflang = [], [], []
        self.ids, self.lang, self.title, self.desc = set(), None, None, None
        self.fragments = []
        self.main_ids = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html": self.lang = a.get("lang")
        if tag in ("a", "link") and a.get("href"):
            self.links.append(a["href"])
            if tag == "a" and a["href"].startswith("#"):
                self.fragments.append(a["href"][1:])
        if tag in ("img", "audio", "source", "script") and a.get("src"): self.links.append(a["src"])
        if tag == "link" and a.get("rel") == "canonical": self.canonicals.append(a.get("href"))
        if tag == "link" and a.get("rel") == "alternate" and a.get("hreflang"):
            self.hreflang.append((a["hreflang"], a.get("href")))
        if a.get("id"): self.ids.add(a["id"])
    def handle_data(self, data):
        pass

pages = {}
seen_titles, seen_descriptions = {}, {}
manifest_pages = manifest["pages"]
for item in manifest_pages:
    for locale, rel in (("en", item["path"]), ("ja", item["ja"])):
        path = ROOT / rel
        if path.is_dir(): path = path / "index.html"
        if not path.is_file():
            errors.append(f"Missing manifest page: {rel}")
            continue
        html = path.read_text(encoding="utf-8")
        p = PageParser(); p.feed(html)
        pages[rel] = (html, p)
        if not p.lang: errors.append(f"{rel}: missing html lang")
        expected_lang = "ja" if rel.startswith("ja") else "en"
        if p.lang != expected_lang: errors.append(f"{rel}: html lang must be {expected_lang}; got {p.lang}")
        expected = SITE + ("" if rel == "index.html" else ("ja/" if rel == "ja/" else rel))
        if len(p.canonicals) != 1 or p.canonicals[0] != expected:
            errors.append(f"{rel}: canonical expected exactly once as {expected}; got {p.canonicals}")
        expected_hrefs = {
            "en": SITE + ("" if item["path"] == "index.html" else item["path"]),
            "ja": SITE + ("ja/" if item["ja"] == "ja/" else item["ja"])
        }
        hreflang = {}
        for code, href in p.hreflang: hreflang.setdefault(code, []).append(href)
        for code, href in expected_hrefs.items():
            if hreflang.get(code) != [href]:
                errors.append(f"{rel}: hreflang {code} expected {href}; got {hreflang.get(code)}")
        default = expected_hrefs["en"]
        if hreflang.get("x-default") != [default]:
            errors.append(f"{rel}: x-default expected {default}; got {hreflang.get('x-default')}")
        title_match = re.search(r'<title>([^<]{5,})</title>', html, re.I)
        description_match = re.search(r'<meta\s+name=["\']description["\']\s+content=["\']([^"\']{50,})["\']', html, re.I)
        if not title_match:
            errors.append(f"{rel}: missing/empty title")
        else:
            title = title_match.group(1).strip()
            if title in seen_titles:
                errors.append(f"{rel}: duplicate title also used by {seen_titles[title]}")
            seen_titles[title] = rel
        if not description_match:
            errors.append(f"{rel}: missing/short description")
        else:
            description = description_match.group(1).strip()
            if description in seen_descriptions:
                errors.append(f"{rel}: duplicate description also used by {seen_descriptions[description]}")
            seen_descriptions[description] = rel
        for fragment in p.fragments:
            if fragment and fragment not in p.ids:
                errors.append(f"{rel}: missing in-page fragment #{fragment}")
        for href in p.links:
            if href.startswith(("#", "mailto:", "tel:", "data:", "javascript:")):
                continue
            parsed = urlparse(href)
            if parsed.scheme in ("http", "https"):
                if parsed.netloc == "ilyaminineli.github.io" and parsed.path.startswith("/Iirai/"):
                    target = ROOT / unquote(parsed.path[len("/Iirai/"):])
                else:
                    continue
            else:
                target_url = urljoin(SITE + rel, href)
                target_path = urlparse(target_url).path
                if not target_path.startswith("/Iirai/"): continue
                relpath = unquote(target_path[len("/Iirai/"):])
                target = ROOT / relpath
            if target.is_dir(): target = target / "index.html"
            if not target.exists(): errors.append(f"{rel}: broken local target {href} -> {target.relative_to(ROOT) if target.is_relative_to(ROOT) else target}")
        # Lightweight document/accessibility invariants.
        if '<main' not in html.lower(): errors.append(f"{rel}: missing main landmark")
        if 'id="main-content"' not in html: warnings.append(f"{rel}: no #main-content skip destination")
        if not re.search(r'<h1(?:\s|>)', html, re.I): errors.append(f"{rel}: missing h1")
        for match in re.finditer(r'<img\b([^>]*)>', html, re.I):
            if not re.search(r'\balt\s*=', match.group(1), re.I):
                errors.append(f"{rel}: image missing alt attribute")

# Sitemap coverage and syntax.
try:
    root = ET.parse(ROOT / "sitemap.xml").getroot()
    ns = {"sm":"http://www.sitemaps.org/schemas/sitemap/0.9","x":"http://www.w3.org/1999/xhtml"}
    locs = [n.text for n in root.findall("sm:url/sm:loc", ns)]
    expected_count = len(manifest_pages) * len(manifest["locales"])
    if len(locs) != expected_count: errors.append(f"sitemap has {len(locs)} URLs; expected {expected_count}")
    if len(locs) != len(set(locs)): errors.append("sitemap contains duplicate <loc> entries")
    for item in manifest_pages:
        for rel in (item["path"], item["ja"]):
            expected = SITE + ("" if rel == "index.html" else ("ja/" if rel == "ja/" else rel))
            if expected not in locs: errors.append(f"sitemap missing {expected}")
    for node in root.findall("sm:url", ns):
        loc = node.findtext("sm:loc", namespaces=ns)
        alternates = {(x.get("hreflang"), x.get("href")) for x in node.findall("x:link", ns)}
        page_rel = loc[len(SITE):] if loc.startswith(SITE) else None
        record = next((i for i in manifest_pages if i["path"] == (page_rel or "index.html") or i["ja"] == page_rel), None)
        if record:
            en = SITE + ("" if record["path"] == "index.html" else record["path"])
            ja = SITE + ("ja/" if record["ja"] == "ja/" else record["ja"])
            default = en
            for pair in (("en", en), ("ja", ja), ("x-default", default)):
                if pair not in alternates: errors.append(f"sitemap {loc} missing alternate {pair}")
except Exception as exc:
    errors.append(f"sitemap parse/validation failed: {exc}")

print(f"Validated {len(pages)} public pages; {len(errors)} errors; {len(warnings)} warnings")
for issue in errors: print("ERROR:", issue)
for issue in warnings: print("WARN:", issue)
sys.exit(1 if errors else 0)
