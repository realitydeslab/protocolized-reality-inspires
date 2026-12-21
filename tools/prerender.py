#!/usr/bin/env python3
"""Search-engine and AI-crawler files, built from data/entries.json (run by build_data.py; safe to run alone).

- index.html: fills the blocks between <!-- prerender:NAME --> markers with static HTML, so the catalogue is
  readable without JavaScript: JSON-LD (WebSite, CollectionPage with an ItemList of every work, Dataset),
  the English headline and lede, and a compact list of every work by field and sub-category with anchors
  (#<work-id>, #field-<id>, #sub-<id>). app.js hides the static list and renders the interactive views on top.
- sitemap.xml, llms.txt and llms-full.txt (the English catalog.md under the llms.txt naming convention).

Usage: python3 tools/prerender.py
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://protocolized.reality.design"
URL = SITE + "/"
NAME = "Protocolized Inspire"
ORG = {"@type": "Organization", "@id": "https://reality.design/#org", "name": "Reality Design Lab", "url": "https://reality.design"}
ABOUT = ("Protocolized Inspire is a bilingual (English / Simplified Chinese) gallery of protocol art built by Reality Design Lab "
         "as idea material for designers, artists and researchers. It collects works in which an artist or designer writes a "
         "protocol — instructions, a score, a contract, a game, a smart contract — that shapes what a group of people does, "
         "and that group behaviour is the work: from Moholy-Nagy's telephone paintings, Fluxus scores and Sol LeWitt's wall "
         "drawings to Pak's Merge, terra0's self-owning forest and art DAOs.")
DESCRIPTION = ("Protocol art: artists write instructions, scores, contracts and smart contracts, and what people do under them "
               "becomes the work. A bilingual gallery by Reality Design Lab.")
CREATOR_TYPE = {"person": "Person"}  # collectives, studios, companies, DAOs and anonymous authors become Organization
e = html.escape


def cite(data: dict) -> str:
    return f"Reality Design Lab. {NAME}: a bilingual gallery of protocol art. {URL} (updated {data['generated']})."


def i18n_en(key: str) -> str:
    """The English UI string from assets/i18n.js, so the static headline matches what the app shows."""
    src = (ROOT / "assets" / "i18n.js").read_text()
    en = src[src.index("en: {"):src.index("zh: {")]
    m = re.search(rf'\n\s*{key}: (["\'])(.*?)\1,\n', en)
    return m.group(2).replace('\\"', '"').replace("\\'", "'") if m else ""


def counts(data: dict) -> str:
    years = [w["year"] for w in data["works"] if w.get("year")]
    return (f"{len(data['works'])} works by {len(data['creators'])} creators, {min(years)}–{max(years)}, "
            f"in {len(data['taxonomy']['fields'])} fields; updated {data['generated']}.")


def json_ld(data: dict) -> str:
    names = {c["id"]: c for c in data["creators"]}
    items = []
    for i, w in enumerate(data["works"], 1):
        item = {"@type": "CreativeWork", "name": w["title"], "url": f"{URL}#{w['id']}"}
        if w.get("year"):
            item["dateCreated"] = str(w["year"])
        item["creator"] = [{"@type": CREATOR_TYPE.get(names.get(c, {}).get("kind"), "Organization"), "name": names.get(c, {}).get("name", c)}
                           for c in w["creator_ids"]]
        items.append({"@type": "ListItem", "position": i, "item": item})
    graph = [
        ORG,
        {"@type": "WebSite", "@id": f"{URL}#website", "name": NAME, "url": URL, "description": DESCRIPTION,
         "inLanguage": ["en", "zh-Hans"], "publisher": {"@id": ORG["@id"]}},
        {"@type": "CollectionPage", "@id": f"{URL}#page", "url": URL, "name": f"{NAME} — a gallery of protocol art",
         "description": ABOUT, "isPartOf": {"@id": f"{URL}#website"}, "inLanguage": ["en", "zh-Hans"],
         "author": {"@id": ORG["@id"]}, "publisher": {"@id": ORG["@id"]}, "dateModified": data["generated"],
         "image": f"{SITE}/assets/og-image.png",
         "about": [{"@type": "Thing", "name": "Protocol art"}, {"@type": "Thing", "name": "Participatory art"}],
         "mainEntity": {"@type": "ItemList", "name": "Works", "numberOfItems": len(items), "itemListElement": items}},
        {"@type": "Dataset", "@id": f"{URL}#dataset", "name": f"{NAME} catalog", "url": URL,
         "description": ABOUT + " " + counts(data) + " Each work records its protocol (the rules) and what the collective did under them.",
         "creator": {"@id": ORG["@id"]}, "publisher": {"@id": ORG["@id"]}, "dateModified": data["generated"],
         "inLanguage": ["en", "zh-Hans"], "isAccessibleForFree": True,
         "keywords": ["protocol art", "participatory art", "instruction art", "Fluxus", "smart contract art", "DAO", "crypto art"],
         "distribution": [
             {"@type": "DataDownload", "encodingFormat": "application/json", "contentUrl": f"{SITE}/data/entries.json"},
             {"@type": "DataDownload", "encodingFormat": "text/markdown", "contentUrl": f"{SITE}/catalog.md", "inLanguage": "en"},
             {"@type": "DataDownload", "encodingFormat": "text/markdown", "contentUrl": f"{SITE}/catalog.zh.md", "inLanguage": "zh-Hans"},
         ]},
    ]
    body = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))
    return '<script type="application/ld+json">' + body.replace("</", "<\\/") + "</script>"


def static_catalog(data: dict) -> str:
    names = {c["id"]: c["name"] for c in data["creators"]}
    out = ['<div id="view-static" class="view is-on static-cat">',
           '<section id="about" class="static-cat__about"><h2>About this gallery</h2>',
           f"<p>{e(ABOUT)}</p><p>{e(counts(data))} Every work records its protocol (the rules) and what the collective did "
           'under them. Full text for AI assistants: <a href="catalog.md">catalog.md</a> (English), '
           '<a href="catalog.zh.md">catalog.zh.md</a> (中文), <a href="llms.txt">llms.txt</a>, '
           '<a href="data/entries.json">entries.json</a>.</p>',
           f'<p id="cite"><strong>How to cite:</strong> {e(cite(data))}</p></section>']
    for f in data["taxonomy"]["fields"]:
        fw = [w for w in data["works"] if w["field"] == f["id"]]
        if not fw:
            continue
        out.append(f'<section id="field-{e(f["id"])}"><h2>{e(f["en"])} <span lang="zh-Hans">{e(f["zh"])}</span></h2><p>{e(f["desc_en"])}</p>')
        groups = [(s, [w for w in fw if w.get("sub") == s["id"]]) for s in f["subs"]]
        groups.append(({"id": f["id"] + "-other", "en": "Other", "zh": "其他"}, [w for w in fw if w.get("sub") not in {s["id"] for s in f["subs"]}]))
        for s, sw in groups:
            if not sw:
                continue
            out.append(f'<h3 id="sub-{e(s["id"])}">{e(s["en"])}</h3><ul>')
            for w in sorted(sw, key=lambda w: (w.get("year") or 0, w["title"])):
                who = ", ".join(names.get(c, c) for c in w["creator_ids"])
                year = f' ({w["year"]})' if w.get("year") else ""
                out.append(f'<li id="{e(w["id"])}"><a href="#w={e(w["id"])}">{e(w["title"])}</a> — {e(who)}{year}. {e(w.get("idea_en") or "")}</li>')
            out.append("</ul>")
        out.append("</section>")
    out.append('<section id="creators-list"><h2>Creators</h2><p>' + " · ".join(
        f'{e(c["name"])} ({c.get("work_count", 0)})' for c in sorted(data["creators"], key=lambda c: (-c.get("work_count", 0), c["name"]))) + "</p></section>")
    out.append("</div>")
    return "\n".join(out)


def fill(text: str, name: str, body: str) -> str:
    pat = re.compile(rf"(<!-- prerender:{name} -->).*?(<!-- /prerender:{name} -->)", re.S)
    if not pat.search(text):
        raise SystemExit(f"index.html has no <!-- prerender:{name} --> block")
    return pat.sub(lambda m: m.group(1) + body + m.group(2), text)


def sitemap(data: dict) -> str:
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            f"  <url><loc>{URL}</loc><lastmod>{data['generated']}</lastmod></url>\n</urlset>\n")


def main() -> None:
    data = json.loads((ROOT / "data" / "entries.json").read_text())
    index = ROOT / "index.html"
    text = index.read_text()
    text = fill(text, "jsonld", json_ld(data))
    text = fill(text, "title", i18n_en("title"))
    text = fill(text, "lede", e(i18n_en("lede")))
    text = fill(text, "main", "\n" + static_catalog(data) + "\n")
    text = fill(text, "cite", e("How to cite: " + cite(data)))
    index.write_text(text)
    (ROOT / "sitemap.xml").write_text(sitemap(data))
    import sys  # noqa: PLC0415
    sys.path.insert(0, str(Path(__file__).parent))
    from markdown_export import llms_txt  # noqa: PLC0415
    (ROOT / "llms.txt").write_text(llms_txt(data))
    (ROOT / "llms-full.txt").write_text((ROOT / "catalog.md").read_text())
    print(f"prerendered {len(data['works'])} works into index.html ({index.stat().st_size // 1024} KB); wrote sitemap.xml, llms.txt, llms-full.txt")


if __name__ == "__main__":
    main()
