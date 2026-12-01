---
name: roi-business-case
description: Build a bank-specific Seekridge business case (cost to win a loan from the bank's own customers) from discovery-call notes or a CRM record, using the ROI calculator's model. Use when a rep asks for an ROI, business case, payback or "what would this save us" for a lending prospect.
---

# Seekridge business case: cost to win a loan

Read first: [`../../knowledge-base/personas.md`](../../knowledge-base/personas.md) (Head of Retail Banking), [`../../knowledge-base/icp.md`](../../knowledge-base/icp.md) (tiers and contract size) and [`../../knowledge-base/design-system/writing.md`](../../knowledge-base/design-system/writing.md) (numbers and currency).

## Input

Discovery-call notes, a call transcript or a CRM record for one bank. Pull out what the bank actually said for each input below. Never fill a gap silently.

## The model

Same as [`cost-savings-calculator.html`](./cost-savings-calculator.html), so the rep can show the live page and the numbers match:

| Input | Where it comes from | Default if the bank didn't say |
|---|---|---|
| Active retail customers | CRM, firmographics | none: ask |
| Loans funded from existing customers per year | Discovery call | none: ask |
| Customers contacted in lending campaigns per year | Discovery call | 85× loans funded |
| Cost per campaign contact | Discovery call | EUR 2.50 |
| Advisor conversations per funded loan | Discovery call | 8 |
| Cost of one advisor conversation | Discovery call | EUR 90 |
| Fewer campaign contacts | Scenario | 20 / 30 / 45% |
| Advisor conversations per loan with Seekridge | Scenario | 7.5 / 7 / 6 |
| Months to go live | Deal plan | 3 |
| Licence per customer analysed | Pricing (tier) | EUR 0.12 |
| One-off setup | Pricing | EUR 50,000 |

Formulas:
- Campaign saving = contacts × cost per contact × % fewer contacts
- Advisor saving = loans × (conversations today − conversations with Seekridge) × cost per conversation
- Year-one saving = annual saving × (12 − months to go live) / 12
- Year-one cost = customers × licence price + setup
- Return = (year-one saving − year-one cost) / year-one cost
- Payback (months from signing) = months to go live + year-one cost / (annual saving / 12)
- Upside (separate, not in the return by default) = loans × extra % × average loan × first-year earnings %

## Output

1. **A one-paragraph summary** for the buyer, value first: what the bank saves per year, the cost per loan today and with Seekridge, and the payback. Use the expected scenario.
2. **The three scenarios** in a small table: saving, return, payback.
3. **Assumptions to confirm**, listing every input that used a default instead of the bank's own number. This list goes into the next call's agenda.
4. **A link to the live calculator** with a note of which values to enter, so the rep can walk the buyer through it.

## Rules

- Currency code before the number (EUR 1.08m), UK English, sentence case.
- Label every figure that isn't the bank's own as an assumption.
- Lead with the expected scenario, never the strong one. Don't count the upside unless the buyer asks.
- Say what the saving is: advisor time freed is capacity, not cash, until the bank uses it.
- Close with the backtest as the next step, never "learn more".
