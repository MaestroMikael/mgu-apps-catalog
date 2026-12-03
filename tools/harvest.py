#!/usr/bin/env python3
"""Собирает карточки приложений из источников MGU Store.

    python3 tools/harvest.py                 # обойти все источники из sources.json
    python3 tools/harvest.py --only bimmer-lab,hexlay-apps
    python3 tools/harvest.py --selftest      # проверить разбор без сети
    GITHUB_TOKEN=... python3 tools/harvest.py   # 5000 запросов/час вместо 60

Что делает:
  * читает sources.json (repo + раскладка);
  * тянет mgu-repo.json / catalog.json / релизы и достаёт компоненты;
  * обновляет в apps/<file>.json только «авто»-поля (версия, артефакт, пин,
    звёзды, дата проверки), ручные описания и статусы не трогает;
  * пишет отчёт state/upstream.json — что живо, что 404, что изменилось.

Требования: только стандартная библиотека Python 3.8+.
"""
import argparse
import json
import os
import pathlib
import re
import sys
import time
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
APPS = ROOT / "apps"
STATE = ROOT / "state"
SOURCES = ROOT / "sources.json"
TGZ = re.compile(r"^(?P<id>[A-Za-z0-9_.-]+)@(?P<ver>\d+\.\d+\.\d+)\.tgz$")

API = "https://api.github.com"
RAW = "https://raw.githubusercontent.com"
TOKEN = os.environ.get("GITHUB_TOKEN", "").strip()
CALLS = {"api": 0}


# ---------- сеть ----------

def http(url, raw=False, retries=2):
    """GET с учётом лимитов. raw=True — raw.githubusercontent (без лимита API)."""
    headers = {"User-Agent": "mgu-catalog-harvester", "Accept": "application/vnd.github+json"}
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    if not raw:
        CALLS["api"] += 1
    for attempt in range(retries + 1):
        req = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return resp.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as exc:
            body = exc.read().decode("utf-8", "replace")
            if exc.code == 404:
                return None
            if exc.code == 403 and "rate limit" in body.lower() and attempt < retries:
                print("… лимит GitHub API, пауза 60 с (лучше задать GITHUB_TOKEN)", file=sys.stderr)
                time.sleep(60)
                continue
            if exc.code == 403 and "rate limit" in body.lower():
                raise SystemExit("лимит GitHub API исчерпан — запустите с GITHUB_TOKEN")
            raise
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            # обрыв сети/DNS/таймаут на одном запросе не должен ронять весь обход
            if attempt < retries:
                print(f"… сеть: {exc}, повтор через 3 с", file=sys.stderr)
                time.sleep(3)
                continue
            print(f"… сеть: {exc}, запрос пропущен", file=sys.stderr)
            return None
    return None


def api_json(path):
    body = http(API + path)
    return json.loads(body) if body else None


def raw_json(repo, ref, name):
    body = http(f"{RAW}/{repo}/{ref}/{name}", raw=True)
    if not body or body.lstrip().startswith("404"):
        return None
    try:
        return json.loads(body)
    except json.JSONDecodeError:
        return None


# ---------- разбор раскладок ----------

def components_from_repo_tree(repo, ref, manifest):
    """mgu-repo.json -> [(id, path|None, extra), ...]"""
    found = []
    for entry in manifest.get("components") or []:
        found.append((entry["id"], entry.get("path"), entry))
    apps = manifest.get("apps") or {}
    if apps.get("path", "").endswith("*"):
        base = apps["path"].rstrip("/*")
        listing = api_json(f"/repos/{repo}/contents/{base}?ref={ref}") or []
        exclude = set(apps.get("exclude") or [])
        for item in listing:
            if item.get("type") == "dir" and item["name"] not in exclude:
                found.append((item["name"], f"{base}/{item['name']}", {}))
    return found


