"""Assemble the public site and check its local links before deployment."""

import re
import shutil
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parent.parent
SITE_FILES = [
    "index.html",
    "projects.html",
    "slot-siege.html",
    "mistborn.html",
    "styles.css",
    "projects.js",
    "media/slot siege/MainCap.jpg",
    "media/slot siege/4301510_18.jpg",
    "media/slot siege/MagicStaffs.mp4",
    "media/mistborn/gameScreenshot.png",
    "media/mistborn/Mistborn video 2.mp4",
    "media/mistborn/slashComponent.png",
    "media/mistborn/enemyAIAttackCPP.png",
    "media/pikmin evolution/pikmin_evolution.png",
    "media/pikmin evolution/HeathWoodruff_PikminEvolution.mp4",
]
GAME_FILES = [
    "PikminEvolution.html",
    "PikminEvolution.js",
    "PikminEvolution.wasm",
    "PikminEvolution.pck",
    "PikminEvolution.png",
    "PikminEvolution.icon.png",
    "PikminEvolution.apple-touch-icon.png",
    "PikminEvolution.audio.worklet.js",
    "PikminEvolution.audio.position.worklet.js",
]
SITE_FILES += [f"games/web-export/{name}" for name in GAME_FILES]
PAGES_LIMIT = 1_000_000_000
LFS_POINTER = b"version https://git-lfs.github.com/spec/v1"


class References(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = []
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name == "id" and value:
                self.ids.add(value)
            if name in {"href", "src", "poster", "data-src"} and value:
                self.urls.append(value)


def validate(site):
    pages = {}
    for path in site.rglob("*.html"):
        parser = References()
        parser.feed(path.read_text(encoding="utf-8"))
        pages[path] = parser

    def check_url(source, url):
        parsed = urlsplit(url)
        if parsed.scheme or parsed.netloc:
            return
        if parsed.path.startswith("/"):
            raise ValueError(f"Root-relative URL is not portable: {source}: {url}")
        target = (source.parent / unquote(parsed.path)).resolve() if parsed.path else source
        if not target.is_relative_to(site.resolve()) or not target.is_file():
            raise ValueError(f"Missing or invalid local reference: {source}: {url}")
        if parsed.fragment and target in pages and unquote(parsed.fragment) not in pages[target].ids:
            raise ValueError(f"Missing anchor: {source}: {url}")

    for path, parser in pages.items():
        for url in parser.urls:
            check_url(path, url)
    css = site / "styles.css"
    for url in re.findall(r"url\(\s*['\"]?([^'\")]+)", css.read_text(encoding="utf-8")):
        check_url(css, url.strip())


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python scripts/prepare_site.py <new-output-directory>")
    destination = Path(sys.argv[1]).resolve()
    if destination.exists():
        raise SystemExit(f"Output directory already exists: {destination}")

    total = 0
    for name in SITE_FILES:
        source = ROOT / name
        if not source.is_file():
            raise SystemExit(f"Missing required file: {name}")
        with source.open("rb") as stream:
            if stream.read(len(LFS_POINTER)) == LFS_POINTER:
                raise SystemExit(f"Git LFS content was not downloaded: {name}")
        total += source.stat().st_size
    if total > PAGES_LIMIT:
        raise SystemExit(f"Site exceeds GitHub Pages' 1 GB limit: {total:,} bytes")

    destination.mkdir(parents=True)
    for name in SITE_FILES:
        target = destination / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / name, target)
    validate(destination)
    print(f"Site ready: {len(SITE_FILES)} files, {total:,} bytes at {destination}")


if __name__ == "__main__":
    main()
