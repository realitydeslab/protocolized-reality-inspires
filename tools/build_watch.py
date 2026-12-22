#!/usr/bin/env python3
"""Protocol Watch: validate data/watch/<sector>.json and build data/watch.js, watch.md, watch.zh.md.

Usage:
  python3 tools/build_watch.py                 validate and build
  python3 tools/build_watch.py --check [file]  validate only (all files, or one sector file)
  python3 tools/build_watch.py --links [file]  also open every URL (slow); with --check, validate only
Schema: data/watch/SCHEMA.md
"""
from __future__ import annotations

import concurrent.futures as cf
import json
import re
import sys
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WATCH = ROOT / "data" / "watch"
KINDS = {"essay", "article", "paper", "book", "report", "database", "video", "podcast"}
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
LINK_CACHE = WATCH / ".link_cache.json"


def bi(o, path, errs, lst=False):
    if not isinstance(o, dict) or not o.get("en") or not o.get("zh"):
        errs.append(f"{path}: needs both en and zh")
        return
    if lst:
        for k in ("en", "zh"):
            if not isinstance(o[k], list) or not (1 <= len(o[k]) <= 6):
                errs.append(f"{path}.{k}: needs a list of 1-6 points")
    for k in ("en", "zh"):
        txt = " ".join(o[k]) if isinstance(o[k], list) else str(o[k])
        if "—" in txt:
            errs.append(f"{path}.{k}: em dash")
        if k == "zh" and not path.endswith(".name") and not re.search(r"[\u4e00-\u9fff]", txt):
            errs.append(f"{path}.zh: no Chinese text")


def validate(sectors: dict, files: list[Path], work_ids: set) -> tuple[list, list, list]:
    planned = {d["id"]: s["id"] for s in sectors["sectors"] for d in s["domains"]}
    errs, warns, domains, seen = [], [], [], set()
    for f in files:
        try:
            data = json.loads(f.read_text())
        except json.JSONDecodeError as e:
            errs.append(f"{f.name}: invalid JSON: {e}")
            continue
        for d in data.get("domains", []):
            p = f"{f.name}:{d.get('id')}"
            if d.get("id") in seen:
                errs.append(f"{p}: duplicate domain")
            seen.add(d.get("id"))
            if d.get("id") not in planned:
                warns.append(f"{p}: not in sectors.json (add it there)")
            elif planned[d["id"]] != d.get("sector"):
                errs.append(f"{p}: sector should be {planned[d['id']]}")
            for k in ("name", "problem", "summary"):
                bi(d.get(k), f"{p}.{k}", errs)
            ps = d.get("protocols") or []
            if len(ps) < 4:
                errs.append(f"{p}: needs at least 4 protocols (has {len(ps)})")
            pids = set()
            years = []
            for q in ps:
                qp = f"{p}/{q.get('id')}"
                if not q.get("id") or q["id"] in pids:
                    errs.append(f"{qp}: missing or duplicate id")
                pids.add(q.get("id"))
                if not isinstance(q.get("year"), int):
                    errs.append(f"{qp}: year must be an integer")
                else:
                    years.append(q["year"])
                for k in ("name", "where", "how"):
                    bi(q.get(k), f"{qp}.{k}", errs)
                for k in ("pros", "cons"):
                    bi(q.get(k), f"{qp}.{k}", errs, lst=True)
                s = q.get("source") or {}
                if not str(s.get("url", "")).startswith("http"):
                    errs.append(f"{qp}: source.url missing")
            if years != sorted(years):
                warns.append(f"{p}: protocols not in time order (will be sorted)")
            rs = d.get("reading") or []
            if len(rs) < 2:
                errs.append(f"{p}: needs at least 2 reading items")
            for r in rs:
                rp = f"{p}/reading:{r.get('title', '')[:30]}"
                if not r.get("title") or not str(r.get("url", "")).startswith("http"):
                    errs.append(f"{rp}: title and url required")
                if r.get("kind") not in KINDS:
                    errs.append(f"{rp}: kind must be one of {sorted(KINDS)}")
                bi(r.get("note"), f"{rp}.note", errs)
            for w in d.get("work_ids") or []:
                if w not in work_ids:
                    errs.append(f"{p}: unknown gallery work {w}")
            domains.append(d)
    return domains, errs, warns


def urls_of(domains):
    for d in domains:
        for q in d["protocols"]:
            yield f"{d['id']}/{q['id']}", q["source"]["url"]
        for r in d["reading"]:
            yield f"{d['id']}/reading", r["url"]


def open_url(url: str) -> str:
    for method in ("HEAD", "GET"):
        try:
            req = urllib.request.Request(url, method=method, headers={"User-Agent": UA, "Accept": "*/*"})
            with urllib.request.urlopen(req, timeout=20) as r:
                if r.status < 400:
                    return "ok"
        except urllib.error.HTTPError as e:
            if e.code in (401, 403, 429) and method == "GET":
                return f"blocked {e.code}"  # bot wall: not proof the page is gone
            last = f"HTTP {e.code}"
        except Exception as e:  # noqa: BLE001
            last = type(e).__name__
    return last


def check_links(domains) -> list[str]:
    cache = json.loads(LINK_CACHE.read_text()) if LINK_CACHE.exists() else {}
    todo = sorted({u for _, u in urls_of(domains) if cache.get(u) != "ok"})
    with cf.ThreadPoolExecutor(16) as ex:
        for u, res in zip(todo, ex.map(open_url, todo)):
            cache[u] = res
    LINK_CACHE.write_text(json.dumps(cache, indent=1, sort_keys=True))
    bad = []
    for where, u in urls_of(domains):
        res = cache.get(u, "")
        if res != "ok":
            bad.append(f"{where}: {res}: {u}")
    return bad


