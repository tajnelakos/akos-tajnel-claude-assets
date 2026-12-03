# Win/Loss Analysis

## The problem

Most win/loss "analysis" is a CRM close-reason dropdown nobody trusts, because reps pick whatever's fastest to log. The real reasons a deal was won or lost usually live in call notes, the final email exchange, and the rep's memory — and by the time someone tries to synthesize it quarterly, it's guesswork.

## The approach

A quarterly program, not a one-off report. Every quarter, product marketing interviews buyers from recently closed deals, joins what they said to the CRM export, call analysis and marketing data, and publishes a short report with its own findings and three recommendations. The discipline throughout: classify from what actually happened, not the rep's logged shorthand. It answers questions a close-reason dropdown can't, like whether response time predicts outcome, or whether the deals we lose skew larger than the ones we win.

- [`skill.md`](./skill.md) — the Claude Skill definition
- [`gpt.md`](./gpt.md) — ChatGPT custom GPT version

## Buyer interviews

The biggest mistake in win/loss is treating it as a report on CRM fields. CRM fields capture what reps think happened; interviews tell you what buyers actually experienced. Product marketing interviews the decision-maker within two to four weeks of the close, for wins and losses alike, codes each conversation against twelve decision criteria and one root cause, and compares the buyer's reason with the one the rep logged. Across 30 interviews, they gave the same reason only 14 times.

The CRO or Head of Sales owns the discipline. If sales leadership treats win/loss as optional, reps stop logging real reasons and handing over buyer contacts, and the program stalls.

- [`interview-guide.md`](./interview-guide.md) — who owns it, the pipeline, timing, consent, twelve open questions, how to run the 30 minutes and how to code the answers
- [`win-loss-interviews.csv`](./win-loss-interviews.csv) — 30 fictional coded interviews, joined to the CRM export by Opportunity ID
- [`buyer-interviews.md`](./buyer-interviews.md) — eight of them written up in full
- [`win-loss-template.xlsx`](./win-loss-template.xlsx) — a blank workbook to run the program: deal list (with where the real reason came from), interview notes (question text in each header), root causes weighted by ACV with an example quote, the quadrant table, an insight log and editable dropdown lists. All formulas; tested against the 30 interviews here.

## The quarterly reports

- [`skill.md`](./skill.md)'s "The quarterly report" and the sections after it — interview pipeline, supplemental data, pattern analysis, the win/loss quadrant, reporting by audience, closing the loop
- [`win-loss-crm-export.csv`](./win-loss-crm-export.csv) — 100 fictional closed opportunities, trailing 12 months (Oct 2025–Sep 2026): deal size, sales cycle, lead source, assigned rep, competitor faced, decision driver, product feedback, demo quality, response time, plus stakeholders, who led the evaluation, where the deal stalled, and the marketing content the buyer used: the type (`Content Touched`), the named pieces (`Content Assets`, e.g. a specific case study or webinar) and, for inbound and event leads, the piece that brought the lead in (`Lead Source Asset`). Fifteen of these records are the same accounts documented in [`sales-call-analysis`](../sales-call-analysis).
- [`win-loss-detailed-analysis.html`](./win-loss-detailed-analysis.html) — the quarterly win/loss reports as a light dashboard: a summary of all four reports, and a quarter picker (Q4 2025 to Q3 2026) where each report has its own findings and recommendations across eight sections: overview, what buyers told us, strengths and weak spots, where we win and lose, content, what each team should do, deal data, and how we did it ([view live ↗](https://akostajnel.com/akos-tajnel-claude-assets/knowledge-base/win-loss-analysis/win-loss-detailed-analysis.html))
- [`win-loss-insight-log.md`](./win-loss-insight-log.md) — the running log of findings, decisions and results, cycle by cycle

Every finding goes to one of four places: battlecards, the product roadmap, sales training, or positioning.

## Current limitations

The analysis reads a CRM export rather than a live CRM feed. Seekridge closes about 25 deals a quarter, so the 30 interviews are pooled across the year rather than the 15–20 a quarter a larger team would run.
