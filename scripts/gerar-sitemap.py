#!/usr/bin/env python3
"""Gera o sitemap da página institucional Beaterista a partir do HTML atual."""
from collections import defaultdict
from html.parser import HTMLParser
from pathlib import Path, PurePosixPath
import re
import unicodedata
from urllib.parse import quote, unquote, urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
BASE_URL = "https://beaterista.com.br/"
SITEMAP_NS = "http://www.sitemaps.org/schemas/sitemap/0.9"
IMAGE_NS = "http://www.google.com/schemas/sitemap-image/1.1"
EXTENSIONS = {".webp", ".jpg", ".jpeg", ".png", ".gif", ".avif", ".svg", ".bmp"}
# Triagem conservadora para revisão de autorização de fotos de terceiros.
REVIEW = re.compile(r"\b(?:alun[oa]s?|criancas?|familias?|meninos?|meninas?|menor(?:es)?|filh[oa]s?|infantil)\b", re.I)

def normalize(text):
    return "".join(c for c in unicodedata.normalize("NFD", text) if not unicodedata.combining(c))

class Images(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.items = defaultdict(list)
    def handle_starttag(self, tag, attrs):
        if tag != "img":
            return
        a = dict(attrs)
        src, alt = (a.get("src") or "").strip(), (a.get("alt") or "").strip()
        if not src or not alt:
            return
        url = urlsplit(src)
        path = unquote(url.path).removeprefix("./").lstrip("/")
        p = PurePosixPath(path)
        if url.scheme or url.netloc or url.query or url.fragment:
            return
        if not p.parts or p.parts[0] != "img" or ".." in p.parts or p.suffix.lower() not in EXTENSIONS:
            return
        self.items[path].append(alt)

def generate(root=ROOT):
    page = root / "index.html"
    parser = Images()
    parser.feed(page.read_text(encoding="utf-8"))
    parser.close()
    approved, review, missing = [], [], []
    for path, alts in sorted(parser.items.items()):
        if not (root / path).is_file():
            missing.append(path)
        elif any(REVIEW.search(normalize(x)) for x in [path, *alts]):
            review.append(path)
        else:
            approved.append(path)
    if len(approved) > 1000:
        raise ValueError("Limite de 1000 imagens por URL excedido.")
    ET.register_namespace("", SITEMAP_NS)
    ET.register_namespace("image", IMAGE_NS)
    nodes = ET.Element(f"{{{SITEMAP_NS}}}urlset")
    url = ET.SubElement(nodes, f"{{{SITEMAP_NS}}}url")
    ET.SubElement(url, f"{{{SITEMAP_NS}}}loc").text = BASE_URL
    for path in approved:
        image = ET.SubElement(url, f"{{{IMAGE_NS}}}image")
        ET.SubElement(image, f"{{{IMAGE_NS}}}loc").text = BASE_URL + quote(path, safe="/-._~")
    ET.indent(nodes, space="  ")
    destination = root / "sitemap.xml"
    ET.ElementTree(nodes).write(destination, encoding="utf-8", xml_declaration=True)
    print(f"Gerado: {len(approved)} imagens; {len(review)} reservadas para revisão; {len(missing)} inexistentes.")
    if missing:
        print("Arquivos inexistentes:", *missing, sep="\n")
    return approved, review, missing

if __name__ == "__main__":
    generate()
