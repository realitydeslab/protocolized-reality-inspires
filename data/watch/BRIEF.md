# Protocol Watch: research brief

Read `data/watch/SCHEMA.md` first; it is the exact format. The planned domains and their ids are in `data/watch/sectors.json`.

## What a domain page is

A short history of the protocols people have used to solve one recurring coordination problem, oldest first, so a designer can see the design space: which rules were tried, what each made easy, what each broke, and why the next one replaced it. Think "protocol gallery": each protocol is one exhibit, with its rules, its origin and an honest pros/cons card.

Example (peer review): Royal Society editor's judgement (1665) → referee reports (1752/1830s) → formal external review at journals (Nature 1973) → single-blind → double-blind → triple-blind → open identities (BMJ 1999) → published reports (EMBO 2009) → fully open review on OpenReview (ICLR 2013) → post-publication review (F1000, PubPeer) → registered reports (2013) → reviewed preprints (eLife 2023) → LLM-assisted review and its policies (2024–).

## How to research

- Use web search and fetch. Prefer Wikipedia, peer-reviewed papers, official pages, reputable histories. Every protocol gets one `source` URL that supports its date and description.
- Cover the world, not only Anglo-American history. Where China, Japan, India, the Islamic world, Africa or Indigenous practice had a distinctive protocol, include it (e.g. 科举 for exams, 相亲 for dating, hawala for payments).
- Include the newest protocols up to 2026 (apps, platforms, AI, on-chain versions) where they really exist; do not invent future ones.
- 5-8 protocols per domain is the norm (minimum 4). Deep-dive domains (`featured: true`) get 10-16.
- `reading`: 2-6 items that *collect, compare or explain the history* of these protocols (survey essays, books, review papers, good long-form articles, databases). This is the "good articles that collect them" part, so pick the best, not just any. Check the Summer of Protocols essays and other items in the art gallery: if a gallery work fits, add its id to `work_ids` and, if it is a text, to `reading` too. Find gallery ids with:
  `python3 -c "import json;[print(w['id'],'|',w['title']) for w in json.load(open('data/entries.json'))['works']]" | grep -i <word>`
- Pros/cons: 2-4 each, short and concrete, balanced. Name who benefits and who pays.
- Chinese: natural Simplified Chinese written for Chinese readers, keep proper nouns in original where usual (e.g. Tinder, OpenReview), translate the rest. No em dashes in either language.
- Facts must be right. If you are not sure of a year, give an approximate `year_label` and say so in the source title or leave the protocol out.

## Finish

1. Write `data/watch/<sector>.json` as `{ "sector": "<id>", "domains": [...] }`, domains in the order of sectors.json.
2. Run `python3 tools/build_watch.py --check --links data/watch/<sector>.json` and fix every error. A `blocked 403/429` result means a bot wall: replace the URL with another source (Wikipedia, archive.org copy, DOI) if you can, otherwise leave it and list it in your report.
3. Do not commit, do not edit any other file, do not run `tools/publish.sh`.
4. Report: number of domains and protocols, any domain you could not do well, any URLs still failing.
