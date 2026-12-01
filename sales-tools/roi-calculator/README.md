# ROI Calculator

## The problem

A Head of Retail Banking who likes the idea of moments still has to get it past finance. The question there is never "is this clever?" but "what does it save, when does it pay back, and what are you assuming?" Vendor ROI slides usually fail that test: one big number, typed-in figures, and no way to swap in the bank's own.

## The approach

An interactive business case built around one number the buyer already tracks: **what it costs to win a loan from the bank's own customers**. Today that cost is two things: campaign contacts sent to whole segments, most of whom aren't planning anything, and advisor conversations that don't go anywhere. Seekridge changes both, so the calculator models both:

- **Campaign contacts:** fewer contacts, because campaigns only go to customers with a live moment.
- **Advisor time:** fewer conversations per funded loan, because the advisor opens with the moment and the data behind it.
- **Licence:** priced per customer analysed, the way Seekridge prices.
- **Year one is honest:** savings only start once moments go live, so the return and payback count the months before go-live.
- **Upside is kept apart:** extra loans won before a customer signs elsewhere are shown, but left out of the return unless the buyer switches them on.

Every output is traceable: the "How the number is built" table shows the formula behind each line, the three scenarios (conservative, expected, strong) only move the Seekridge assumptions, and a "What this doesn't count" block names the limits before the bank's finance team does.

It's rebuilt from a real cost-savings business case Akos made for banks. The rebuild fixes what that spreadsheet got wrong: inputs typed into formulas instead of kept separate, an upside that was calculated but never counted, and no payback period.

## Files

- [`cost-savings-calculator.html`](./cost-savings-calculator.html) ([open live ↗](https://akostajnel.com/akos-tajnel-claude-assets/sales-tools/roi-calculator/cost-savings-calculator.html)): the calculator, with the default inputs as the worked example (a Tier 1 bank with 900,000 retail customers and 7,000 loans a year from its own base)
- [`skill.md`](./skill.md): the Claude Skill that turns discovery-call notes into a bank-specific business case using the same model

## Current limitations

- Lending only. Outflow Watch (savings and deposits) needs its own model: balances kept, not cost per loan.
- The defaults are illustrative. Real numbers come from the bank and from a backtest on its own past loans.
- No currency switch yet: CHF and the Nordic currencies are written in EUR.
