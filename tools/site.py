#!/usr/bin/env python3
"""Собирает статический сайт каталога в docs/ (GitHub Pages).

    python3 tools/site.py

Страницы:
  docs/index.html      — витрина: поиск, фильтры, карточки
  docs/app/<id>.html   — страница приложения: фото, галерея, три блока текста
  docs/assets/site.css — оформление
  docs/assets/site.js  — фильтры и поиск (без зависимостей)

Картинки не копируются: сайт ссылается на raw.githubusercontent того же
репозитория, поэтому docs/ не разрастается вдвое.
"""
import html
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build as catalog  # noqa: E402  (карточки, описания, скриншоты)

ROOT = catalog.ROOT
DOCS = ROOT / "docs"
SITE = json.loads((ROOT / "site.json").read_text(encoding="utf-8")) if (ROOT / "site.json").exists() else {}
REPO = SITE.get("repo", "MaestroMikael/mgu-apps-catalog")
BRANCH = SITE.get("branch", "main")
RAW = f"https://raw.githubusercontent.com/{REPO}/{BRANCH}/"
CATALOG_URL = f"{RAW}{SITE.get('path', '')}catalog.json"

CSS = """
:root{--bg:#0e1013;--card:#171a1f;--line:#262b33;--text:#e8eaed;--dim:#9aa3ad;--accent:#3d7eff;--ok:#2fbf71;--warn:#e0a52b}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--text);font:15px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Arial,sans-serif}
a{color:var(--accent);text-decoration:none}
a:hover{text-decoration:underline}
.wrap{max-width:1180px;margin:0 auto;padding:28px 20px 60px}
header.top{border-bottom:1px solid var(--line);padding-bottom:18px;margin-bottom:22px}
h1{font-size:28px;margin:0 0 6px}
.sub{color:var(--dim);margin:0}
.counts{margin:12px 0 0;color:var(--dim);font-size:14px}
.counts b{color:var(--text)}
.install{margin-top:16px;background:var(--card);border:1px solid var(--line);border-radius:10px;padding:14px 16px}
.install code{display:block;margin-top:8px;font-size:12px;word-break:break-all;color:#cfd6de}
.controls{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:22px 0 16px}
input[type=search]{flex:1;min-width:220px;background:var(--card);border:1px solid var(--line);color:var(--text);border-radius:8px;padding:10px 12px;font-size:14px}
.chip{background:var(--card);border:1px solid var(--line);color:var(--dim);border-radius:999px;padding:7px 13px;font-size:13px;cursor:pointer}
.chip.on{color:#fff;border-color:var(--accent);background:#16233d}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:16px}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;overflow:hidden;display:flex;flex-direction:column}
.card .shot{aspect-ratio:16/9;background:#0b0d10;display:flex;align-items:center;justify-content:center;color:#3a4250;font-size:12px}
.card .shot img{width:100%;height:100%;object-fit:cover;display:block}
.card .body{padding:12px 14px 14px;display:flex;flex-direction:column;gap:6px;flex:1}
.card h3{margin:0;font-size:16px}
.card p{margin:0;color:var(--dim);font-size:13px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.badges{display:flex;gap:6px;flex-wrap:wrap;margin-top:auto;padding-top:8px}
.b{font-size:11px;border:1px solid var(--line);border-radius:6px;padding:2px 7px;color:var(--dim)}
.b.ok{color:var(--ok);border-color:#1f4d36}
.b.warn{color:var(--warn);border-color:#4d3d16}
.meta{color:var(--dim);font-size:13px;margin:10px 0 18px}
.blocks{display:grid;gap:14px;margin:22px 0}
.block{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:14px 16px}
.block h2{margin:0 0 6px;font-size:13px;text-transform:uppercase;letter-spacing:.06em;color:var(--dim)}
.block p{margin:0}
.hero{width:100%;border-radius:12px;border:1px solid var(--line);display:block;margin:8px 0 18px}
.gallery{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:12px;margin:8px 0 0}
.gallery img{width:100%;border-radius:10px;border:1px solid var(--line)}
footer{margin-top:42px;padding-top:18px;border-top:1px solid var(--line);color:var(--dim);font-size:13px}
.back{display:inline-block;margin-bottom:14px;font-size:14px}
"""

