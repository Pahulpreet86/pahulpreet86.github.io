---
layout: post
title: "Buyer vs User: The JTBD Mistake That Sinks Enterprise Products"
author: Pahul Preet Singh Kohli
categories: [Product Management, Jobs to Be Done, B2B, AI Products]
description: "One AI data product with its buyer's job and its user's job written down separately, and why per-seat pricing hides the user's job while per-outcome pricing puts it on the invoice."
comments: false
---

The person who pays for your product is not the person who has the job to be done. In B2B, the buyer wants the budget line to look good and the renewal to be defensible. The user wants their Tuesday afternoon back. Jobs-to-be-Done breaks the moment you blur those two, and I see it break most often in data and AI products.

Suppose we sell an assistant that answers business questions over a company's governed data. A head of data signs the contract. An operations analyst uses it. Write the two jobs down separately and they do not resemble each other.

The buyer's job: show the board we have an AI strategy. Progress looks like a logo on a slide, a launch email, a count of connected sources and a vendor the board has heard of. The job is done the day the contract is signed and the announcement goes out.

The user's job: answer the question my VP asked without opening six dashboards. Progress looks like a correct number, with the definition it used, in the time it takes to type the question. The job is done on Tuesday afternoon when the answer goes back to the VP, and it is undone every time the assistant returns a confident number from the wrong definition.

## What happens when we build for each?

Build for the buyer's job and the roadmap fills with breadth. More connectors, a chat box on every page, an admin console with usage charts, an insights panel on the home screen. Each of these demos well, because a demo is the buyer's job performed in front of the buyer. Months later the analyst has tried the assistant twice, received one answer that disagreed with her dashboard, and gone back to the six dashboards. The buyer has a strategy. The company has a shelf.

Build for the user's job and the roadmap narrows. The assistant has to use the same definitions the dashboards use, so an answer never contradicts them. It has to show which definition it used, so the analyst can defend the number to the VP. It has to say "I cannot answer that from the governed data" rather than guess. None of this demos as well. But the analyst's Tuesday gets shorter, she asks a second question, and her team starts asking too.

Build for the first and you get a demo. Build for the second and you get adoption, which is what makes the first true. There is an AI strategy because people are using it.

## How does pricing expose or hide the user's job?

The fix is boring: write the two jobs down separately, prioritise the user's, and make sure the buyer can see the user's job being done. The last part is where pricing does work that no report can.

Suppose we price per seat. The buyer licenses the analytics team. The invoice is the same in the first month, when everyone is curious, and in the ninth, when the analyst has gone back to her dashboards. Nothing on the bill tells the buyer whether a single Tuesday was saved, so the buyer judges the renewal on the only thing visible: whether the strategy still looks good on a slide. Per-seat pricing hides the user's job from the person who decides whether to keep paying for it.

Now suppose we price per resolved question: an answer the user accepted and did not re-check against a dashboard. The invoice becomes a count of the user's job being done. If adoption stalls, the bill falls and the buyer notices in a finance review long before the renewal. If adoption grows, the buyer can take the invoice to the board as evidence rather than as a cost. A per-resolved-ticket price does this automatically; a per-seat price hides it.

It also disciplines us. Under per-seat pricing the breadth features are free to ship, because they do not change the bill. Under per-outcome pricing a feature that does not produce an accepted answer produces no revenue, so the roadmap drifts toward the user's job on its own.

Take your top three roadmap items for this quarter and write next to each one whose job it serves. If the column says "buyer" three times, you are building a demo. Then look at your price list and ask whether the buyer could tell, from the invoice alone, that the user's job got done.
