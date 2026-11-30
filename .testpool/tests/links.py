"""Check that the static entry page resolves local assets, metadata, and CV privacy offline."""
from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit
import zlib

SITE_ORIGIN = "https://christoskaramou.github.io/"


class PageLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = []
        self.meta = {}
        self.canonical = None
        self.font_preloads = []
        self.editor_lazy = False

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        if "id" in attr:
            assert attr["id"] not in self.ids, f"Duplicate id: {attr['id']}"
            self.ids.add(attr["id"])
        for key in ("href", "src"):
            if attr.get(key):
                self.links.append(attr[key])
        if tag == "meta" and attr.get("content"):
            name = attr.get("property") or attr.get("name")
            if name:
                self.meta[name] = attr["content"]
        elif tag == "link" and attr.get("rel") == "canonical":
            self.canonical = attr.get("href")
        elif tag == "link" and attr.get("rel") == "preload" and attr.get("as") == "font":
            self.font_preloads.append(attr.get("href"))
        elif tag == "img" and attr.get("src") == "assets/chess-editor.webp":
            self.editor_lazy = attr.get("loading") == "lazy"


root = Path(__file__).resolve().parents[2]
page = PageLinks()
page.feed((root / "index.html").read_text(encoding="utf-8"))

assert not page.font_preloads, f"Font preload breaks file:// CORS preview: {page.font_preloads}"
assert page.editor_lazy, "Hidden chess-editor.webp should use loading='lazy'"
assert page.meta.get("og:url") == SITE_ORIGIN, "Missing or wrong og:url"
assert page.canonical == SITE_ORIGIN, "Missing or wrong canonical link"
assert page.meta.get("twitter:card") == "summary_large_image", "Missing summary_large_image card"
assert "og:image" in page.meta, "Missing og:image"
page.links.append(page.meta["og:image"])

for link in page.links:
    if link.startswith(SITE_ORIGIN + "assets/"):
        rel = link[len(SITE_ORIGIN) :]
        assert (root / unquote(rel)).is_file(), f"Missing deployed asset: {link}"
        continue
    url = urlsplit(link)
    if url.scheme or url.netloc:
        continue
    if url.path:
        assert not url.path.startswith("/"), f"Not portable to file or project-site preview: {link}"
        assert (root / unquote(url.path)).is_file(), f"Missing local file: {link}"
    elif url.fragment:
        assert url.fragment in page.ids, f"Missing section: {link}"

css_path = root / "style.css"
for raw_url in re.findall(r"""url\(\s*['"]?([^'")]+)['"]?\s*\)""", css_path.read_text(encoding="utf-8")):
    url = urlsplit(raw_url.strip())
    if url.scheme or url.netloc or not url.path:
        continue
    assert not url.path.startswith("/"), f"Non-portable CSS url: {raw_url}"
    assert (css_path.parent / unquote(url.path)).is_file(), f"Missing CSS asset: {raw_url}"

cv_bytes = (root / "assets/Christos-Karamoustos-CV.pdf").read_bytes()
assert b"697868" not in cv_bytes and b"tel:" not in cv_bytes, "Phone URI still in CV PDF"
for m in re.finditer(rb"stream\r?\n(.*?)\r?\nendstream", cv_bytes, re.S):
    try:
        dec = zlib.decompress(m.group(1))
    except Exception:
        continue
    assert b"697 868" not in dec and b"697868" not in dec, "Phone text still in CV PDF stream"

print("All local assets, CSS URLs, social metadata, and CV privacy checks pass.")
