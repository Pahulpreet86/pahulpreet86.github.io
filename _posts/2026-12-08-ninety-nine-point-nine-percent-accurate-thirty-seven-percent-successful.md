---
layout: post
title: "99.9% Accurate, 37% Successful"
author: Pahulpreet Singh Kohli
categories: [Strategy, AI Agents, Enterprise Architecture, Data Governance]
description: "Why an agent that is right 99.9% of the time fails most long workflows, traced through a 40-step invoice-reconciliation run to the one step where a missing definition turns a lookup into a guess."
image: assets/images/heroes/ninety-nine-point-nine-percent-accurate-thirty-seven-percent-successful.png
comments: false
---

> **In short:** An agent that is right 99.9% of the time per step still fails most long workflows, because errors compound. The steps that fail are the ones whose definitions are not written down anywhere the agent can read, and a context layer turns those guesses into lookups.

- Per-step accuracy multiplies across a run, so a small gain per step becomes a large gain over the whole workflow.
- A 40-step invoice run looks safe for one invoice but falls back to 37% over a morning's 25 invoices.
- A step with no written definition is not 99.9% accurate at all; for some cases it is wrong every time.
- A context layer stores definitions, policies, access rules and run logs behind one governed path, so the agent and the clerk read the same thing.

## Per-step errors compound over a long run

An agent that gets each step right 99.9% of the time completes a 1,000-step workflow about 37% of the time. That line was shown at re:Invent this month, and it is the whole enterprise-agent problem in one piece of arithmetic.

The arithmetic is just multiplication:

- Each step succeeds with probability 0.999. The run succeeds only if every step does, so we multiply 0.999 by itself a thousand times: 0.999^1000 ≈ 0.37.
- Change one digit. At 0.9999 per step, 0.9999^1000 ≈ 0.90.

Moving per-step accuracy from 99.9% to 99.99% moves the whole workflow from failing most of the time to succeeding nine times in ten, because the gain compounds across every step the way the error did.

{% include diagram.html name="compounding-error" caption="Figure 1. Success of the whole workflow against the number of steps. A small gain per step compounds into a large gain over the run." %}

## A morning of invoices is a thousand steps

Suppose an invoice-reconciliation agent. For each supplier invoice it:

- reads the PDF and extracts the supplier name, invoice number, amount, currency and due date;
- looks the supplier up in the vendor master, finds the matching purchase order and pulls the goods receipt;
- compares quantities and unit prices and checks the difference against tolerance;
- applies tax, checks payment terms and decides the approval route;
- posts to the ledger and writes the status back.

Call it 40 steps. At 99.9% per step, one invoice comes out right 0.999^40 ≈ 96% of the time, which sounds fine. But the agent handles 25 invoices a morning, so by lunch it has taken 1,000 steps and the chance that every invoice is right is back to 37%.

## A missing definition makes a step wrong every time

Now look at step 23: compare the invoice amount to the purchase order amount and flag the invoice if the difference exceeds tolerance. Which amount?

- Procurement stores the PO net of tax in the supplier's currency.
- Finance expects gross in reporting currency.
- The tolerance is "2%", and it lives in the comment column of a spreadsheet.

There is no definition of "amount" anywhere the agent can read, so it compares whichever two fields it finds first.

Suppose the invoice shows 12,000 gross, which is 10,000 net plus 20% VAT, and the PO shows 10,000 net. The agent compares 12,000 to 10,000, sees a 20% difference, and routes the invoice to exceptions. It does the same for every VAT-bearing invoice that morning. Step 23 was never 99.9% accurate. For this class of invoice it is wrong every time, because the accuracy figure assumed each step had a correct answer written down somewhere, and this one did not.

The demo made the same point from the other direction. The only lever that moved the number was context: business context lifted accuracy from 54% to 89%, and adding domain expert judgment took it to 97%. The model did not change. What changed was how much of the operational knowledge was written somewhere the agent could read it.

## A context layer turns guesses into lookups

In most enterprises, very little of that knowledge is written down. It is in people's heads, in the comment column, in the unwritten rule that "customer" means something different in Sales and Finance. This is why I keep arguing that governance has to live at the data layer.

A context layer is not a prompt. For the invoice agent it holds:

- a versioned definition of "invoice amount" that states net or gross, which currency and which exchange-rate date, with an owner in Finance;
- the 2% tolerance stored as a policy with its history, instead of a cell comment;
- the access rule that says which supplier records the agent may read;
- the log of how each reconciliation actually ran, so a failure can be traced to a step.

All of it is exposed through one governed path, so the agent and the clerk read the same thing.

Replay step 23 with that in place. The agent reads "amount = net, supplier currency, converted at the invoice-date rate", converts the PO to the same basis, and applies 2% to a difference it can compute. The step becomes a lookup, and lookups are where 99.99% lives. Build that and the arithmetic compounds in your favour. Skip it and you have given agents a faster way to be wrong.

## What to check in your own workflows

- Pick one agent workflow, list its steps, and for each step write down where the definition it depends on lives.
- Count the steps where the answer is "in someone's head" or "in a comment column".

Those steps are not 99.9% accurate whatever the benchmark says, and each one is a factor in the multiplication.
