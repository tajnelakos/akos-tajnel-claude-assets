# ROI Calculator

## The problem

A bank that likes the product still has to get it past finance. The question there is simple: what does it save, what does it cost, and what's the return in year one? Sales needs a way to answer that in the meeting, with the client's own numbers, not a fixed slide.

## The approach

A business case sales can play with together with the client. It follows the same structure as the spreadsheet business case Akos built for banks:

- **Cost Saving Assumptions:** average cost per loan before the solution, the cost reduction per loan (35% by default) and mortgage loans processed per year give the total annual savings.
- **Software License Cost vs. Savings:** the annual licence is taken off the savings, which gives the net savings and the first-year ROI.
- **Additional Potentials:** the extra revenue from more mortgage approvals (1% increase by default): origination fees plus one year of interest revenue.

The input cells (cost per loan, reduction %, loans per year, licence, approvals increase, mortgage value, origination fee, interest rate) can be changed live, and every result updates. Reset brings back the defaults, and Save as PDF gives the client a copy.

## Files

- [`cost-savings-calculator.html`](./cost-savings-calculator.html) ([open live ↗](https://akostajnel.com/akos-tajnel-claude-assets/sales-tools/roi-calculator/cost-savings-calculator.html)): the calculator, with the default inputs as the worked example
- [`skill.md`](./skill.md): the Claude Skill that fills in the same business case from discovery-call notes for a specific bank

## Current limitations

- The defaults are illustrative. Real numbers come from the bank.
- The ROI counts the cost savings only. The additional revenue is shown separately, as in the original.
