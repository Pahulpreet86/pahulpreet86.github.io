---
layout: post
title: "The Next Vendor Lock-in Is Meaning"
author: Pahul Preet Singh Kohli
categories: [Engineering, Semantic Layer, Vendor Lock-in, Data Governance]
description: "You can export your data from any vendor. Try exporting your definitions. Following one metric, active customer, through a BI tool switch shows where meaning gets locked in and what it takes for definitions to outlive the application."
comments: false
---

Suppose your company reports one number every Monday: active customers. It comes from a dashboard in your BI tool. The dashboard reads a metric called `active_customers`, defined inside the tool four years ago by an analyst who has since left. The definition says a customer is active if they have at least one paid order in the trailing 90 days, excluding refunds and internal test accounts.

Now suppose you switch BI tools. Procurement did its job: the contract says your data is yours, and the export runs cleanly. Every table lands in the new tool. On Monday the new dashboard shows a different active customer count.

Nothing in the data changed. The definition did.

## Where did the definition live?

Trace what was exported. The tables came across: orders, customers, refunds. The metric did not, because the metric was never data. It was a formula in the old tool's modelling layer, written in that tool's expression language, with the 90-day window, the refund exclusion and the test-account filter encoded there. The new tool has its own modelling layer and its own idea of "active". Someone rebuilt the metric from memory. The memory kept the 90 days and forgot the test accounts.

So the Monday number moved, and nobody can say why, because the old definition is readable only inside a tool you no longer pay for. That is lock-in you cannot see on the invoice. The contract let you take the rows. It never promised you could take the meaning.

This is getting worse, because every vendor is now racing to own the semantic layer. Their agent reasons over their definition of "customer", "churn", "pipeline". The better the agent gets at answering in that vendor's terms, the more of your institutional meaning accumulates inside a product boundary. Switching then changes not one dashboard but every answer the agent has ever given.

## What would have to be true for the number to survive?

Run the switch again with one change. The definition of active customer lives in a repository you control: a versioned file stating the 90-day window, the refund exclusion and the test-account filter, with an owner and a change history. The old BI tool did not define the metric; it mapped to this definition. The new tool is required to do the same before it goes live.

Now the export carries the tables, and the repository already carries the meaning. The new tool's `active_customers` is wired to the same definition, so Monday's number matches Friday's. When a vendor's figure disagrees with yours, the vendor is wrong by construction, because your definition is the one the business agreed to. If a difference does appear, the diff sits in your repository's history, not in a support ticket.

Storage already went through this. Before open table formats, a table's physical layout was whatever the warehouse engine chose, so leaving the engine meant re-exporting and re-loading everything in a shape the next engine liked. Hudi, Iceberg and Delta reversed the dependency: the files on object storage carry a published format with their own metadata and history, and the engine reads them rather than owning them. Switch engines and the files stay put. Definitions need the same independence from the application. The definition must outlive the tool that displays it.

{% include diagram.html name="definitions-outlive" caption="Figure 1. Open table formats let files outlive the engine. Definitions need the same independence from the application." %}

The defence is unglamorous, and it is work before it is tooling. Define each core entity and metric once, in a repository you control, with version history and an owner. Require every tool, including the AI ones, to map to your definitions rather than redefine them. Treat a tool that cannot map to an external definition the way you would treat a warehouse that cannot read an open table format: a reason to look elsewhere.

There is a test you can run on your own stack this week without switching anything. Pick your most-reported metric and ask where its definition is stored. If the answer is "inside the BI tool", then if you switched that tool tomorrow, "active customer" would not mean the same thing on Monday, and neither would revenue. Whatever agent you connect next will inherit exactly that.
