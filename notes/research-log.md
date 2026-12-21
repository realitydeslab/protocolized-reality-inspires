# Research log: Protocolized Inspire

Amber's raw words about this project, verbatim, newest at the bottom (append only). Agent notes below each quote are marked as the agent's, not hers.

## 2026-12-21 09:36 SAST · Claude Code session (repo chat)

> 这里面应该有专门的一栏讲 protocol watch，讲各种各样的 protocol 的收集，以及很好的文章去收集它们。比如说，dangerous dating protocol，我觉得这是非常好的一个收集。我觉得我还比较喜欢收集，比如说像 academic review 这样子的一些 protocol 的收集。
> 我建议这边开一些子专栏，大概就是把各个领域的各种 protocol 的历史都进行梳理，形成一个 protocol 的 gallery 大全，比如说：
> - dating
> - academic review
> - 通过传统投稿
> - ICMAL 的这种纯透明
> - 那种双盲
> 这种各种各样的 pro 和 con 都写上。
> 除了这个，我建议你找出至少 100 个领域的各种各样的破入口的大全，对每个大全进行一个时间线上的梳理。

- Answering: unprompted (after "claude" greeting)
- Logged by: Claude Code (Opus 5.5), route: direct
- RA reading (not her words): voice dictation. "破入口" = "protocol"; "ICMAL 的这种纯透明" most likely means the fully open review of ICLR / OpenReview (or possibly ICML); "dangerous dating protocol" probably refers to the Summer of Protocols-style write-up of dating protocols. Request: a new "Protocol Watch" column outside the art gallery: a gallery of everyday/institutional protocols by domain (≥100 domains), each with a timeline of its variants and their pros and cons, plus good articles that collect them.
- Action taken: see following entries.

### 2026-12-21 · agent note (not Amber's words): what was built for the 09:36 request

- New tab **Protocol Watch / 协议观察** (second in the tab bar, after What's new): 134 domains in 15 sectors, 1,030 protocols in time order (each with rules, origin, pros, cons, one source), 394 readings that collect or compare them, links to related gallery works.
- Deep dives (featured): **dating** (16 protocols, Segan's "Dangerous Dating Protocols" first in reading) and **academic peer review** (18 protocols: traditional journal submission, single-blind, double-blind, triple-blind, ICLR fully open review on OpenReview, open identities, published reports, preprints, post-publication, registered reports, eLife, reciprocal reviewing, LLM-assisted and AI reviewers).
- Data: `data/watch/<sector>.json`, format `data/watch/SCHEMA.md`, brief for future additions `data/watch/BRIEF.md`; build `tools/build_watch.py` (also run by `tools/publish.sh`); text versions `watch.md`, `watch.zh.md`.
- Researched by 13 parallel agents; every URL opened at build time except ~12 publisher pages behind bot walls (valid DOIs/book pages).
- Open: summerofprotocols.com currently returns 404 for 107 of 108 gallery links (site rebuild); waiting for Amber's decision on switching them to archive.org copies.
