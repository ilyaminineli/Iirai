#!/usr/bin/env python3
"""Build sitemap.xml from metadata/public-pages.json."""
import json
from pathlib import Path
from xml.etree.ElementTree import Element, SubElement, ElementTree, register_namespace

ROOT = Path(__file__).resolve().parents[1]
manifest = json.loads((ROOT / "metadata/public-pages.json").read_text(encoding="utf-8"))
site = manifest["site"].rstrip("/")
register_namespace("", "http://www.sitemaps.org/schemas/sitemap/0.9")
register_namespace("xhtml", "http://www.w3.org/1999/xhtml")
ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
xns = "{http://www.w3.org/1999/xhtml}"

urlset = Element(ns + "urlset")
for page in manifest["pages"]:
    variants = {"en": page["path"], "ja": page["ja"]}
    for locale, relative in variants.items():
        page_path = ROOT / relative
        if not page_path.is_file():
            raise SystemExit(f"Manifest page does not exist: {relative}")
        canonical_url = site + ("/" if relative in ("index.html", "ja/index.html") else "/" + relative)
        url = SubElement(urlset, ns + "url")
        SubElement(url, ns + "loc").text = canonical_url
        for lang in manifest["locales"]:
            href = variants[lang]
            href_url = site + ("/" if href in ("index.html", "ja/index.html") else "/" + href)
            SubElement(url, xns + "link", {
                "rel": "alternate", "hreflang": lang, "href": href_url
            })
        default = variants[manifest["defaultLocale"]]
        default_url = site + ("/" if default in ("index.html", "ja/index.html") else "/" + default)
        SubElement(url, xns + "link", {
            "rel": "alternate", "hreflang": "x-default", "href": default_url
        })
ElementTree(urlset).write(ROOT / "sitemap.xml", encoding="utf-8", xml_declaration=True)
print(f"Generated sitemap.xml: {len(manifest['pages']) * len(manifest['locales'])} URLs")
