"""Smoke-test the production Jekyll build without network requests."""
from html.parser import HTMLParser
from pathlib import Path
import re
import sys
from urllib.parse import urljoin, urlsplit, unquote
import xml.etree.ElementTree as ET

root = Path(sys.argv[1])
base = "https://junjiangao.github.io"
prefix = "/Notes/"
atom = "{http://www.w3.org/2005/Atom}"
sitemap_ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"

def target(path):
    path = unquote(path)
    assert path.startswith(prefix), f"Missing site prefix: {path}"
    rel = path.removeprefix(prefix)
    path = root / rel / "index.html" if not rel or rel.endswith("/") else root / rel
    return path

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.anchors = set()
        self.urls = []
        self.redirect = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        for key in ("src", "href"):
            if key in attrs:
                self.urls.append((tag, key, attrs[key], attrs.get("rel", "")))
        if "id" in attrs:
            self.anchors.add(attrs["id"])
        if tag == "meta" and attrs.get("http-equiv", "").lower() == "refresh":
            self.redirect = re.sub(r"^.*?url\s*=\s*", "", attrs["content"], flags=re.I)

docs = {}
for path in sorted(root.rglob("*.html")):
    fr = path.relative_to(root).as_posix()
    data = path.read_text(encoding="utf-8")
    doc = Page()
    doc.feed(data)
    assert "github.com/junjiangao/Notes" not in data, f"Unexpected blog repository link: {fr}"
    docs[path] = doc

expected = ("", "projects/", "notes/", "about/", "archives/", "categories/", "tags/",
            "404.html", "assets/css/notes.css", "assets/css/visual.css", "assets/images/author-avatar.webp")
for path in expected:
    assert target(prefix + path).is_file(), f"Missing {path}"

checks = 0
for path, doc in docs.items():
    url = base + prefix + path.relative_to(root).as_posix()
    for tag, key, value, rel in doc.urls:
        if value.startswith("mailto:"):
            assert path == root / "about/index.html", f"Contact outside About: {path}"
            continue
        resolved = urlsplit(urljoin(url, value))
        if resolved.netloc != urlsplit(base).netloc:
            assert key != "src" and not (tag == "link" and rel == "stylesheet"), f"External resource: {value}"
            continue
        dest = target(resolved.path)
        assert dest.is_file(), f"{path}: unresolved {value}"
        if resolved.fragment and dest in docs:
            assert unquote(resolved.fragment) in docs[dest].anchors, f"{path}: missing anchor {value}"
        checks += 1

for path, destination in {
    "博客/2025/01/07/welcome-to-my-blog.html": base + prefix,
    "技术/教程/2025/01/07/jekyll-blog-setup-guide.html": base + prefix + "about/#site",
}.items():
    assert docs[target(prefix + path)].redirect == destination, f"Legacy redirect changed: {path}"

notes = set((root / "notes").glob("*/index.html"))
feed = ET.parse(root / "feed.xml")
entries = feed.findall(atom + "entry")
assert len(entries) == min(25, len(notes)), f"Feed count differs from published notes: {len(entries)} vs {len(notes)}"
for entry in entries:
    loc = entry.find(atom + "link").attrib["href"]
    assert target(urlsplit(loc).path) in notes, f"Unexpected RSS entry {loc}"
sitemap = ET.parse(root / "sitemap.xml")
locations = {target(urlsplit(x.text).path) for x in sitemap.iter(sitemap_ns + "loc")}
assert notes <= locations, "One or more notes are missing from the sitemap"
print(f"{len(docs)} HTML pages, {checks} internal links, {len(notes)} notes, legacy redirects, RSS and sitemap verified")
