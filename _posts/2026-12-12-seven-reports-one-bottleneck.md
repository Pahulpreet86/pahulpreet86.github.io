---
layout: post
title: "Seven Reports, One Bottleneck"
author: Pahul Preet Singh Kohli
categories: [Strategy, AI Adoption, Data Governance, Operating Model]
description: "Seven AI reports this year agree the blocker is the operating model, not talent or models. Following one domain, vendor management, through the usual order and through SPAR to see why the sequence decides whether the agent reaches production."
comments: false
---

Seven AI reports were published this year by large consultancies and model labs, and they agree on the blocker. It is not talent and it is not models. It is the operating model. Agentic AI stalls on undefined decision rights, unmapped accountability and weak data governance, and the firms that scaled did governance and data first and treated the agent as the last mile.

That matches what I see, and the clearest way to show why is to follow one domain through both orders. Take vendor management.

## Chat first, agents next, governance later

Suppose Procurement wants an agent. The programme starts where most do: a chat interface over the contract repository. Within a few weeks a buyer can ask "which vendors have contracts expiring next quarter" and get a list. The demo lands well.

The list is wrong, though not obviously. Legal holds contracts under its own vendor IDs, Procurement's tool holds them under another, and the ERP has a third set of supplier numbers. The same vendor appears as three records, two with expiry dates. The agent picks one, because nobody has decided which is authoritative. The buyer, who knows the vendors, quietly corrects the list in her head.

Next the programme adds actions. The agent drafts renewal notices and raises purchase requisitions. Now the undefined things start to matter, because the agent is doing rather than answering. Who approves a renewal above a threshold? The agent cannot find a rule, so it drafts everything. Is the agent allowed to read the pricing schedule from a competing bid when it summarises a contract? Nobody tagged that field, so it reads it. A notice goes out under the wrong entity name, the one from the Legal record.

Then governance arrives, "later", as a review. Security asks who owns "vendor". Three teams say they do. Finance asks where the agent's requisitions are recorded, and the answer is in the agent's own logs. The programme pauses to sort out ownership, and the pause becomes the stall. You get demos quickly and production never, because each layer was built on something undefined below it.

## Semantic, policy, access, readiness

The sequencing that works is bottom-up, and I call it SPAR. Each layer settles one question so the next layer can assume the answer.

{% include diagram.html name="spar-sequence" caption="Figure 1. Semantic, Policy, Access, then Readiness. Each layer gives the next one something solid to stand on." %}

Semantic first. Define "vendor" once: one record, one ID, one expiry date per contract, versioned in a semantic layer Procurement owns. The Legal tool, the procurement tool and the ERP map their records to it. They do not get to redefine it. The Q1 question now has exactly one correct list.

Policy next. The vendor data product gets a contract and an owner, the head of Procurement, who signs off on the definition and its changes. Fields get tags: competitor pricing is confidential, vendor contacts are PII, and those tags drive masking as code. Bring in a new tool and it inherits the rules rather than being configured by hand.

Access third. One gateway carries the user's identity into every call the agent makes. A category buyer sees contracts in her category and nothing else, the gateway checks policy per tool and logs the trail, and every renewal notice or requisition the agent drafts is written back into the vendor record in the system of record. Without this step the agent creates a new silo, its own logs, faster than any SaaS tool ever did.

Readiness last. Only when the first three hold does the domain open to agents. The domain owner signs off once permissions have been tested against real users and rollback has been exercised.

Replay the two requests. "Which vendors expire next quarter" returns one vendor per row, each with the date the owner would give you. "Draft the renewal notice" produces a document under the authoritative entity name, routed to the approver the policy names, recorded against the vendor under the buyer's identity. The agent is the last mile over a domain that already works.

One domain, owned, live in a quarter. Then the next. Bottom-up is slower to the first demo and faster to the first thing in production.

So the decision is which domain goes first. Look at your vendor renewal calendar and find the domain with its biggest renewal coming up. Start there, because the renewal gives you a date, a budget line and a reason to make the vendor map to your definitions rather than the other way round.