def md(sectors, domains, lang):
    by = {d["id"]: d for d in domains}
    t = lambda o: o[lang]  # noqa: E731
    head = ("# Protocol Watch\n\nThe protocols that run everyday and institutional life, domain by domain: what people have used over time, how each works, its pros and cons, and the best writing that collects them. Part of [Protocolized Inspire](https://protocolized.reality.design/#view=watch).\n"
            if lang == "en" else
            "# 协议观察\n\n运行日常生活与制度的各种协议，按领域整理：人们在不同时期用过哪些协议、各自如何运作、优缺点，以及收集和比较它们的好文章。属于 [Protocolized Inspire](https://protocolized.reality.design/#view=watch)。\n")
    out = [head]
    for s in sectors["sectors"]:
        ds = [by[x["id"]] for x in s["domains"] if x["id"] in by]
        if not ds:
            continue
        out.append(f"\n## {t(s['name'])}\n")
        for d in ds:
            out.append(f"\n### {t(d['name'])}\n\n{t(d['problem'])}\n\n{t(d['summary'])}\n")
            for q in d["protocols"]:
                yr = q.get("year_label") or str(q["year"])
                out.append(f"\n- **{yr} · {t(q['name'])}** ({t(q['where'])}). {t(q['how'])}\n"
                           f"  - {'Pros' if lang == 'en' else '优点'}: {'; '.join(t(q['pros']))}\n"
                           f"  - {'Cons' if lang == 'en' else '缺点'}: {'; '.join(t(q['cons']))}\n"
                           f"  - {'Source' if lang == 'en' else '来源'}: [{q['source'].get('title') or q['source']['url']}]({q['source']['url']})\n")
            out.append(f"\n{'Reading' if lang == 'en' else '延伸阅读'}:\n\n")
            for r in d["reading"]:
                out.append(f"- [{r['title']}]({r['url']}), {r.get('author', '')} {r.get('year', '')}: {t(r['note'])}\n")
    return "".join(out)


def load_highlights(domains, work_ids) -> list:
    """data/highlights.json: curated items for the Highlights tab and the Atlas strip. Unknown ids stop the build."""
    f = ROOT / "data" / "highlights.json"
    if not f.exists():
        return []
    items = json.loads(f.read_text())["items"]
    protos = {d["id"]: {q["id"] for q in d["protocols"]} for d in domains}
    bad = []
    for h in items:
        if h.get("tag") not in ("landmark", "theory", "essay", "new"):
            bad.append(f"{h}: tag must be landmark, theory, essay or new")
        if h["type"] == "work" and h["id"] not in work_ids:
            bad.append(f"unknown gallery work {h['id']}")
        elif h["type"] == "domain" and h["id"] not in protos:
            bad.append(f"unknown domain {h['id']}")
        elif h["type"] == "protocol" and h.get("protocol") not in protos.get(h.get("domain"), set()):
            bad.append(f"unknown protocol {h.get('domain')}#{h.get('protocol')}")
        if h.get("why"):
            bi(h["why"], f"highlight {h.get('id') or h.get('protocol')}.why", bad)
    if bad:
        sys.exit("✗ highlights: " + "; ".join(bad))
    return items


def main() -> None:
    if "-h" in sys.argv or "--help" in sys.argv:
        print(__doc__)
        return
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    check_only, links = "--check" in sys.argv, "--links" in sys.argv
    sectors = json.loads((WATCH / "sectors.json").read_text())
    files = [Path(a).resolve() for a in args] or sorted(p for p in WATCH.glob("*.json") if p.name not in ("sectors.json",) and not p.name.startswith("."))
    work_ids = {w["id"] for w in json.loads((ROOT / "data" / "entries.json").read_text())["works"]}
    domains, errs, warns = validate(sectors, files, work_ids)
    for w in warns:
        print("  note", w)
    if links:
        errs += [f"link {b}" for b in check_links(domains)]
    for e in errs:
        print("✗", e)
    n_p = sum(len(d["protocols"]) for d in domains)
    print(f"{'✗' if errs else '✓'} {len(domains)} domains, {n_p} protocols, {sum(len(d['reading']) for d in domains)} readings, {len(errs)} errors")
    if errs or check_only:
        sys.exit(1 if errs else 0)
    order = {d["id"]: (i, j) for i, s in enumerate(sectors["sectors"]) for j, d in enumerate(s["domains"])}
    domains.sort(key=lambda d: order.get(d["id"], (99, 0)))
    for d in domains:
        d["protocols"].sort(key=lambda q: q["year"])
    present = {d["id"] for d in domains}
    highlights = load_highlights(domains, work_ids)
    data = {"generated": date.today().isoformat(),
            "sectors": [{"id": s["id"], "name": s["name"], "domains": [x["id"] for x in s["domains"] if x["id"] in present]} for s in sectors["sectors"]],
            "domains": domains, "highlights": highlights}
    (ROOT / "data" / "watch.js").write_text("window.PROTO_WATCH = " + json.dumps(data, ensure_ascii=False) + ";\n")
    (ROOT / "watch.md").write_text(md(sectors, domains, "en"))
    (ROOT / "watch.zh.md").write_text(md(sectors, domains, "zh"))
    index = ROOT / "index.html"
    stamp = re.search(r"data/entries\.js\?v=(\d+)", index.read_text())
    if stamp:
        index.write_text(re.sub(r'data/watch\.js(\?v=\d+)?"', f'data/watch.js?v={stamp.group(1)}"', index.read_text()))
    print(f"wrote data/watch.js, watch.md, watch.zh.md ({n_p} protocols)")


if __name__ == "__main__":
    main()
