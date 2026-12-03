#!/usr/bin/env python3
"""Скачивает скриншоты из карточек в screens/<id>/.

    python3 tools/shots.py              # все карточки
    python3 tools/shots.py --only redline,doom
    python3 tools/shots.py --limit 2    # не больше двух фото на приложение

Зачем локальные файлы: ссылки на чужие репозитории умирают, а README должен
показывать картинку и через год. После скачивания build.py сам подставит
локальные пути вместо внешних ссылок.
"""
import argparse
import json
import pathlib
import sys
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
APPS = ROOT / "apps"
SCREENS = ROOT / "screens"
MAX_BYTES = 4 * 1024 * 1024
ALLOWED = {".png", ".jpg", ".jpeg", ".webp"}


def download(url, target_dir, index):
    headers = {"User-Agent": "mgu-apps-catalog/1.0"}
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = resp.read(MAX_BYTES + 1)
        ctype = (resp.headers.get("Content-Type") or "").lower()
    if len(data) > MAX_BYTES:
        raise ValueError("файл больше 4 МБ")
    suffix = ".png" if "png" in ctype else ".jpg" if "jpeg" in ctype or "jpg" in ctype else ".webp"
    if pathlib.Path(url.split("?")[0]).suffix.lower() in ALLOWED:
        suffix = pathlib.Path(url.split("?")[0]).suffix.lower()
    path = target_dir / f"{index:02d}{suffix}"
    path.write_bytes(data)
    return path, len(data)


def run(only=None, limit=3):
    SCREENS.mkdir(exist_ok=True)
    extra = {}
    extra_file = ROOT / "data" / "screenshots.json"
    if extra_file.exists():
        extra = json.loads(extra_file.read_text(encoding="utf-8"))
    total = saved = failed = 0
    for card_file in sorted(APPS.glob("*.json")):
        card = json.loads(card_file.read_text(encoding="utf-8"))
        if only and card["id"] not in only:
            continue
        urls = list(card.get("screenshots") or [])
        urls += [u for u in (extra.get(card["id"]) or []) if u not in urls]
        urls = urls[:limit]
        if not urls:
            continue
        target = SCREENS / card["id"]
        target.mkdir(exist_ok=True)
        if any(p.suffix.lower() in ALLOWED for p in target.iterdir()):
            continue  # уже скачано — не перекачиваем
        for index, url in enumerate(urls, start=1):
            total += 1
            try:
                path, size = download(url, target, index)
                saved += 1
                print(f"ok   {card['id']} <- {url} ({size} б)")
            except (urllib.error.URLError, ValueError, OSError) as exc:
                failed += 1
                print(f"fail {card['id']} <- {url}: {exc}", file=sys.stderr)
    print(f"скриншотов: попыток {total}, сохранено {saved}, ошибок {failed}")
    return 0 if failed == 0 else 2


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--only", default="")
    parser.add_argument("--limit", type=int, default=3)
    args = parser.parse_args()
    only = {part.strip() for part in args.only.split(",") if part.strip()} or None
    return run(only, args.limit)


if __name__ == "__main__":
    sys.exit(main())