def components_from_release(repo, tag):
    """Релиз -> компоненты с готовыми артефактами (через digest от GitHub)."""
    releases = api_json(f"/repos/{repo}/releases?per_page=30") or []
    release = next((r for r in releases if r.get("tag_name") == tag), None)
    if release is None and releases:
        release = releases[0]
    if release is None:
        return [], None
    catalog, artifacts = None, {}
    for asset in release.get("assets") or []:
        name = asset.get("name", "")
        if name == "catalog.json":
            catalog = json.loads(http(asset["browser_download_url"], raw=True) or "{}")
        match = TGZ.match(name)
        if match:
            artifacts[match.group("id")] = {
                "name": name,
                "size": asset["size"],
                "sha256": (asset.get("digest") or "").replace("sha256:", ""),
                "url": asset["browser_download_url"],
            }
    components = []
    for comp in (catalog or {}).get("components") or []:
        art = comp.get("artifact") or artifacts.get(comp["id"])
        components.append((comp["id"], art, comp))
    for cid, art in artifacts.items():
        if cid not in {c[0] for c in components}:
            components.append((cid, art, {}))
    return components, release.get("tag_name")


def components_from_catalog(repo, ref):
    data = raw_json(repo, ref, "catalog.json")
    if not data:
        return []
    return [(c["id"], c.get("artifact"), c) for c in data.get("components") or []]


# ---------- карточки ----------

MANUAL = ("description_ru", "unique_ru", "limits_ru", "status", "testedOn",
          "safe", "screenshots", "links", "requires", "mguHmi", "internet")


def card_name(source_id, component_id):
    return f"{source_id}__{component_id}.json"


