---
layout: post
title: "Data Mesh Finally Has a Forcing Function"
author: Pahul Preet Singh Kohli
categories: [Strategy, Data Mesh, Data Governance, AI Agents]
description: "Data mesh had the right diagnosis in 2019 and no forcing function. Following one metric, revenue, through a dashboard reader and then an agent shows why the domain contract stops being optional the moment the consumer is a machine."
comments: false
---

Data mesh had the right diagnosis and no forcing function. The idea was written down in 2019: domain ownership, data as a product, self-serve platform, federated governance. Most organisations nodded and kept the central lake. The reason is not that anyone disagreed. It is that the only consumer of a well-governed data product was a dashboard, and dashboards tolerate mess.

Follow one metric to see what "tolerate" means. Suppose Sales defines revenue as bookings: total contract value at signature, in the deal's currency. Finance defines revenue as recognised: the portion earned each month after delivery, in reporting currency. Both teams load their table into the lake, and both tables have a column called `revenue`. Nobody wrote down which is which, because everyone who looks at them already knows.

## The dashboard reader

A regional sales director opens the Q3 dashboard. The revenue tile is high, and she knows it is bookings because it is the sales dashboard and a three-year deal closed in September. She does not compare it to the board pack, because she knows the board pack is recognised revenue and would be lower. When her number differs from Finance's she can explain why in one sentence.

The ambiguity in the data was real, and it was resolved in her head for free. That is why the domain contract, the named owner and the written definition looked like governance theatre: documents describing something every reader already knew. The lake stayed central and the dashboards kept working because a human supplied the missing definition every time.

## The agent

Now ask an agent the question the director answers for herself: "How did Q3 revenue compare to forecast, and which regions missed?" The agent searches the lake and finds two tables with a `revenue` column. The forecast table, from Finance, is recognised revenue by region by month. The agent picks the Sales `revenue` table because it has more rows, joins it to the forecast on region and quarter, and sums.

On one side of the join is a three-year contract counted in full in September. On the other is one quarter of recognised revenue. The agent reports that the region beat forecast by a wide margin, ranks the other regions, formats a table and offers to draft the commentary. The number is confident, fast and wrong, and nothing in the loop knew to ask whether the two revenues differ, because the only thing that used to know was the human reading the dashboard.

{% include diagram.html name="mesh-forcing" caption="Figure 1. A dashboard reader resolves the ambiguity in their head. An agent cannot, so the domain contract stops being optional." %}

This is the forcing function. For the dashboard, the contract was optional because the reader carried the definition. For the agent, the contract is the only place the definition can live. An agent that joins Sales revenue to Finance revenue without knowing they differ produces a confident wrong number at machine speed, and the difference between an agent you can ship and one you cannot is whether that knowledge was written down somewhere it could read.

## What the contract has to say

Replay the question after both domains publish a data product. Sales publishes `bookings` with a contract that states the grain, the currency, the owner, and the sentence "total contract value at signature; not comparable to recognised revenue". Finance publishes `recognised_revenue` with its own contract and the forecast tied to it. Neither column is called `revenue` any more, and each has a person whose name is on the definition.

The agent now reads the forecast's contract, sees it is recognised revenue, and joins it to the table whose contract says the same. The regions that missed are the ones Finance would name. If someone asks for bookings against forecast, the agent can say the two are defined differently and show both, which is exactly what the director would have said.

So the forcing function arrived, five years late. The teams that treated data mesh as an org-chart exercise, renaming teams "domains" and leaving the lake's ambiguous columns untouched, will struggle, because an agent cannot be reorganised into understanding. The teams that treated it as "every domain publishes a contract an agent can trust" are already ahead.

Data mesh was never about the architecture diagram. It was about who is accountable for meaning. The check is a search: find every table in your lake with a column called `revenue`, or `customer`, or `active`. For each one, name the person who would sign off on its definition. Where you cannot, the dashboards have been covering for you, and the first agent you ship will stop covering.
