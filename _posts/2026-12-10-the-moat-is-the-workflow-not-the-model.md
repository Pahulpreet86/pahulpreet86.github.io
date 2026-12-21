---
layout: post
title: "The Moat Is the Workflow, Not the Model"
author: Pahul Preet Singh Kohli
categories: [Strategy, AI Products, Buy vs Build, Enterprise Architecture]
description: "Following one enterprise through buying a support agent, from what the vendor has to learn on day one to what the buyer still owns when the contract ends, and why that flips the build-versus-buy question."
comments: false
---

Neither the model nor the data is the moat. Most AI founders I talk to have quietly accepted this. What is left is context on the problem: knowing which stakeholder holds the budget, knowing the existing IT stack well enough to slot in without a six-month integration project, knowing how the work actually flows between teams. The vendor who learns that first wins the account. The question for the buyer is who owns what was learnt.

Suppose a retailer signs a two-year contract for a customer-support agent. The agent will handle "where is my order" and "I want a refund" tickets, and the retailer pays per ticket the agent resolves. That pricing is not unusual any more. One agent vendor reached $400M in annual recurring revenue this year, doubling in five months, by billing per resolved ticket and letting customers edit the agents with whatever coding tool they like. The buyer is paying for an outcome in their workflow, not for a model.

## What the vendor has to learn on day one

Follow the first ticket. A customer writes "my order hasn't arrived". To resolve it the agent needs to know that "order" in a customer message means the e-commerce order number, not the warehouse shipment ID that the logistics system calls an order. It needs to know that a refund above a threshold Finance set must go to a human. It needs to know that returns from marketplace sellers follow a different policy, and that a missing parcel escalates to the team that owns the carrier relationship, not to general support.

None of that was in the model. The vendor learnt it during integration, from the retailer's support leads, in workshops and in the comments on failed test tickets. Then it was encoded somewhere so the agent could act on it. Where it was encoded is the whole question, because two versions of this retailer exist and they look identical for the length of the contract.

## What the buyer owns when the contract ends

In the first version, the definition of "order", the refund threshold and the escalation map all live in the vendor's agent configuration. The rule for what counts as "resolved" is the vendor's. Each resolution is written to the vendor's dashboard and nowhere else. The agent works well, so nobody minds. Then the contract comes up for renewal with a higher per-ticket price. The retailer looks at what it holds: a ticketing system full of closed tickets, and a vendor who now understands its support operation better than it does. Switching means re-teaching a new vendor everything, so the retailer renews, and the moat the vendor built was made of the retailer's own knowledge.

In the second version, the retailer owns the definitions. "Order", "resolved" and "refund eligible" sit in its own semantic layer, versioned, with owners in Operations and Finance. The refund threshold and the escalation map are policy the retailer holds and the agent reads. The agent calls the retailer's systems through one gateway that carries the customer's identity and writes every resolution back into the retailer's ticketing and order records. The vendor's agent is an execution engine running on the retailer's meaning and leaving its state behind in the retailer's systems.

Replay the renewal. The retailer can measure "resolved" by its own definition, so the per-ticket price can be checked against its own numbers. It can put a second vendor on the same definitions and compare. It can build, because the hard part, the written-down knowledge of how support actually works, is already its own. The vendor still has to earn the renewal.

For enterprise teams this flips the build-versus-buy question. You do not need to own the model, and you probably should not try. You need to own the workflow, the definitions it runs on and the state it writes back, because those are the parts no vendor can take with them when the contract ends. Own the meaning, rent the compute.

The check takes one meeting. Open the contract for any AI tool you have bought and find three things: where "resolved", or whatever the outcome metric is, is defined; where the escalation and approval rules live; and where the result of each interaction is written. If all three answers are "inside the vendor's platform", the moat exists, but it is the vendor's, and the thing it is protecting is your knowledge of your own business.
