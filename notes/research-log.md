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

## 2026-12-21 time unknown SAST · Claude Code session (repo chat)

> 他们 Protocol 很多东西都存到了 Protocolized 或 Protocol Institute 的网站上，所以你可以重新定向。

- Answering: my question whether to switch the 107 dead summerofprotocols.com gallery links to archive.org copies
- Logged by: Claude Code (Opus 5.5), route: direct
- RA reading (not her words): redirect dead Summer of Protocols links to their new homes on protocolized.io / protocol-institute.org rather than archive.org (archive.org only where no new home exists).
- Action taken: see next entry.

### 2026-12-21 · agent note (not Amber's words): Summer of Protocols links redirected

- summerofprotocols.com now serves only a small new site; 107 gallery URLs (44 pages, 63 files) returned 404.
- New homes, from the protocolized.io resource catalog (`/api/resources.json`, 387 items) matched by title and author: 31 pages → protocolized.io resource pages or books; all 26 old PDFs → files.protocolized.io (same filenames).
- No new home: SoP24 "PILL" pages (Meet me on the deep net, Renotations, Protocol with uncommunicables, On-chain Data Sculpture, Micronaut, Farflora, fresh-off-the-boat), New Time Machines, Protocol Week, fellows, case studies, exhibition, about, and all 36 cover images → exact archive.org snapshots.
- Full old → new map: `notes/sop-url-map.json`. Protocol Watch's archive.org copies of SoP essays now point to protocolized.io too.

## 2026-12-21 time unknown SAST · Claude Code session (repo chat)

> 然后在 Atlas 里面加入一长叫 Highlight，把比较好玩的、发现的、比较新的东西都放到 Highlight 中。Highlight 可以专门单独做一个 tab。

- Answering: unprompted (while the Summer of Protocols link fix was finishing)
- Logged by: Claude Code (Opus 5.5), route: direct
- RA reading (not her words): "一长" = "一栏" (voice dictation). Add a Highlights section to the Atlas page and its own Highlights tab, holding the fun, surprising (discoveries) and newest items, from both the art gallery and Protocol Watch.
- Action taken: see next entry.

### 2026-12-21 · agent note (not Amber's words): Highlights

- New tab **Highlights / 精选** (second, right after Atlas) and a Highlights strip at the top of the Atlas (8 picks + "All highlights →").
- 29 curated items in `data/highlights.json`, tagged new (latest gallery works + the two new deep dives), fun (doge election, wartime ban on treating, Dionysia lot judges, NPB draft lottery, Ise proxy pilgrimage, Melon chart, 相亲角, FastPass, meyasubako) and discovery (grant and admission lotteries, E Pluribus Hugo, Golden Urn, Balmis chain, tally sticks, Whanganui River, Kleros, OR black box, Enhanced Games, Agents4Science).
- Items can be gallery works, Protocol Watch domains or single protocols; ids are validated by `tools/build_watch.py`. To curate, edit `data/highlights.json` (order = display order).

## 2026-12-21 time unknown SAST · Claude Code session (repo chat)

> Protocol Institute 这里面理论上上面的 protocol 东西都有，你可以仔细找，应该不会漏掉。

- Answering: my plan to send the Summer of Protocols items without a protocolized.io page (PILL projects, fellows, case studies, cover images) to archive.org
- Logged by: Claude Code (Opus 5.5), route: direct
- RA reading (not her words): search protocol-institute.org properly (its project pages are rendered by JavaScript) before falling back to archive.org.
- Action taken: see next entry.

### 2026-12-21 · agent note (not Amber's words): full search of Protocol Institute

- Searched protocol-institute.org through its APIs (`/api/projects` 60 projects, `/api/programs` 30 programs with editions, all 18 event pages) and full text of all 387 protocolized.io resource pages.
- Newly found homes: New Time Machines → protocolized.io "Four Doors" (its memory protocol); Protocol Worlds → protocol-institute.org Edge Esmeralda Workshop 2024; SoP24 case studies → protocolized.io case files; SoP "about" and SoP25 fellows → the Summer of Protocols program page on protocol-institute.org.
- Not on either site: the seven SoP24 PILL projects (Meet me on the deep net, Renotations, Protocol with uncommunicables, On-chain Data Sculpture, Micronaut Odyssey, Farflora, fresh-off-the-boat), the 2024 protocol exhibition page and all cover images. These stay on archive.org snapshots; protocol-institute.org itself links its Summer of Protocols entry to an archive.org snapshot of the old site.
- Result: 62 of 107 dead links now point to protocolized.io or protocol-institute.org; 45 (mostly cover images) to archive.org.

## 2026-12-21 time unknown SAST · Claude Code session (repo chat)

> 发布了么？

