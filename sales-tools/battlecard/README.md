# Battlecard

## The problem

[`competitive-landscape.md`](../../knowledge-base/competitive-landscape.md) is the deep, analyst-maintained reference — the right format for someone building or auditing the competitive picture. It's the wrong format for a rep about to get on a call, who needs something they can skim in under a minute, not read as a document. Someone has to translate the reference doc into a field-ready card, and that translation is real work: deciding which 3-5 differentiators actually matter, phrasing objection handlers the way a person would say them out loud, being explicit about what not to claim.

This is distinct from [`competitor-monitoring`](../competitor-monitoring), which tracks what *changed this week*, and from `competitive-landscape.md` itself, which is the deep reference. This folder is the rep-facing output built from that reference.

## The approach

A skill that takes the data already in `competitive-landscape.md`, the win/loss CRM export, the latest [competitor analyses](../competitor-monitoring/competitor-analyses.html) edition and the sales-call transcripts and produces two things: a two-page competitor battlecard per competitor (HTML and a PDF to download or print), and, when new research warrants it, a targeted update to `competitive-landscape.md`'s own entry. Every battlecard follows the same structure so a rep who's used one can navigate any of them cold:

Page 1 is the overview: at a glance (head-to-head record and price first), what changed, their pitch and the quick dismiss, and the landmines to lay. Page 2 is the arguments, laid out like a classic battlecard with the claim on the left and the answer on the right: where they're strong → what to say, where they're weak → how to use it, where we're weaker → how to handle it, then what buyers told us (quoted from real calls) and what not to say. Two pages on purpose: everything on it is something a rep would say, ask or avoid, and it still fits next to a call.

All four cards are built from one template: the content lives in [`content/`](./content) as one JSON file per competitor, and [`build.py`](./build.py) renders the HTML and the PDF, so a layout change lands on every card at once.

Card depth matches actual threat level — the High-threat Ledgerline card is not the same length as the Low-threat Pocketlens card, on purpose.

## Files

- [`skill.md`](./skill.md) — the Claude Skill definition
- [`build.py`](./build.py), [`battlecard.css`](./battlecard.css) and [`content/`](./content) — the shared two-page template and one content file per competitor
- [`example.md`](./example.md) — the targeted-update mode: a battlecard section updated from new raw notes, output as a diff against the existing entry rather than a full regeneration
- [`ledgerline.html`](./ledgerline.html) · [PDF](./ledgerline.pdf) — 🔴 High threat; we won 6 of 14 ([view live ↗](https://tajnelakos.github.io/akos-tajnel-claude-assets/sales-tools/battlecard/ledgerline.html))
- [`conturo.html`](./conturo.html) · [PDF](./conturo.pdf) — 🟠 Medium-high threat; we won 3 of 11 ([view live ↗](https://tajnelakos.github.io/akos-tajnel-claude-assets/sales-tools/battlecard/conturo.html))
- [`nexascore.html`](./nexascore.html) · [PDF](./nexascore.pdf) — 🟠 Medium-high threat ([view live ↗](https://tajnelakos.github.io/akos-tajnel-claude-assets/sales-tools/battlecard/nexascore.html)) — we won 1 of 8; refreshed for NexaScore’s July 2026 “action explanations” launch (see the Jul–Aug 2026 edition of [`competitor-analyses.html`](../competitor-monitoring/competitor-analyses.html))
- [`pocketlens.html`](./pocketlens.html) · [PDF](./pocketlens.pdf) — ⚪ Low threat ([view live ↗](https://tajnelakos.github.io/akos-tajnel-claude-assets/sales-tools/battlecard/pocketlens.html)) — credit unions only, deliberately short

## Current limitations

Right now this runs as a manual pass per competitor. Automatically cross-referencing new input against the existing card and flagging contradictions (e.g. new win/loss data suggesting a differentiator no longer holds) is next — see [`outdated-checker`](../../knowledge-base/outdated-checker), which already flags exactly this kind of drift in `competitive-landscape.md`.
