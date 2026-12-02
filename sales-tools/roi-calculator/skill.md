---
name: roi-business-case
description: Fill in the Seekridge Underwriting (Banking) business case for a specific bank from discovery-call notes or a CRM record, using the same model as the ROI calculator. Use when a rep asks for an ROI, a business case or "what would this save us" for a bank.
---

# Seekridge Underwriting (Banking): business case

Read first: [`../../knowledge-base/design-system/writing.md`](../../knowledge-base/design-system/writing.md) (numbers and currency).

## Input

Discovery-call notes, a call transcript or a CRM record for one bank. Take the bank's own number for each input below. Where the bank didn't give one, use the default and list it as an assumption.

| Input | Default |
|---|---|
| New Average Cost per Loan (before solution) | EUR 1,428.57 |
| Cost reduction per loan | 35% |
| Mortgage Loans Processed Annually | 7,000 |
| Annual Software License Cost | EUR 100,000 |
| Increase in mortgage approvals | 1% |
| Average Mortgage Value per Customer | EUR 185,000 |
| Origination fee | 0.5% of mortgage value |
| Interest rate | 4.5% |

## The model

The same as [`cost-savings-calculator.html`](./cost-savings-calculator.html), so the rep can open the live page and the numbers match:

- Cost Reduction per Loan = cost per loan × reduction %
- Total Annual Savings = cost reduction per loan × loans processed annually
- Net Savings After Software Cost = annual savings − annual licence
- ROI Calculation (First Year) = (net savings / licence) × 100
- Increased number of mortgage approvals = loans processed annually × increase %
- Origination Fee per Mortgage = mortgage value × origination fee %
- Interest Revenue per Mortgage (1 year) = mortgage value × interest rate
- Total Revenue (Origination + Interest) = (origination fee + interest revenue) × extra approvals

## Output

1. The filled-in business case, in the same sections: Cost Saving Assumptions, Software License Cost vs. Savings, Net Savings, ROI (First Year), Additional Potentials.
2. A short list of assumptions to confirm: every input where the default was used.
3. The values to enter in the live calculator, so the rep can go through it with the client.

## Rules

- Currency code before the number (EUR 3,500,000).
- Keep the cost savings and the additional revenue apart: the ROI counts the savings only.