def merge_card(source, repo_info, component_id, path, extra, artifact):
    """Обновляет авто-поля существующей карточки или создаёт новую."""
    filename = card_name(source["id"], component_id)
    file = APPS / filename
    card = json.loads(file.read_text(encoding="utf-8")) if file.exists() else {}
    fresh = not card

    card.setdefault("id", component_id)
    card.setdefault("title", extra.get("title") or component_id.replace("_", " ").title())
    card.setdefault("kind", "app")
    card["repo"] = source["repo"]
    card["path"] = path
    card["layout"] = source["layout"]
    card["channel"] = source.get("channel")
    if artifact:
        card["version"] = (artifact["name"].split("@")[-1] or "").replace(".tgz", "") or card.get("version")
        card["artifact"] = artifact
    if fresh:
        card.update({
            "category": "other",
            "license": source.get("license", "не указана"),
            "requires": [], "mguHmi": ["ID7"], "internet": False,
            "safe": {"readOnly": True, "commands": False, "root": False},
            "status": "unknown", "testedOn": None,
            "description_ru": "", "unique_ru": "", "limits_ru": "",
            "screenshots": [], "links": {"repo": f"https://github.com/{source['repo']}"},
        })
    card["upstream"] = {
        "stars": (repo_info or {}).get("stargazers_count"),
        "pushed_at": ((repo_info or {}).get("pushed_at") or "")[:10],
        "archived": (repo_info or {}).get("archived"),
        "license": ((repo_info or {}).get("license") or {}).get("spdx_id"),
    }
    card["checked_at"] = time.strftime("%Y-%m-%d")
    file.write_text(json.dumps(card, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return filename, fresh


def process_source(source, report, stats):
    """Один источник. Ошибки наружу не пробрасываются: обход продолжается."""
    repo = source["repo"]
    info = api_json(f"/repos/{repo}")
    if info is None:
        report.append({"source": source["id"], "repo": repo, "status": "404"})
        stats["failed"] += 1
        return
    ref = info.get("default_branch", "main")
    if source["layout"] == "repo-tree":
        manifest = raw_json(repo, source.get("channel") or ref, "mgu-repo.json")
        if not manifest:
            report.append({"source": source["id"], "repo": repo, "status": "нет mgu-repo.json"})
            stats["failed"] += 1
            return
        found = [(cid, path, extra, None) for cid, path, extra in
                 components_from_repo_tree(repo, ref, manifest)]
    elif source["layout"] == "releases":
        comps, _tag = components_from_release(repo, source.get("channel", "catalog"))
        found = [(cid, None, extra, art) for cid, art, extra in comps]
    elif source["layout"] == "catalog":
        found = [(cid, None, extra, art) for cid, art, extra in
                 components_from_catalog(repo, source.get("channel") or ref)]
    else:
        report.append({"source": source["id"], "repo": repo,
                       "status": f"неизвестная раскладка {source['layout']}"})
        stats["failed"] += 1
        return

    for cid, path, extra, art in found:
        _, fresh = merge_card(source, info, cid, path, extra, art)
        stats["created" if fresh else "updated"] += 1
    report.append({"source": source["id"], "repo": repo, "status": "ok",
                   "components": len(found), "stars": info.get("stargazers_count"),
                   "pushed_at": (info.get("pushed_at") or "")[:10]})


def harvest(only=None):
    config = json.loads(SOURCES.read_text(encoding="utf-8"))
    STATE.mkdir(exist_ok=True)
    report = []
    stats = {"created": 0, "updated": 0, "failed": 0, "errors": 0}

    for source in config["sources"]:
        if only and source["id"] not in only:
            continue
        try:
            process_source(source, report, stats)
        except Exception as exc:  # один упавший источник не должен убивать обход
            stats["errors"] += 1
            report.append({"source": source["id"], "repo": source["repo"],
                           "status": f"ошибка: {type(exc).__name__}: {exc}"})
            print(f"ошибка  {source['id']}: {type(exc).__name__}: {exc}", file=sys.stderr)

    (STATE / "upstream.json").write_text(
        json.dumps({"checked_at": time.strftime("%Y-%m-%dT%H:%M:%S"), "api_calls": CALLS["api"],
                    "sources": report}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"источников: {len(report)}, новых карточек: {stats['created']}, "
          f"обновлено: {stats['updated']}, пропущено: {stats['failed']}, "
          f"ошибок: {stats['errors']}, вызовов API: {CALLS['api']}")
    return 0 if stats["errors"] == 0 or stats["created"] or stats["updated"] else 2


# ---------- самопроверка без сети ----------

def selftest():
    manifest = {"apps": {"path": "apps/*", "exclude": ["_template"]},
                "components": [{"id": "tool_a", "kind": "tool", "path": "native/a"}],
                "tools": []}
    got = {c[0] for c in components_from_repo_tree("x/y", "main", manifest)}
    assert "tool_a" in got, got

    release = [{"tag_name": "catalog", "assets": [
        {"name": "foo@1.2.3.tgz", "size": 10, "digest": "sha256:abc", "browser_download_url": "u1"},
        {"name": "catalog.json", "size": 5, "digest": "sha256:def", "browser_download_url": "u2"},
    ]}]
    body = json.dumps({"schema": 2, "components": [{"id": "foo", "kind": "app", "version": "1.2.3"}]})
    global http
    original = http
    http = lambda url, raw=False: body if url == "u2" else json.dumps(release)
    try:
        comps, tag = components_from_release("x/y", "catalog")
    finally:
        http = original
    assert tag == "catalog"
    art = dict((c[0], c[1]) for c in comps)["foo"]
    assert art["sha256"] == "abc" and art["size"] == 10 and art["name"] == "foo@1.2.3.tgz", art

    assert TGZ.match("jap_sysmon@1.0.6.tgz").group("id") == "jap_sysmon"
    assert TGZ.match("jap-node22@22.23.4.tgz").group("ver") == "22.23.4"
    print("selftest: OK")
    return 0


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--only", default="")
    parser.add_argument("--selftest", action="store_true")
    args = parser.parse_args()
    if args.selftest:
        return selftest()
    only = {part.strip() for part in args.only.split(",") if part.strip()} or None
    return harvest(only)


if __name__ == "__main__":
    sys.exit(main())
