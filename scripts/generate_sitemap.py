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
        if page_path.is_dir():
            page_path = page_path / "index.html"
        if not page_path.is_file():
            raise SystemExit(f"Manifest page does not exist: {relative}")
        canonical_url = site + ("/" if relative == "index.html" else ("/ja/" if relative == "ja/" else "/" + relative))
        url = SubElement(urlset, ns + "url")
        SubElement(url, ns + "loc").text = canonical_url
        for lang in manifest["locales"]:
            href = variants[lang]
            href_url = site + ("/" if href == "index.html" else ("/ja/" if href == "ja/" else "/" + href))
            SubElement(url, xns + "link", {
                "rel": "alternate", "hreflang": lang, "href": href_url
            })
        default = variants[manifest["defaultLocale"]]
        default_url = site + ("/" if default == "index.html" else ("/ja/" if default == "ja/" else "/" + default))
        SubElement(url, xns + "link", {
            "rel": "alternate", "hreflang": "x-default", "href": default_url
        })
# Use explicit XML serialization so the committed sitemap is stable across Python versions.
lines = ['<?xml version="1.0" encoding="utf-8"?>',
         '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
for page in manifest["pages"]:
    variants = {"en": page["path"], "ja": page["ja"]}
    urls = {
        "en": site + ("/" if variants["en"] == "index.html" else "/" + variants["en"]),
        "ja": site + ("/ja/" if variants["ja"] == "ja/" else "/" + variants["ja"]),
    }
    for locale in manifest["locales"]:
        relative = variants[locale]
        target = ROOT / relative
        if target.is_dir():
            target = target / "index.html"
        if not target.is_file():
            raise SystemExit(f"Manifest page does not exist: {relative}")
        loc = urls[locale]
        lines.extend([
            "  <url>",
            f"    <loc>{loc}</loc>",
            f'    <xhtml:link rel="alternate" hreflang="en" href="{urls["en"]}" />',
            f'    <xhtml:link rel="alternate" hreflang="ja" href="{urls["ja"]}" />',
            f'    <xhtml:link rel="alternate" hreflang="x-default" href="{urls[manifest["defaultLocale"]]}" />',
            "  </url>",
        ])
lines.append("</urlset>")
(ROOT / "sitemap.xml").write_text("\\n".join(lines) + "\\n", encoding="utf-8")
print(f"Generated sitemap.xml: {len(manifest['pages']) * len(manifest['locales'])} URLs")
