#!/usr/bin/env python3
"""Ищет скриншоты приложений в README авторов и пишет data/screenshots.json.

    python3 tools/shots_find.py                 # все карточки
    python3 tools/shots_find.py --only spotify,parked_games
    python3 tools/shots_find.py --limit 3       # максимум кадров на приложение

Почему отдельный файл, а не поле в карточке: карточки перезаписывает harvest
(бот), а data/screenshots.json — наш файл, конфликтов в git не бывает.

Пути в README бывают относительны и к папке приложения, и к корню репозитория,
поэтому каждый кандидат проверяется HEAD-запросом и берётся только живой.
"""
import argparse
import json
import pathlib
import re
import sys
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
APPS = ROOT / "apps"
OUT = ROOT / "data" / "screenshots.json"
CACHE = ROOT / "data" / ".readme-cache"
RAW = "https://raw.githubusercontent.com"

MARKDOWN = re.compile(r"!\[[^\]]*\]\(([^)\s]+)")
HTML = re.compile(r"<img[^>]+src=[\"']([^\"']+)[\"']", re.IGNORECASE)
BAD = ("shields.io", "badge", "komarev", "star-history", "visitor", "sponsor",
       "icon.png", "icon.svg", "logo", "favicon", "og-image", ".svg")
GOOD_DIRS = ("screenshot", "docs/", "images/", "media/", "preview", "screen/")
EXTS = (".png", ".jpg", ".jpeg", ".webp", ".gif")
OK = {}


def head(url):
    if url in OK:
        return OK[url]
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "mgu-catalog/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            OK[url] = resp.status == 200
    except (urllib.error.URLError, urllib.error.HTTPError, OSError):
        OK[url] = False
    return OK[url]


def fetch_readme(repo, ref, path):
    CACHE.mkdir(parents=True, exist_ok=True)
    key = CACHE / (repo.replace("/", "_") + "__" + (path or "README.md").replace("/", "_"))
    if key.exists():
        return key.read_text(encoding="utf-8", errors="replace")
    url = f"{RAW}/{repo}/{ref}/{path or 'README.md'}"
    req = urllib.request.Request(url, headers={"User-Agent": "mgu-catalog/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            text = resp.read().decode("utf-8", "replace")
    except (urllib.error.URLError, urllib.error.HTTPError, OSError):
        text = ""
    key.write_text(text, encoding="utf-8")
    return text


def variants(url, repo, ref, base):
    """Один и тот же путь может быть относителен папке приложения или корню репозитория."""
    if url.startswith("http"):
        return [url]
    clean = url.lstrip("./")
    roots = [f"{RAW}/{repo}/{ref}/"]
    if base:
        roots.insert(0, f"{RAW}/{repo}/{ref}/{base.rstrip('/')}/")
    return [root + clean for root in roots]


def matches(text, require=None):
    """Кандидаты в порядке предпочтения: скриншотные папки и png раньше gif."""
    need = require.replace("_", "").replace("-", "") if require else None
    found = []
    for pattern in (MARKDOWN, HTML):
        for match in pattern.finditer(text):
            url = match.group(1)
            low = url.lower()
            if any(bad in low for bad in BAD) or not low.split("?")[0].endswith(EXTS):
                continue
            if need and need not in low.replace("_", "").replace("-", ""):
                continue
            score = 0 if any(d in low for d in GOOD_DIRS) else 1
            if low.endswith(".gif"):
                score += 1
            found.append((score, url))
    found.sort(key=lambda item: item[0])
    return [url for _score, url in found]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--only", default="")
    parser.add_argument("--limit", type=int, default=3)
    args = parser.parse_args()
    only = {p.strip() for p in args.only.split(",") if p.strip()} or None

    result = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
    found_total = 0

    for card_path in sorted(APPS.glob("*.json")):
        card = json.loads(card_path.read_text(encoding="utf-8"))
        ident, repo = card.get("id"), card.get("repo")
        if not ident or not repo or (only and ident not in only):
            continue
        if (ROOT / "screens" / ident).is_dir() or result.get(ident):
            continue

        ref = card.get("channel") or "main"
        if ref in ("releases", "tags", "catalog"):
            ref = "main"
        path = card.get("path") or ""

        pool = []
        if path:
            readme = fetch_readme(repo, ref, f"{path}/README.md")
            for url in matches(readme, require=None):
                pool += variants(url, repo, ref, path)
        readme = fetch_readme(repo, ref, "README.md")
        for url in matches(readme, require=ident):
            pool += variants(url, repo, ref, "")

        picked = []
        for url in pool:
            if url in picked:
                continue
            if head(url):
                picked.append(url)
            if len(picked) >= args.limit:
                break
        if picked:
            result[ident] = picked
            found_total += len(picked)
            print(f"ok   {ident}: {len(picked)}")

    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(result, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"кадров найдено: {found_total}; приложений с фото: {len(result)}")


if __name__ == "__main__":
    sys.exit(main())
