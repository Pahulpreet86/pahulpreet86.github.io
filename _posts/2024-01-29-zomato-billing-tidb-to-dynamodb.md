---
layout: post
title: "One Table for a Billing Platform"
author: Pahul Preet Singh Kohli
categories: [Data Modelling, DynamoDB, Architecture, Case Study]
description: "Notes on Zomato's move of its billing platform from TiDB to DynamoDB, following one merchant's payout record through joined relational tables and then through a single table keyed by merchant, payout cycle and vertical."
comments: false
---

Zomato's engineering team wrote up their billing migration in "Unlocking performance, scalability, and cost-efficiency of Zomato's Billing Platform by switching from TiDB to DynamoDB". The results are the kind you re-read: response time down about 90%, throughput up four times, monthly cost halved. The part worth working through is the data model, because that is where the gains come from. Let me follow one merchant's payout record through both designs.

## What the relational model does with one payout

Suppose a restaurant, merchant M1, is paid out once a week and sells through two business verticals, say delivery and dining. In a relational schema, M1's billing data sits in tables that each hold one kind of thing: merchants, payout cycles, order line items, adjustments. To produce M1's statement for week 42 in the delivery vertical, the query joins those tables on merchant ID and cycle, filters by vertical and aggregates.

That is a reasonable shape while the tables are small. Zomato's tables had grown to billions of rows and terabytes of data, and that is where query performance dropped. Each join asks the query planner to split one logical question into a multi-step process, read from many disk locations and merge the pieces. Around that, the operational load grew too: schema changes and backups took longer, adding nodes to TiDB's distributed setup added complexity, and the team was managing replica sync, storage monitoring, node management, backups and migrations itself, with manual scaling and over-provisioning to survive peak days.

## Putting the payout in one place

DynamoDB has no planner that will join for you, so the model has to pre-arrange the data so that one read returns everything a statement needs. Zomato collapsed the relational schema into a single table using the adjacency-list pattern: items that belong together share a partition key and sit next to each other, so the whole payout for one merchant, one cycle and one vertical comes back from one partition, with no multi-location retrieval.

{% include diagram.html name="zomato-single-table" caption="Figure 1. The same merchant's billing data as joined relational tables and as one DynamoDB table keyed by merchant, payout cycle and vertical." %}

For M1 the partition key is composite: merchant ID, payout cycle and business vertical together. M1's week-42 delivery payout and M1's week-42 dining payout land in different partitions, and so does every other merchant's every cycle. Because the key varies across merchants, cycles and verticals rather than merchants alone, reads and writes distribute evenly instead of piling onto the largest merchants.

Two questions are still unanswered by that key. First, the table is keyed from the merchant's side, so a question from the other side of a many-to-many relationship has no cheap path. Zomato added an inverted index, a secondary index whose key reverses the table's, so the other side of the relationship becomes a direct lookup. Second, a global secondary index can develop its own hot partition when many items share one index key. Their GSI key takes the form `<index-key>_<division-number>`, with the division number coming from business logic, so writes under one index key spread across several partitions. A reader who wants everything under that index key then queries each division and merges; that fan-out is small and fixed at design time, unlike the one a planner produces at query time.

## What changed for the same request

Replay M1's statement. On TiDB the planner joins across tables and aggregates from many disk locations; on DynamoDB the service reads one partition and gets the collection. Zomato reports an average decrease in response time of about 90%, to around 75 ms, and the microservice's throughput rose from 2,000 RPM to 8,000 RPM. Because DynamoDB is serverless and scales automatically, the over-provisioning for peak days went away, and the billing system's monthly cost fell by 50%. They also note consistent performance regardless of data size or concurrency, which is the property the join-heavy model lost as the tables grew.

The assumption behind this model is that the access patterns are known up front. The composite key answers "this merchant's payout for this cycle and vertical" and the inverted index answers the reverse; a new question that fits neither needs a new index, where the relational model would have absorbed it with a new query. So before copying the pattern, list the questions your billing service actually asks, count how many are served by one partition key and one inverted index, and decide whether the remainder is small enough to live with.
