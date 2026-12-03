#!/usr/bin/env python3
"""Черновая классификация карточек, для которых ещё нет ручного описания.

    python3 tools/classify.py

Пишет data/auto.json: категория + одна честная строка «что это».
Ручные описания из data/descriptions.ru.json всегда важнее — они накладываются
поверх (build.py читает manual, затем auto).
Задача скрипта — не придумать текст за автора, а не оставлять в базе строки
вида «Active Sound — Active Sound».
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
APPS = ROOT / "apps"
OUT = ROOT / "data" / "auto.json"

# чей это набор (по префиксу id) — чтобы копии не выглядели как самостоятельные приложения
FAMILIES = {
    "dimon": "DimonPrograms",
    "aurelm": "aurelmarius",
    "aref": "arefahmad",
    "jap": "JustAnotherPU",
    "marku": "istt1899",
    "perea": "Perea Performance",
    "adam": "pinguinooo",
    "mx": "cruzen991",
    "benspa": "benspa900",
}

# служебные компоненты: отдельной плитки нет, нужны приложению
SERVICE = re.compile(r"(-d|-net|-bridge|-port|-pcm|-service|-helper|-dsp|_service|_bridge|_net|_port|_dsp)$")

CATEGORY_RULES = [
    ("cluster", r"cluster|hud|gauge|dash|theme|layout|kombi|shift|lyrics|gear|tach|tacho|cluster|speed_limit|waze"),
    ("diagnostics", r"dtc|fault|diag|service|warm|health|dpf|carcare|care|inspection|scan|misfire"),
    ("performance", r"drag|dyno|gforce|brake|redline|vitals|track|lap|race|pull|boost|live_data|telemetry"),
    ("fun", r"video|youtube|music|spotify|tidal|rutube|vk|game|arcade|pinball|chess|tetris|doom|retro|snake|solitaire|blackjack|doodle|nardy|backgammon|steam|moonride|stream|tube"),
    ("comfort", r"seat|ambient|light|heat|climate|comfort|wheel|gentleman|exit"),
    ("system", r"monitor|system|node|tailscale|proxy|browser|wireproxy|cams|camera|airplay|cast|mirror|terminal|equalizer|sound|audio"),
]


def category(card):
    haystack = f"{card['id']} {card.get('title','')}".lower()
    for name, pattern in CATEGORY_RULES:
        if re.search(pattern, haystack):
            return name
    return "other"


def family(card):
    ident = card["id"].lower()
    for prefix, owner in FAMILIES.items():
        if ident.startswith(prefix + "_") or ident.startswith(prefix + "-"):
            return owner
    return None


def describe(card):
    """Одна строка, если ручного описания нет."""
    ident = card["id"]
    title = card.get("title") or ident
    owner = family(card)
    service = bool(SERVICE.search(ident))
    repo = card.get("repo", "")

    if service:
        return {
            "category": "system",
            "description_ru": f"Служебный компонент набора `{repo}`: отдельной плитки нет, нужен приложению, которое без него не работает.",
            "limits_ru": "Ставится вместе с приложением, а не само по себе; в списке приложений выглядит как строка без экрана.",
        }
    if owner:
        base = ident.split("_", 1)[-1].replace("_", " ")
        return {
            "category": category(card),
            "description_ru": f"Копия приложения «{base}» в наборе {owner}: те же экраны, но со своими правками автора набора.",
            "unique_ru": f"Оправдано, только если правки {owner} вам нужны: отличаются раскладкой или добавленными возможностями.",
            "limits_ru": "Если причины нет — ставьте оригинал из базового источника: он обновляется чаще и проверен на машине.",
        }
    return {
        "category": category(card),
        "description_ru": f"Приложение `{ident}` из `{repo}`; описание в базе пока не написано.",
        "limits_ru": "Не проверено: смотрите README автора.",
    }


def main():
    manual = {}
    manual_file = ROOT / "data" / "descriptions.ru.json"
    if manual_file.exists():
        manual = json.loads(manual_file.read_text(encoding="utf-8"))

    auto = {}
    for path in sorted(APPS.glob("*.json")):
        card = json.loads(path.read_text(encoding="utf-8"))
        ident = card["id"]
        if ident in manual:  # ручное описание важнее
            continue
        auto[ident] = describe(card)

    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(auto, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    from collections import Counter
    stats = Counter(item["category"] for item in auto.values())
    print(f"карточек без ручного описания: {len(auto)}; по категориям: {dict(stats)}")


if __name__ == "__main__":
    main()
