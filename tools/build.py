#!/usr/bin/env python3
"""Собирает catalog.json (schema 2) и README.md из карточек apps/*.json.

Запуск:
    python3 tools/build.py            # собрать catalog.json + README.md
    python3 tools/build.py --check    # только проверить карточки (для CI)

Карточка = один JSON в apps/. Схема описана в apps/_schema.md.
В catalog.json попадают только карточки с заполненным artifact: остальные
остаются в README как «ещё не собрано» — Store не умеет ставить компонент
без artifact{name,size,sha256,url}.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
APPS = ROOT / "apps"
CATALOG = ROOT / "catalog.json"
README = ROOT / "README.md"

REQUIRED = ("id", "title", "kind", "repo", "layout", "status", "license")
STATUSES = ("car-tested", "not-car-tested", "unknown", "broken")
STATUS_RU = {
    "car-tested": "проверено на машине",
    "not-car-tested": "только стенд/эмулятор",
    "unknown": "не проверено",
    "broken": "не работает",
}


def load_cards():
    cards, errors, warnings = [], [], []
    overrides = {}
    desc_file = ROOT / "data" / "descriptions.ru.json"
    if desc_file.exists():
        overrides = json.loads(desc_file.read_text(encoding="utf-8"))
    auto = {}
    auto_file = ROOT / "data" / "auto.json"
    if auto_file.exists():
        auto = json.loads(auto_file.read_text(encoding="utf-8"))
    for path in sorted(APPS.glob("*.json")):
        if path.name.startswith("_"):
            continue
        try:
            card = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{path.name}: невалидный JSON — {exc}")
            continue
        # Ручные описания лежат отдельно от карточек: harvest их не затирает.
        fix = overrides.get(card.get("id"))
        if fix:
            card.update({k: v for k, v in fix.items() if not k.startswith("_")})
        else:
            # черновая классификация — только там, где ручного текста нет
            draft = auto.get(card.get("id"))
            if draft:
                for key, value in draft.items():
                    if key == "category" and card.get("category") in (None, "other"):
                        card["category"] = value
                    elif not card.get(key):  # пустая строка от harvest не должна блокировать черновик
                        card[key] = value
        if not isinstance(card, dict):
            errors.append(f"{path.name}: ожидался объект карточки")
            continue
        card["_file"] = path.name
        cards.append(card)

    # Источники, у которых один id публикуют несколько авторов: приоритет — порядок
    # в sources.json (штатные первыми), затем имя файла.
    rank = {}
    if (ROOT / "sources.json").exists():
        for index, source in enumerate(json.loads((ROOT / "sources.json").read_text(encoding="utf-8"))["sources"]):
            rank[source["id"]] = index
    cards.sort(key=lambda c: (rank.get(c["_file"].split("__")[0], 999), c["_file"]))

    seen = {}
    for card in cards:
        name = card["_file"]
        for field in REQUIRED:
            if not card.get(field):
                errors.append(f"{name}: нет поля {field}")
        if not card.get("description_ru"):
            warnings.append(f"{name}: нет description_ru — в каталог пойдёт заголовок")
        if card.get("status") not in STATUSES:
            errors.append(f"{name}: status={card.get('status')!r}, допустимо {STATUSES}")
        if card.get("kind") not in ("app", "tool"):
            errors.append(f"{name}: kind={card.get('kind')!r}, допустимо app/tool")
        if card.get("id") in seen:
            warnings.append(f"{name}: дубль id {card.get('id')} (уже {seen[card['id']]}) — пропущен")
            card["_skip"] = True
            continue
        seen[card.get("id")] = name
    return cards, errors, warnings


def artifact_ready(card):
    art = card.get("artifact") or {}
    return all(art.get(k) for k in ("name", "size", "sha256", "url"))


def to_catalog(card):
    """Карточка -> компонент catalog.json (schema 2)."""
    requires = {}
    for item in card.get("requires") or []:
        if ">=" in item:
            dep, ver = item.split(">=", 1)
            requires[dep.strip()] = ver.strip()
        # capability вроде "renderer" в requirements каталога не выражается
    component = {
        "id": card["id"],
        "kind": card["kind"],
        "title": card["title"],
        "description": card.get("description_ru") or card["title"],
        "version": card["version"],
        "artifact": card["artifact"],
        "uninstallable": True,
        "mguHmi": card["mguHmi"],
    }
    # "build": "unit" — только для source-пакетов (их собирает голова);
    # готовый пакет из релизов идёт без build.
    if card.get("build") == "unit":
        component["build"] = "unit"
    if requires:
        component["requires"] = requires
    if card.get("author"):
        component["author"] = card["author"]
    if card.get("icon"):
        component["icon"] = card["icon"]
        component["iconSha256"] = card["iconSha256"]
    return component


CATEGORIES = [
    ("cluster", "Приборка и HUD"),
    ("diagnostics", "Диагностика и сервис"),
    ("performance", "Замеры и телеметрия"),
    ("data", "Данные с машины"),
    ("fun", "Музыка, видео, игры"),
    ("comfort", "Комфорт и салон"),
    ("system", "Система и сеть"),
    ("other", "Прочее"),
]


def extra_shots():
    """Кадры, найденные tools/shots_find.py (наш файл, не трогается harvest)."""
    global _EXTRA
    if _EXTRA is None:
        _EXTRA = {}
        path = ROOT / "data" / "screenshots.json"
        if path.exists():
            _EXTRA = json.loads(path.read_text(encoding="utf-8"))
    return _EXTRA


_EXTRA = None


def local_shots(card):
    """Скриншоты, скачанные tools/shots.py, важнее внешних ссылок."""
    folder = ROOT / "screens" / card["id"]
    if folder.is_dir():
        files = sorted(p for p in folder.iterdir() if p.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp", ".gif"))
        if files:
            return [f"{(ROOT / 'screens' / card['id'] / f.name).relative_to(ROOT).as_posix()}" for f in files]
    urls = list(card.get("screenshots") or [])
    urls += [u for u in (extra_shots().get(card["id"]) or []) if u not in urls]
    return urls


def plural(n, forms):
    """forms = (одно, два, много)"""
    n = abs(n) % 100
    if 10 < n < 20:
        return forms[2]
    n = n % 10
    return forms[0] if n == 1 else forms[1] if 2 <= n <= 4 else forms[2]


def anchor(title):
    clean = re.sub(r"[^\w\s-]", "", title.lower().replace("ё", "е"), flags=re.UNICODE)
    return "#" + re.sub(r"\s+", "-", clean.strip())


def short(text, limit=150):
    """Обрезка описания для таблиц: полный текст живёт в карточке."""
    text = (text or "").strip()
    if len(text) <= limit:
        return text
    cut = text[:limit].rsplit(" ", 1)[0]
    return cut + "…"


def meta_line(card):
    parts = ["/".join(card["mguHmi"]), STATUS_RU[card["status"]], card["license"]]
    if card.get("requires"):
        parts.append("нужен: " + ", ".join(f"`{r}`" for r in card["requires"][:2]))
    return " · ".join(parts)


def is_draft(card):
    text = (card.get("description_ru") or "").lower()
    return text.startswith(("копия", "служебный компонент"))


def render_readme(cards):
    ready = [c for c in cards if artifact_ready(c)]
    site = json.loads((ROOT / "site.json").read_text(encoding="utf-8")) if (ROOT / "site.json").exists() else {}
    repo = site.get("repo", "<owner>/<repo>")
    raw_url = "https://raw.githubusercontent.com/{repo}/{branch}/{path}catalog.json".format(
        repo=repo, branch=site.get("branch", "main"), path=site.get("path", ""))
    sources = json.loads((ROOT / "sources.json").read_text(encoding="utf-8"))["sources"] if (ROOT / "sources.json").exists() else []
    owner, _, name = repo.partition("/")
    site_url = f"https://{owner.lower()}.github.io/{name}/" if owner and name and "<" not in repo else ""
    featured_file = ROOT / "data" / "featured.json"
    featured_ids = json.loads(featured_file.read_text(encoding="utf-8")) if featured_file.exists() else []
    by_id = {c["id"]: c for c in cards}

    main_cards = [c for c in cards if not is_draft(c)]
    drafts = [c for c in cards if is_draft(c)]

    lines = [
        "# Приложения для BMW MGU",
        "",
        f"**{len(cards)} {plural(len(cards), ('приложение', 'приложения', 'приложений'))}** · "
        f"{len(ready)} с готовым пакетом · {len(sources)} источников · обновляется каждый день",
        "",
        "Что запускается на головных устройствах BMW MGU (iDrive 7 / iDrive 8): что делает, "
        "чем уникально, где грабли, как выглядит и откуда ставится.",
        "",
    ]
    if site_url:
        lines += [f"**Сайт с поиском, фильтрами и страницами приложений:** {site_url}", ""]
    lines += [
        "## Поставить в машину",
        "",
        "1. Store → **Settings → Sources → Add source**",
        "2. Вставьте каталог:",
        "",
        f"   ```\n   {raw_url}\n   ```",
        "",
        f"3. Либо добавьте репозиторий `{repo}` целиком и выберите релиз `catalog`.",
        "",
        "В каталоге видны только приложения с готовым пакетом. Остальные ставятся из источника "
        "автора — он указан в карточке каждого приложения.",
        "",
        "## Что внутри",
        "",
        "| Раздел | Приложений | Например |",
        "|---|---|---|",
    ]
    for key, title in CATEGORIES:
        group = [c for c in main_cards if (c.get("category") or "other") == key]
        if not group:
            continue
        examples = ", ".join(c["title"] for c in sorted(group, key=lambda c: c["title"].lower())[:3])
        lines.append(f"| [{title}]({anchor(title)}) | {len(group)} | {examples} |")
    lines += ["", f"Плюс {len(drafts)} {plural(len(drafts), ('копия и служебный компонент', 'копии и служебных компонента', 'копий и служебных компонентов'))} — свёрнуты в конце страницы.", ""]

    if featured_ids:
        lines += ["## Рекомендую начать с", ""]
        for ident in featured_ids:
            card = by_id.get(ident)
            if not card:
                continue
            shots = local_shots(card)
            if shots:
                lines += [f"![{card['title']}]({shots[0]})", ""]
            lines += [
                f"### {card['title']}",
                "",
                card.get("description_ru") or card["title"],
                "",
            ]
            if card.get("unique_ru"):
                lines += [f"> {card['unique_ru']}", ""]
            lines += [f"{meta_line(card)} · [репозиторий]({card['links']['repo']})", ""]

    lines += ["## Все приложения", ""]
    for key, title in CATEGORIES:
        group = [c for c in main_cards if (c.get("category") or "other") == key]
        if not group:
            continue
        lines += [
            "<details>",
            f"<summary><b>{title}</b> — {len(group)}</summary>",
            "",
            "| Приложение | Что делает | HMI | Статус | Лицензия |",
            "|---|---|---|---|---|",
        ]
        for card in sorted(group, key=lambda c: c["title"].lower()):
            lines.append(
                "| [{title}]({repo}) | {desc} | {hmi} | {status} | {lic} |".format(
                    title=card["title"],
                    repo=card["links"]["repo"],
                    desc=short(card.get("description_ru") or card["title"]),
                    hmi="/".join(card["mguHmi"]),
                    status=STATUS_RU[card["status"]],
                    lic=card["license"],
                )
            )
        lines += ["", "</details>", ""]

    with_shots = [c for c in main_cards if local_shots(c)]
    if with_shots:
        lines += [
            "<details>",
            f"<summary><b>Как это выглядит</b> — {len(with_shots)} приложений со скриншотами</summary>",
            "",
        ]
        for card in sorted(with_shots, key=lambda c: c["title"].lower()):
            shots = local_shots(card)
            lines += [f"**{card['title']}**", "", f"![{card['title']}]({shots[0]})", ""]
        lines += ["</details>", ""]

    if drafts:
        lines += [
            "<details>",
            f"<summary><b>Копии и служебные компоненты</b> — {len(drafts)}</summary>",
            "",
            "Копии чужих приложений под своим id и служебные процессы, у которых нет своего экрана. "
            "Ставятся автоматически вместе с приложением; отдельная плитка им не нужна.",
            "",
        ]
        for card in sorted(drafts, key=lambda c: c["title"].lower()):
            lines.append(f"- **{card['title']}** — `{card['id']}` · {short(card.get('description_ru'), 110)}")
        lines += ["", "</details>", ""]

    lines += [
        "<details>",
        "<summary><b>Правила базы</b></summary>",
        "",
        "- В репозитории нет ни BMW SDK, ни собранных `javascript/app.js` — только карточки, описания, фото и ссылки.",
        "- Версия фиксируется коммитом и sha256; «последняя» версия без пина в каталог не попадает.",
        "- Лицензия указывается всегда; PolyForm Noncommercial/Strict и пакеты без исходников не зеркалируются.",
        "- Статус «проверено на машине» ставится только после запуска на реальной голове.",
        "- Скриншоты взяты из документации авторов и лежат локально в `screens/` — ссылки не умрут вместе с чужим репозиторием.",
        "",
        "</details>",
        "",
    ]
    return "\n".join(lines)


def main():
    check_only = "--check" in sys.argv
    cards, errors, warnings = load_cards()
    for warning in warnings:
        print(f"ВНИМАНИЕ  {warning}", file=sys.stderr)
    for error in errors:
        print(f"ОШИБКА  {error}", file=sys.stderr)
    if errors:
        return 1

    active = [c for c in cards if not c.get("_skip")]
    ready = [c for c in active if artifact_ready(c)]
    catalog = {"schema": 2, "components": [to_catalog(c) for c in ready]}
    print(f"карточек: {len(active)}, в каталоге: {len(ready)}, ждут сборки: {len(active) - len(ready)}")
    if check_only:
        return 0

    CATALOG.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    README.write_text(render_readme(active), encoding="utf-8")
    index = [{"id": c["id"], "title": c["title"], "category": c.get("category") or "other",
              "manual": bool(c.get("description_ru") and c["id"] in json.loads(
                  (ROOT / "data" / "descriptions.ru.json").read_text(encoding="utf-8"))
                  if (ROOT / "data" / "descriptions.ru.json").exists() else False)}
             for c in active]
    (ROOT / "data" / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"записано: {CATALOG.name}, {README.name}, data/index.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
