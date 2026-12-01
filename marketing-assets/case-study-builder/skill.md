---
name: case-study-builder
description: Builds a Seekridge customer case study in two stages, a source-checked draft from a closed-won deal's real data, then a finished three-page PDF that reads as a story, with quotes and stock photos. Use when the user names a closed-won account and wants a case study.
---

# Case Study Builder

## Purpose

A case study is a downloadable asset a buyer reads, forwards and keeps. It has to do two things at once: tell a story a Head of Retail Banking wants to read to the end, and say nothing the source material can't back up.

Most case studies fail one way or the other. Some read like a form (Challenge, Solution, Results, four number cards, done). Others read like PR, all story and no proof. This skill builds the story first and keeps the proof underneath it.

The reference piece is [`case-study-alpenkreis-bank.html`](./case-study-alpenkreis-bank.html) ([PDF](./case-study-alpenkreis-bank.pdf)). When in doubt, make it read and look like that.

## Stage 1: the source-checked draft

Before any writing or layout, pin down what's true.

1. **Require real source material.** A CRM record (deal size, sales cycle, logged decision driver, competitor faced), call transcripts or rep notes, and the results the customer agreed to share. If you only have a company name, say so and ask for the source. Don't invent a plausible challenge or result.
2. **Every number traces to a source.** An unsupported number is a hard fail. Mark anything unconfirmed as a question for the account team, not a filled-in guess.
3. **A quote from a sales call is not a public testimonial.** It needs the customer's sign-off to be named and quoted. Say plainly whether the piece runs named (pending sign-off) or anonymised.
4. **Don't borrow a result from another account** to make this one look stronger.
5. **Tie it to one [`positioning.md`](../../knowledge-base/positioning.md) pillar,** not all of them.

The draft format is in [`example.md`](./example.md), and [`case-study-nordkredit.html`](./case-study-nordkredit.html) shows a draft as a page: what's confirmed, what isn't, and what still needs sign-off. A draft is internal. It never goes to a prospect.

## Stage 2: the finished case study

Once results are in and signed off, write the customer-facing piece.

### It's a story, not a form

Write it like a feature article. The headings make a point ("The money was leaving quietly"), with a small mono eyebrow above each one naming the section ("Why now"). Prose carries the story. Numbers back it up.

| Section | What it does | Rules |
|---|---|---|
| **Cover** | Headline with the main result, one-line summary | "How [bank] found [result] in [where]". Summary names the moments in plain words and who acted on them. |
| **Fact box** | Bank, customers, focus, who led it, data used, live since | Short facts, no sentences. Sits beside the story, not in big cards. |
| **At a glance** | Four outcomes at most | Each is a number plus a few words. One row. |
| **Why now** | The trigger | A real moment that made the bank act: a year-end review, money leaving, a lost deal. Concrete, with a date or a figure. |
| **The decision** | Why they chose Seekridge | Name the alternatives they looked at (build in-house, a score-based vendor), then the proof that decided it: a backtest on their own data. |
| **The hard part** | What it took to go live | It's always on the customer's side: data protection review, CRM connection, internal sign-off. Seekridge's side is fast (backtest results in week one, moments straight after), and the text says so. Never make the product or its users look weak. |
| **What a moment looks like** | One moment type, explained | The data points behind it, what the banker gets in the CRM, and the total it led to. In general terms, never one real customer's private story. |
| **Results** | What the moments turned into | One card per moment type: the result, a sentence, and how many moments were found. One small funnel chart, the rollout as a timeline. Totals must add up. |
| **Close** | Closing quote, takeaway, CTA | The takeaway is one or two sentences. The CTA is the live test. |

### Quotes do the persuading

- Three or four quotes from two or three people: the buyer (Head of Retail Banking or Head of Mortgage Lending) and someone on the ground (a personal banker).
- Each quote explains something: why a moment beats a score, what changed in a banker's week. No empty praise ("a great partner").
- The closing quote praises Seekridge and repeats the main result in the buyer's words: "Seekridge found EUR 52m of new business in our own customer base. Now our bankers start every week knowing who to call, and why."
- No negative framing, even when it gets turned around later ("At first I thought it was just another list"). And nothing that suggests the bank had been missing what it owned ("business that was already ours").
- Clever lines that need explaining don't work. If it isn't clear on first read, rewrite it.

### Tone

Take PwC-style storytelling and Linistry-style honesty, then apply Seekridge's own rules ([`writing.md`](../../knowledge-base/design-system/writing.md)): bold claims, value before benefit before feature, short sentences, plain words.

- **Do:** specific dates, figures and names. Admit the hard part. Show the alternatives.
- **Don't:** consulting words (reinvention, ingenuity, seamless, powerhouse, unlock), "The result? …" setups, the "it's not X, it's Y" pattern, the same buzzword three times.
- **Moments describe what already happened** ("child benefit for a new child started arriving"), never predictions about pregnancy, health or relationships.
- Currency code before the number: EUR 52.1m, not €52M.

### Photos

Four stock photos from Pexels: landscape, at least 2,400px wide, warm natural light, no logos or readable screens, nobody looking at the camera unless it's a portrait.

| Photo | Use | Pexels search |
|---|---|---|
| Cover | Banker and customers at a desk, a real conversation | `financial advisor couple meeting`, `bank advisor client desk` |
| Buyer portrait | Head of Retail Banking, 40s, blazer, calm smile | `mature businesswoman portrait`, `woman 40s office portrait` |
| Banker portrait | Personal banker, younger, friendly, at a desk | `business woman portrait office` |
| Moment | The life event behind the featured moment (e.g. moving boxes for a bigger home) | `young family baby home`, `couple with baby moving boxes` |

Skip handshakes, thumbs up, pointing at laptops, cold blue offices and anything too personal for a bank document (a pregnancy close-up). Crop in [`photos/`](./photos): head and shoulders for portraits, and cut out laptop logos. The footer on every page says the bank, the people and the figures are fictional and the photos are stock, and the last page credits the photographers.

### Layout

Three A4 pages, built as HTML with the Seekridge fonts (Archivo, IBM Plex Sans, IBM Plex Mono) and colours (navy, gold, paper), then printed to PDF with [`make-pdf.py`](./make-pdf.py).

1. **Cover and story:** logo bar, cover photo, navy band with the headline and summary, the at-a-glance row, then "Why now" with the first quote and the fact box beside it.
2. **The story continued:** "The decision" and "The hard part" in two columns, each ending with a quote, then a navy panel with the moment photo and the moment explainer.
3. **Results:** the result cards, the funnel and the rollout, the closing quote with the buyer's photo, the takeaway and the gold CTA box.

Check each page fits on its own A4 sheet before handing it over, and run the arithmetic once more.

## Output

- Stage 1: the draft in the [`example.md`](./example.md) format, with sources and what isn't confirmed.
- Stage 2: `case-study-[bank].html`, the cropped photos in `photos/`, and `case-study-[bank].pdf`.