JS = """
const state = {q: '', cat: 'all'};
function apply(){
  const q = state.q.toLowerCase();
  document.querySelectorAll('[data-app]').forEach(el => {
    const okCat = state.cat === 'all' || el.dataset.cat === state.cat;
    const okQ = !q || el.dataset.search.includes(q);
    el.style.display = (okCat && okQ) ? '' : 'none';
  });
  const visible = [...document.querySelectorAll('[data-app]')].filter(el => el.style.display !== 'none').length;
  const out = document.getElementById('shown');
  if (out) out.textContent = visible;
}
document.addEventListener('DOMContentLoaded', () => {
  const search = document.getElementById('q');
  if (search) search.addEventListener('input', e => { state.q = e.target.value; apply(); });
  document.querySelectorAll('.chip').forEach(chip => chip.addEventListener('click', () => {
    document.querySelectorAll('.chip').forEach(c => c.classList.remove('on'));
    chip.classList.add('on');
    state.cat = chip.dataset.cat;
    apply();
  }));
  const copy = document.getElementById('copy');
  if (copy) copy.addEventListener('click', async () => {
    try { await navigator.clipboard.writeText(copy.dataset.url); copy.textContent = 'скопировано'; }
    catch (e) { copy.textContent = 'не вышло — скопируйте вручную'; }
  });
});
"""

BADGE_STATUS = {"car-tested": "ok", "not-car-tested": "warn", "unknown": "", "broken": "warn"}


def esc(text):
    return html.escape(text or "")


def shot_url(path):
    return path if path.startswith("http") else RAW + path


def status_label(card):
    return catalog.STATUS_RU[card["status"]]


def badges(card):
    out = ["".join(f'<span class="b">{h}</span>' for h in card["mguHmi"])]
    out.append(f'<span class="b {BADGE_STATUS.get(card["status"], "")}">{esc(status_label(card))}</span>')
    out.append(f'<span class="b">{esc(card["license"])}</span>')
    if catalog.artifact_ready(card):
        out.append('<span class="b ok">пакет готов</span>')
    return "".join(out)


def page(title, body, root=""):
    return f"""<!doctype html>
<html lang="ru"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<link rel="stylesheet" href="{root}assets/site.css">
</head><body><div class="wrap">
{body}
<footer>Неофициальный каталог. BMW, iDrive и MGU — товарные знаки BMW AG.
Данные собраны из открытых репозиториев авторов приложений.</footer>
</div><script src="{root}assets/site.js"></script></body></html>"""


def index_page(cards, main_cards, featured):
    by_id = {c["id"]: c for c in cards}
    chips = ['<button class="chip on" data-cat="all">Все</button>']
    for key, title in catalog.CATEGORIES:
        if any((c.get("category") or "other") == key for c in main_cards):
            chips.append(f'<button class="chip" data-cat="{key}">{esc(title)}</button>')

    grid = []
    featured_ids = set(featured)
    for card in sorted(main_cards, key=lambda c: c["title"].lower()):
        if card["id"] in featured_ids:
            continue  # уже показано в «Рекомендую»
        shots = catalog.local_shots(card)
        image = f'<img src="{shot_url(shots[0])}" alt="" loading="lazy">' if shots else "нет фото"
        search = " ".join([card["title"], card.get("description_ru") or "", card["id"], card["license"]]).lower()
        grid.append(f"""<a class="card" data-app data-cat="{card.get('category') or 'other'}" data-search="{esc(search)}" href="app/{card['id']}.html">
<div class="shot">{image}</div>
<div class="body"><h3>{esc(card['title'])}</h3>
<p>{esc(card.get('description_ru') or '')}</p>
<div class="badges">{badges(card)}</div></div></a>""")

    featured_html = []
    for ident in featured:
        card = by_id.get(ident)
        if not card:
            continue
        shots = catalog.local_shots(card)
        if shots:
            featured_html.append(f'<a class="card" data-app data-cat="all" data-search="{esc(card["title"].lower())}" href="app/{card["id"]}.html">'
                                 f'<div class="shot"><img src="{shot_url(shots[0])}" alt="" loading="lazy"></div>'
                                 f'<div class="body"><h3>{esc(card["title"])}</h3>'
                                 f'<p>{esc(card.get("unique_ru") or card.get("description_ru") or "")}</p>'
                                 f'<div class="badges">{badges(card)}</div></div></a>')

    body = f"""<header class="top">
<h1>Приложения для BMW MGU</h1>
<p class="sub">iDrive 7 / iDrive 8 — что поставить, что оно делает и как выглядит</p>
<p class="counts"><b>{len(cards)}</b> {catalog.plural(len(cards), ('приложение', 'приложения', 'приложений'))} ·
<b>{len([c for c in cards if catalog.artifact_ready(c)])}</b> с готовым пакетом ·
в списке <b id="shown">{len(grid)}</b> · копии и службы — {len(cards) - len(main_cards)}</p>
<div class="install">Каталог как источник Store:
<code>{esc(CATALOG_URL)}</code>
<button class="chip" id="copy" data-url="{esc(CATALOG_URL)}">копировать</button></div>
</header>
<div class="controls"><input id="q" type="search" placeholder="Поиск: приборка, DPF, Spotify…">{"".join(chips)}</div>
<h2 style="font-size:18px;margin:26px 0 12px">Рекомендую начать с</h2>
<div class="grid">{"".join(featured_html)}</div>
<h2 style="font-size:18px;margin:30px 0 12px">Все приложения</h2>
<div class="grid">{"".join(grid)}</div>"""
    return page("Приложения для BMW MGU", body)


