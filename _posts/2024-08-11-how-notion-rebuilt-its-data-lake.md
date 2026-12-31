---
layout: post
title: "Why Notion Left Snowflake for Its Own Data Lake"
author: Pahulpreet Singh Kohli
categories: [Data Engineering, Architecture, Data Lake, Case Study]
description: "Notes on Notion's engineering post about moving from sharded Postgres to Snowflake to a Hudi data lake on S3, following one edited block through each design to see why an update-heavy workload broke the warehouse approach."
image: assets/images/heroes/how-notion-rebuilt-its-data-lake.png
comments: false
---

> **In short:** Notion moved its analytics from sharded Postgres to Snowflake and then to a Hudi data lake on S3 because 90% of its upserts are updates. A warehouse fed by per-shard connectors spends most of its effort rewriting rows it already holds.

- Sharded Postgres handled single-row edits well, but reading across all 480 shards became complex and costly.
- Snowflake fed by 480 Fivetran connectors turned every edit into a merge, so the update-heavy workload made ingestion slow, complicated and expensive.
- The 2022 streaming lake (Debezium, Kafka, Hudi and Spark) treats updates as the normal case, and Notion's reported savings and speed-ups follow from that.
- Before wiring a warehouse to an operational database, measure how many of your changes are updates.

These are my notes on Notion's engineering post, [Building and scaling Notion's data lake](https://www.notion.com/blog/building-and-scaling-notions-data-lake). It describes three generations of their analytics pipeline. I want to follow a single block through each one to make the reasoning concrete.

Everything in Notion is a block: a paragraph, an image, a table row, a page. Every block shares the same structure, schema and metadata, so a page is a tree of block rows. Suppose a user renames a heading three times in one hour: "Q3 plan" becomes "Q3 planning", then "Q3 plan (draft)", then back to "Q3 plan". In Postgres that is one row updated three times. No new row appears; the block ID stays fixed and the content column changes. Hold on to that, because each architecture has to cope with it.

## Before 2021, sharded Postgres made cross-shard reads costly

Notion's infrastructure was built on an AWS Postgres database. Data volumes doubled every 6 to 12 months and pushed the database to hundreds of terabytes, so they sharded horizontally:

- first 32 physical instances with 15 logical shards each;
- later 96 physical instances with 5 logical shards per instance, 480 logical shards in total.

Our heading lives on exactly one of those 480 shards, and the three edits are three in-place updates there. Postgres handles that well. The cost was elsewhere: anything that wanted to read across the whole dataset now had to deal with 480 shards, and the setup grew complex and costly to maintain.

## After 2021, Snowflake through 480 connectors spent its time on merges

The first fix was a data warehouse. Notion used Fivetran to read the Postgres write-ahead log (WAL) and load it into Snowflake, one hourly connector per logical shard, 480 connectors. Now follow the heading. Each of the three edits lands in the WAL as a change event. The connector picks them up, and Snowflake has to apply each one as an upsert: find the existing row for that block ID and overwrite it. Three merges, for a block whose final state matches its first.

That is the shape of Notion's whole workload. 90% of Notion's upserts are updates, not inserts, so most of the work the warehouse does is locating and rewriting rows it already holds rather than appending new ones. Two problems followed:

- Ingestion and transformation slowed down, got more complicated, and became costlier and more resource-intensive.
- 480 connectors were hard to manage, especially during re-sharding and maintenance, when the mapping from shard to connector had to change underneath them.

## In 2022, a lake built around updates fixed ingestion

The 2022 design replaced the connectors with a streaming path:

- Debezium connectors stream incremental changes from Postgres into Kafka.
- Apache Hudi takes the Kafka stream and stores and processes it on S3. Hudi was chosen because it handles an update-heavy workload efficiently.
- Spark is the main processing engine for transforming, denormalising and enriching the data, and for feeding analytics, ML and search.
- Continuous incremental ingestion is paired with infrequent full Postgres snapshots, which are used only to bootstrap a new table into S3.

{% include diagram.html name="notion-lake" caption="Figure 1. Three generations: sharded Postgres alone; 480 Fivetran connectors into Snowflake; Debezium → Kafka → Hudi on S3 with Spark." %}

Replay the three heading edits. Debezium emits three change events into Kafka as they happen, not on an hourly schedule. Hudi applies them to the block's record on S3 by block ID, which is the operation it is built for. Spark reads the current state downstream. The update that strained the warehouse is the normal case for this stack.

The results Notion reports follow from that:

- Moving large datasets from Postgres to the lake saved over a million dollars in 2022, and proportionally more in 2023 and 2024.
- Ingestion time for smaller tables dropped from days to minutes, and for larger tables from days to hours.
- Resyncs completed within a day without downtime on the live databases.
- Storage efficiency, compute efficiency and data freshness all improved, and that fresher data is what enabled the Notion AI features shipped in 2023 and 2024.

## Measure your update ratio before choosing a warehouse

Before you wire a warehouse to your operational database through per-shard connectors, measure your own change stream: count how many events are updates to existing rows versus inserts of new ones. If the ratio looks anything like Notion's 90%, the merge work will dominate your ingestion cost, and a storage layer designed for upserts belongs in the comparison from the start.
