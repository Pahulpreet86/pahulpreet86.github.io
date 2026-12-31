---
layout: post
title: "One Table for a Billing Platform"
author: Pahulpreet Singh Kohli
categories: [Data Modelling, DynamoDB, Architecture, Case Study]
description: "Notes on Zomato's move of its billing platform from TiDB to DynamoDB, following one merchant's payout record through joined relational tables and then through a single table keyed by merchant, payout cycle and vertical."
image: assets/images/heroes/zomato-billing-tidb-to-dynamodb.png
comments: false
---

> **In short:** Zomato's billing gains from moving TiDB to DynamoDB came from the data model: one table keyed so that a single partition holds a whole payout. The model depends on knowing the access patterns up front.

- At billions of rows, the relational model's joins across many disk locations slowed queries, and running TiDB at that size added operational load.
- A single table with a composite key of merchant, payout cycle and vertical returns a whole payout from one partition and spreads reads and writes evenly.
- An inverted index and a divided GSI key answer the two questions the main key leaves open.
- For the same statement request, response time fell about 90%, throughput rose four times and monthly cost halved.
- Before copying the pattern, check how many of your questions one partition key and one inverted index can serve.

Zomato's engineering team wrote up their billing migration in "Unlocking performance, scalability, and cost-efficiency of Zomato's Billing Platform by switching from TiDB to DynamoDB". The results are the kind you re-read, and they come from the data model, so that is what I want to work through. Let me follow one merchant's payout record through both designs.

## Joins across billions of rows slowed the relational model

Suppose a restaurant, merchant M1, is paid out once a week and sells through two business verticals, say delivery and dining. In a relational schema, M1's billing data sits in tables that each hold one kind of thing: merchants, payout cycles, order line items, adjustments. To produce M1's statement for week 42 in the delivery vertical, the query joins those tables on merchant ID and cycle, filters by vertical and aggregates.

That is a reasonable shape while the tables are small. Zomato's tables had grown to billions of rows and terabytes of data, and that is where query performance dropped. Each join asks the query planner to split one logical question into a multi-step process, read from many disk locations and merge the pieces. The operational load grew too:

- Schema changes and backups took longer.
- Adding nodes to TiDB's distributed setup added complexity.
- The team was managing replica sync, storage monitoring, node management, backups and migrations itself.
- Manual scaling and over-provisioning were needed to survive peak days.

## One table keyed by merchant, cycle and vertical holds the whole payout

DynamoDB has no planner that will join for you, so the model has to pre-arrange the data so that one read returns everything a statement needs. Zomato collapsed the relational schema into a single table using the adjacency-list pattern: items that belong together share a partition key and sit next to each other, so the whole payout for one merchant, one cycle and one vertical comes back from one partition, with no multi-location retrieval.

{% include diagram.html name="zomato-single-table" caption="Figure 1. The same merchant's billing data as joined relational tables and as one DynamoDB table keyed by merchant, payout cycle and vertical." %}

For M1 the partition key is composite: merchant ID, payout cycle and business vertical together. M1's week-42 delivery payout and M1's week-42 dining payout land in different partitions, and so does every other merchant's every cycle. Because the key varies across merchants, cycles and verticals rather than merchants alone, reads and writes distribute evenly instead of piling onto the largest merchants.

## Two indexes cover the questions the key leaves open

That key still leaves two questions unanswered:

- The table is keyed from the merchant's side, so a question from the other side of a many-to-many relationship has no cheap path. Zomato added an inverted index, a secondary index whose key reverses the table's, so the other side of the relationship becomes a direct lookup.
- A global secondary index can develop its own hot partition when many items share one index key. Their GSI key takes the form `<index-key>_<division-number>`, with the division number coming from business logic, so writes under one index key spread across several partitions.

A reader who wants everything under that index key then queries each division and merges; that fan-out is small and fixed at design time, unlike the one a planner produces at query time.

## The same statement request got faster and cheaper

Replay M1's statement. On TiDB the planner joins across tables and aggregates from many disk locations; on DynamoDB the service reads one partition and gets the collection. Zomato reports:

- an average decrease in response time of about 90%, to around 75 ms;
- microservice throughput up from 2,000 RPM to 8,000 RPM;
- no more over-provisioning for peak days, because DynamoDB is serverless and scales automatically, and a 50% fall in the billing system's monthly cost;
- consistent performance regardless of data size or concurrency, which is the property the join-heavy model lost as the tables grew.

## Copy the pattern only if you know your access patterns

The assumption behind this model is that the access patterns are known up front. The composite key answers "this merchant's payout for this cycle and vertical" and the inverted index answers the reverse; a new question that fits neither needs a new index, where the relational model would have absorbed it with a new query. So before copying the pattern, list the questions your billing service actually asks, count how many are served by one partition key and one inverted index, and decide whether the remainder is small enough to live with.
