# Case Study Builder

## The problem

Case studies are usually the most fabricated piece of B2B content in the building — assembled from a rep's memory of how a deal went, a testimonial quote nobody actually said out loud, and a result quietly rounded up because the real number wasn't impressive enough. The fix isn't a better case-study template; it's requiring the same real-source discipline this repo's other tools already apply (see [`sales-call-analysis`](../../knowledge-base/sales-call-analysis)), so a case study says only what its actual CRM record and call transcript support.

## The approach

Two stages. First, a source-checked draft built from a closed-won account's real CRM record and call transcripts, citing what backs each claim and flagging what isn't confirmed yet, including the customer's sign-off before any quote runs. Then, once results are in, a finished three-page PDF that reads like a story rather than a form: why the bank acted, why it chose Seekridge, what it took to go live, one moment explained, and the results, carried by quotes from the buyer and a banker on the ground, with stock photos. The skill covers the structure, the quote rules, the tone, which photos to find and how to lay out the pages.

## Files

- [`skill.md`](./skill.md): the Claude Skill definition, both stages
- [`case-study-alpenkreis-bank.pdf`](./case-study-alpenkreis-bank.pdf) ([HTML](https://tajnelakos.github.io/akos-tajnel-claude-assets/marketing-assets/case-study-builder/case-study-alpenkreis-bank.html)): the finished case study. Alpenkreis Bank, the demo bank in the product screens, six months after go-live. Every figure, name and quote is illustrative and labelled as such, and the photos are stock images from Pexels
- [`photos/`](./photos): the cropped photos the case study uses
- [`make-pdf.py`](./make-pdf.py): prints a case study page to an A4 PDF and warns if a page overflows
- [`example.md`](./example.md): the stage 1 draft for Nordkredit, built from the real win-loss CRM record and sales-call transcript in this repo
- [`case-study-nordkredit.html`](https://tajnelakos.github.io/akos-tajnel-claude-assets/marketing-assets/case-study-builder/case-study-nordkredit.html): the same Nordkredit draft as a page, with what is and isn't confirmed

## Why this account specifically

Nordkredit isn't a fresh example invented for this folder — it's the account that runs through the rest of the repo. [`sales-call-analysis/call-01-nordkredit.md`](../../knowledge-base/sales-call-analysis/call-01-nordkredit.md) is the resulting discovery call, and [`win-loss-analysis/win-loss-crm-export.csv`](../../knowledge-base/win-loss-analysis/win-loss-crm-export.csv) (OPP-1001) shows it closed won. This folder is that thread's actual ending, not a new, disconnected example.

## Current limitations

The customer sign-off this skill flags as a prerequisite is a real business step it can identify the need for but can't execute — getting Nordkredit's actual permission to quote Lena Virtanen and use the company's name publicly is a human process outside this repo's scope.
