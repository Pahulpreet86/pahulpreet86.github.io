---
layout: post
title: "The Update-Heavy Workload Nobody Designs For"
author: Pahulpreet Singh Kohli
categories: [Engineering, Data Engineering, Architecture, Lakehouse]
description: "90% of Notion's writes are updates, and their warehouse was built for the other 10%. Following one edited row through an insert-optimised warehouse and a CDC-to-Hudi path shows why the insert-to-update ratio should pick the engine."
image: assets/images/heroes/the-update-heavy-workload-nobody-designs-for.png
comments: false
---

> **In short:** The ratio of inserts to updates in your real workload should pick the storage engine. An insert-optimised warehouse rewrites a whole file for every updated row, and when 90% of writes are updates, as at Notion, that rewrite cost becomes the workload.

- An insert-optimised warehouse cannot change a row in place, so every update means finding the file that holds the row and rewriting all of it.
- A change-data-capture path into Hudi looks rows up through an index and appends a delta, and Notion's savings followed from that match.
- Most enterprise systems of record are update-heavy, while the analytics stacks beside them were chosen for data that arrives and stays put.
- You can measure your own update ratio in a day, and you should before you choose or renew a platform.

90% of Notion's upserts are updates, not inserts. Their warehouse was built for the other 10%. I wrote about the three generations of their pipeline in [an earlier post](/how-notion-rebuilt-its-data-lake/); here I want to stay on one row and watch what each engine does to it, because the lesson is about the row, not about Notion.

Suppose a user edits a heading three times in an hour. In the operational database that is one row, keyed by block ID, whose content column changes three times. No new row appears. Hold that picture: one key, three rewrites, final state possibly identical to the first.

## An insert-optimised engine rewrites a whole file for each update

A warehouse stores a table as immutable columnar files, each holding many rows. Appending is cheap because a new file is written and registered, and nothing existing is touched. That is the case the engine is built for, and it handles it well.

Now send it our edit. The change arrives as "the row with this block ID now has this content". The engine cannot modify a row inside an immutable file, so it must:

- find which file holds the row, which means scanning file metadata or the files themselves if nothing clusters the data by block ID;
- rewrite that file without the old version;
- write the new version.

The cost is paid for the whole file, not for the one row, and it is paid again for the second edit and the third.

Scale that to Notion's setup before 2022: 480 hourly connectors feeding Snowflake, across hundreds of terabytes. Each connector delivered its shard's change events, and because 90% of those events were updates, the warehouse spent most of its time on "find this row and rewrite it" rather than on appending. Ingestion got slow and costly, and 480 connectors were brutal to operate during re-sharding, when the mapping from shard to connector had to move underneath them.

## A path built for updates indexes the row and appends a delta

Notion's 2022 design treats the update as the common case:

- Debezium reads the operational database's change log and streams each change into Kafka as it happens.
- Apache Hudi consumes the stream and applies it on S3.
- Spark does the heavy transformation downstream.

Follow the edit again. Debezium emits three change events for the block ID. Hudi keeps an index from record key to the file group that holds it, so locating the row is a lookup rather than a scan. In Hudi's merge-on-read mode, the change is appended to a small log file beside the base file, and compaction folds the logs into a new base file later, on its own schedule. The write path handles per record what the warehouse handled badly per file, and Notion chose Hudi because it is built for exactly this.

The results Notion reported follow from that match:

- over $1M saved in the first year;
- ingestion for small tables down from days to minutes;
- ingestion for large tables down from days to hours.

Hold the workload fixed and look at where the two paths differ. Both store columnar files on cheap storage, and both end up with the heading's final content. The warehouse path locates the row by scanning and rewrites a whole file per edit; the Hudi path locates it through an index and appends a delta. For an insert-heavy workload the difference barely shows, because there is nothing to locate. For a workload that is 90% updates, the locate-and-rewrite cost is the workload.

{% include diagram.html name="update-ratio" caption="Figure 1. Match the engine to the insert-to-update ratio of the real workload, not to the default." %}

## Most systems of record are update-heavy

The same pattern shows up well beyond Notion:

- An order changes status five times before it ships.
- A CRM record is edited every time a rep makes a call.
- A ledger entry is corrected.

Most enterprise systems of record are update-heavy, and most of the analytics stacks sitting beside them were chosen on the assumption that data arrives and stays put. The architecture that wins is the one that treats your common case as the common case.

## Measure your update ratio before you choose a platform

Before you choose or renew a platform, point at your change stream for a day and count events that modify an existing key against events that create a new one. That number is your update ratio. If you do not know it, the default engine was chosen for you by whoever wrote the benchmark, and the benchmark almost certainly inserted.