- Answering: my question whether to push Protocol Watch, Highlights and the link fix
- Logged by: Claude Code (Opus 5.5), route: direct
- Action taken: answered that nothing is pushed yet (2 commits local); waiting for an explicit go.

## 2026-12-22 time unknown SAST · Claude Code session (repo chat)

> push

- Answering: my question whether to push the 4 local commits
- Logged by: Claude Code (Opus 5.5), route: direct
- Action taken: ran tools/publish.sh (validate, rebuild, push); see the commit that follows.

## 2026-12-22 time unknown SAST · Claude Code session (repo chat)

> 有没有 protocol of love ?

- Answering: unprompted (after the site went live)
- Logged by: Claude Code (Opus 5.5), route: direct
- RA reading (not her words): asking whether the site (gallery or Protocol Watch) covers protocols of love, or whether a work/essay by that name exists.
- Action taken: searched the gallery, Protocol Watch and the protocolized.io catalog; answered in chat.

## 2026-12-22 time unknown SAST · Claude Code session (repo chat)

> 中文回答我，   你觉得Love有protocol么？ 没有对吧？

- Answering: my reply listing the love-related domains and works, and offering a "Love & intimacy" domain
- Logged by: Claude Code (Opus 5.5), route: direct
- RA reading (not her words): asks for my own view on whether love itself has a protocol; she leans towards "no". Answer language from now on in this thread: Chinese.
- Action taken: answered in chat (view: love itself is not a protocol, but it grows inside protocols and leaves its own).

## 2026-12-22 time unknown SAST · Claude Code session (repo chat)

> dating的阶段算是一种protocol?

- Answering: my view that love itself has no protocol but is wrapped in protocols
- Logged by: Claude Code (Opus 5.5), route: direct
- Action taken: answered in chat (view: yes, dating is the most protocolized stage of love, and a good dating protocol aims to make itself unnecessary).

## 2026-12-22 time unknown SAST · Claude Code session (repo chat)

> 光遇的 protocolized friendship 在这里怎么定位呢？ Protocol Love ？

- Answering: my view that dating is the most protocolized stage of love and a good dating protocol sends people out of itself
- Logged by: Claude Code (Opus 5.5), route: direct
- RA reading (not her words): 光遇 = Sky: Children of the Light (thatgamecompany, 2019), whose friendship system unlocks intimacy step by step with candles. Asks where it sits in the site's framing, and whether it is "Protocol Love".
- Action taken: checked the gallery and Protocol Watch for it; answered in chat.

## 2026-12-22 time unknown SAST · Claude Code session (repo chat)

> protocolized Friendship ？ protocolized love ?  还是叫什么比较准确？适合学术论文

- Answering: my suggestion to call Sky's friendship system "protocolized intimacy" rather than "Protocol Love"
- Logged by: Claude Code (Opus 5.5), route: direct
- RA reading (not her words): looking for the right academic term for the concept (possible paper), comparing protocolized friendship / protocolized love / something else.
- Action taken: answered in chat with a recommended term and reasoning; no literature check run yet.

## 2026-12-22 time unknown SAST · Claude Code session (repo chat)

> 送礼物 增进关系 ？   protocoolzeid relstionship ?

- Answering: my recommendation of "protocolized intimacy" (umbrella) and "graduated intimacy protocol" (mechanism) as academic terms
- Logged by: Claude Code (Opus 5.5), route: direct
- RA reading (not her words): "protocoolzeid relstionship" = "protocolized relationship". Asks whether gift-giving (which builds relationships) points to a broader term, protocolized relationship.
- Action taken: answered in chat.

## 2026-12-22 time unknown SAST · Claude Code session (repo chat)

> Highlights
> 29
> The fun, the surprising and the newest: hand-picked works from the gallery and protocols from Protocol Watch worth a look first.
>
>
>   this is boring highlight   show salience art work or theory paper

- Answering: the live Highlights tab (29 items, 20 of them text-only Protocol Watch protocol cards)
- Logged by: Claude Code (Opus 5.5), route: direct
- RA reading (not her words): "salience" = salient. Highlights should feature striking artworks and key theory papers from the gallery (with images), not protocol trivia cards.
- Action taken: rebuilding data/highlights.json around salient works and theory texts.

## 2026-12-22 time unknown SAST · Claude Code session (repo chat)

> or essay

- Answering: my rebuilt Highlights (landmark artworks, theory texts, new works), not yet pushed
- Logged by: Claude Code (Opus 5.5), route: direct
- RA reading (not her words): Highlights should also feature salient essays, alongside artworks and theory papers.
- Action taken: added an Essay tag to Highlights with key essays from the gallery.

## 2026-12-22 time unknown SAST · Claude Code session (repo chat)

> push

- Answering: my question whether to push the two Highlights commits
- Logged by: Claude Code (Opus 5.5), route: direct
- Action taken: committed this log entry, pulled with rebase, pushed to origin/main.
