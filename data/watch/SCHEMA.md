# Protocol Watch: data schema

Protocol Watch is the second half of the site: not protocol *art*, but the protocols that already run everyday and institutional life (dating, peer review, voting, queueing, triage…). For each **domain** it lays out, in time order, the protocols people have used, how each works, what it does well and badly, and the best articles that collect or compare them.

Files:

- `data/watch/sectors.json`: the sectors (groups of domains) and the planned domain list. Fixed; edit only to add a sector or domain.
- `data/watch/<sector>.json`: one file per sector, `{ "sector": "<id>", "domains": [Domain, ...] }`.
- Built by `python3 tools/build_watch.py` into `data/watch.js` (window.PROTO_WATCH), `watch.md` and `watch.zh.md`. Validate with `python3 tools/build_watch.py --check` (add `--links` to test every URL).

## Domain

```json
{
  "id": "peer-review",                         // from sectors.json
  "sector": "science",
  "name":    { "en": "Academic peer review", "zh": "学术同行评审" },
  "problem": { "en": "One sentence: the coordination problem these protocols solve.", "zh": "…" },
  "summary": { "en": "2-4 sentences: how the protocols in this domain changed over time and what drove the changes.", "zh": "…" },
  "featured": false,                           // true only for the deep-dive domains (dating, peer-review)
  "protocols": [ Protocol, ... ],              // 4-10, in time order (oldest first); deep dives may have more
  "reading":   [ Reading, ... ],               // 2-6 good articles, essays, books or databases that collect / compare these protocols
  "work_ids":  []                              // optional: ids of related works in the art gallery (data/entries.json)
}
```

## Protocol (one variant or stage in the domain's history)

```json
{
  "id": "double-blind",                        // kebab-case, unique within the domain
  "year": 1950,                                // first known use / introduction (integer; negative for BCE)
  "year_label": "1950s",                       // optional display form when the date is approximate: "c. 1800", "1950s", "3rd c. BCE"
  "until": null,                               // optional: year it largely ended; omit if still in use
  "name":  { "en": "Double-blind review", "zh": "双盲评审" },
  "where": { "en": "Where / by whom it started or is typical (place, institution, platform).", "zh": "…" },
  "how":   { "en": "1-3 sentences: the rules. Who may act, in what order, what is hidden or revealed, what decides the outcome.", "zh": "…" },
  "pros":  { "en": ["short point", "..."], "zh": ["…"] },   // 2-4 each
  "cons":  { "en": ["short point", "..."], "zh": ["…"] },   // 2-4 each
  "source": { "title": "…", "url": "https://…" }           // one source that supports the date and description
}
```

## Reading

```json
{
  "title": "Dangerous Dating Protocols",
  "author": "Shreeda Segan",
  "year": 2024,
  "kind": "essay",                             // essay | article | paper | book | report | database | video | podcast
  "url": "https://…",
  "note": { "en": "One line: what it collects or argues, why it is worth reading.", "zh": "…" }
}
```

## Rules

- Every user-facing text has both `en` and `zh`. Chinese is natural Simplified Chinese, not word-for-word translation.
- Facts must be checkable: dates and claims follow the source. Mark approximate dates with `year_label` ("c. 1200", "1950s").
- Pros and cons are short (under ~15 words each), concrete and balanced: say what each protocol makes easy and what it costs or who it fails.
- Every URL must open (HTTP 200 after redirects); prefer stable sources (Wikipedia, journals with DOI, official pages, archive.org).
- No em dashes in prose; use commas, colons or parentheses.