def app_page(card, cards):
    shots = catalog.local_shots(card)
    hero = f'<img class="hero" src="{shot_url(shots[0])}" alt="">' if shots else ""
    gallery = ""
    if len(shots) > 1:
        gallery = '<div class="gallery">' + "".join(f'<img src="{shot_url(s)}" alt="" loading="lazy">' for s in shots[1:]) + "</div>"

    blocks = [("Что делает", card.get("description_ru")), ("Чем отличается", card.get("unique_ru")),
              ("На что смотреть", card.get("limits_ru"))]
    blocks_html = "".join(
        f'<div class="block"><h2>{name}</h2><p>{esc(text)}</p></div>' for name, text in blocks if text)

    install = ""
    if catalog.artifact_ready(card):
        install = (f'<div class="block"><h2>Как поставить</h2><p>Добавьте каталог в Store → '
                   f'Settings → Sources → Add source: <code>{esc(CATALOG_URL)}</code></p></div>')
    else:
        install = (f'<div class="block"><h2>Как поставить</h2><p>Готового пакета в каталоге нет — '
                   f'добавьте источник автора: <a href="{esc(card["links"]["repo"])}">{esc(card["repo"])}</a> '
                   f'({esc(card["layout"])}).</p></div>')

    body = f"""<a class="back" href="../index.html">← все приложения</a>
<h1>{esc(card['title'])}</h1>
<p class="meta">{badges(card)}</p>
{hero}
<div class="blocks">{blocks_html}</div>
{gallery}
<div class="blocks">{install}
<div class="block"><h2>Ссылки</h2><p><a href="{esc(card['links']['repo'])}">репозиторий автора</a>
{f' · <a href="{esc(card["links"]["readme"])}">README</a>' if card.get("links", {}).get("readme") else ''}
{f' · исходники: {esc(card["repo"])}' if card.get("path") else ''}</p></div></div>"""
    return page(card["title"], body, root="../")


def main():
    cards, errors, _warnings = catalog.load_cards()
    if errors:
        for error in errors:
            print("ОШИБКА ", error, file=sys.stderr)
        return 1
    cards = [c for c in cards if not c.get("_skip")]
    main_cards = [c for c in cards if not catalog.is_draft(c)]
    featured_file = ROOT / "data" / "featured.json"
    featured = json.loads(featured_file.read_text(encoding="utf-8")) if featured_file.exists() else []

    (DOCS / "app").mkdir(parents=True, exist_ok=True)
    (DOCS / "assets").mkdir(parents=True, exist_ok=True)
    (DOCS / ".nojekyll").write_text("", encoding="utf-8")
    (DOCS / "assets" / "site.css").write_text(CSS.strip() + "\n", encoding="utf-8")
    (DOCS / "assets" / "site.js").write_text(JS.strip() + "\n", encoding="utf-8")
    (DOCS / "index.html").write_text(index_page(cards, main_cards, featured), encoding="utf-8")

    for card in cards:
        (DOCS / "app" / f"{card['id']}.html").write_text(app_page(card, cards), encoding="utf-8")
    print(f"сайт собран: {len(cards)} страниц приложений, избранных {len(featured)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
