---
layout: post
title: "Context Layer, Semantic Layer, Ontology: Three Words, Three Problems"
author: Pahulpreet Singh Kohli
categories: [Engineering, Semantic Layer, Ontology, AI Agents]
description: "Semantic layer, ontology and context layer get used interchangeably. Following one agent task, pausing a shipment for the customer who called, shows that each prevents a different failure and why the order you build them in matters."
comments: false
---

Suppose a support rep types one instruction into an agent: "pause the shipment for the customer who called." Each of the terms in the title, plus a fourth, exists to stop one specific way this instruction goes wrong. The terms get used interchangeably; they solve different failures.

Start with the simplest implementation. The agent has read access to the warehouse and a prompt. It searches for the caller's phone number, finds a customer record, finds a linked shipment, and calls a `pause` endpoint. For the common case this works.

## Which customer, and which shipment?

Change one condition. Suppose the phone number matches a row in the CRM's `customers` table and a row in billing's `accounts` table, and the two systems disagree on what a customer is. CRM counts anyone who has ever had a conversation; billing counts anyone with a paid invoice in the trailing 90 days. The caller is a customer in CRM and not in billing. The agent uses whichever table it queried first, so it either pauses a shipment for the wrong record or tells the rep that no active customer exists.

This is the failure a **semantic layer** prevents. It holds one definition of "customer", versioned and owned by someone, and every query, dashboard and agent reads that definition instead of inferring one from a table name. The agent no longer guesses which `customers` is real, because there is one answer and a person accountable for it.

Now suppose definitions are consistent and the agent finds exactly one customer. That customer has three accounts, each account has contracts, and shipments hang off contracts rather than off the customer. The agent knows what a customer is but not how to reach a shipment. It hunts for a `customer_id` column, finds one in `shipments` that is a stale denormalised copy, and pauses a shipment belonging to a different account.

An **ontology** prevents this. It records the relationships: a customer has accounts, an account has contracts, a contract has shipments. The agent walks customer → account → contract → shipment because the path is declared, so nobody hard-codes it in a prompt or rediscovers it by guessing at foreign keys.

## What does the agent need in front of it right now?

With definitions consistent and relationships declared, there is still the question of what to load into the model's window. The customer has twelve contracts. Two prior tickets explain that the caller asked for a hold last month and it was released early by mistake. One internal policy says shipments under a disputed contract cannot be paused without finance approval. None of this lives in the ontology; it lives in tickets and documents.

The **context layer** solves retrieval: given this task, which definitions, documents and prior decisions belong in front of the agent now? Without it, the agent either reads everything, and the dispute policy drowns among eleven irrelevant contracts, or reads nothing and repeats last month's mistake.

A fourth layer covers what the first three leave open. Even with the right shipment identified and the right policy loaded, "pause" is free text until something turns it into an operation. Palantir's term for this is the **kinetic layer**: modelled actions with validity rules and permissions. "Pause shipment" becomes a defined action that checks the contract is not under dispute, checks the rep is allowed to hold shipments, and writes an audit record. Until that exists, an agent allowed to act is a liability.

{% include diagram.html name="four-layers" caption="Figure 1. Semantic, ontology, context, kinetic. Each layer assumes the one below it is already consistent." %}

## Why the order matters

Replay the instruction with all four in place. Semantic: "customer" resolves to one record. Ontology: the path to the shipment is declared. Context: the two tickets and the dispute policy are loaded; the other eleven contracts are not. Kinetic: the pause runs as a governed action, or is refused with a reason the rep can act on.

Now remove one layer and watch what the next inherits. Without the semantic layer, the ontology relates things that are not consistently defined, so it walks from the wrong customer. Without the ontology, the context layer retrieves fragments that mention the right name and the wrong account. Without permissions on actions, perfect retrieval still ends in an unguarded write.

You will need all four eventually. The decision is sequencing. Before adding retrieval or actions to an agent, check whether the entities it acts on have one owned definition. If they do not, every layer above will be precise about something nobody has agreed on. Build semantics first, then relationships, then retrieval, then action.
