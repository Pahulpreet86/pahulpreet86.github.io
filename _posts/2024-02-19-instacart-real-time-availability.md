---
layout: post
title: "Serving Availability Scores Without a Scoring API"
author: Pahulpreet Singh Kohli
categories: [ML Systems, Architecture, Data Engineering, Case Study]
description: "Notes on Instacart's real-time availability post: why model scores live in the product database, how a lazy refresh cut ingestion load by two-thirds, and how per-segment deltas move a threshold."
image: assets/images/heroes/instacart-real-time-availability.png
comments: false
---

> **In short:** Instacart stores item availability scores in the product database the storefront already reads, rather than calling a scoring API, and turns each score into a decision with a base threshold plus per-segment deltas.

- A real-time scoring API was too slow for search pages and could let surfaces disagree, so the score moved into the product database.
- Lazy refresh rescores only items that show up in search past an age limit, which cut ingestion load by two-thirds at the cost of one stale read.
- Each model's score gets its own column, so testing a new model is a config change rather than a schema change.
- A base threshold plus per-segment deltas turns a score into a decision, and automated delta suggestions replaced hand tuning as segments multiplied.

Instacart's engineering blog has a post on how it modernized the prediction of real-time availability for hundreds of millions of items. These are my notes on it, following one item through each piece of the design.

## The score lives in the product database, not behind an API

Suppose a customer searches for oat milk and one result is a carton at one particular store. Before the storefront shows that carton, Instacart wants a score: the probability that the shopper who walks to the shelf will find it. The pandemic moved that probability around quickly, so Instacart built a Real-Time Availability (RTA) infrastructure to keep the score current.

The simplest design is a scoring API: the storefront sends the carton and the store to a model service and waits for the number. Two constraints ruled it out:

- A search page holds many items, so one page becomes many RPCs, and the latency of those calls made a real-time scoring API impractical.
- The customer meets the same carton in search, on its product page and in the cart. If those surfaces disagree about availability, the customer stops trusting all of them.

Fast bulk fetching and a consistent score across the UI push the score out of the model service and into the product database the storefront already reads.

## Lazy refresh cut ingestion load by two-thirds

There are two ways to get the score into the database:

- **Full Sync.** The model scores every item multiple times a day and database workers periodically upsert the results. Our carton gets a fresh row on every run whether or not anyone searched for it, and so does every other item, which is why the method is accurate for all items and expensive for all of them too.
- **Lazy Score Refresh.** The carton is rescored only when it appears in a search result and its stored score is past an age limit; a background job then updates the row. Items nobody searches for keep their old score, so the work concentrates on high-demand items. Instacart reports this cut ingestion load by two-thirds.

{% include diagram.html name="instacart-rta" caption="Figure 1. Full sync rewrites every item's score on a schedule; lazy refresh updates only items that surface in search past their age limit." %}

Trace the carton under lazy refresh. A customer searches in the morning, the stored score is older than its limit, the search returns that stored score anyway, and the background job writes a new one. The next customer reads the fresh value. The first reader after the age limit sees a stale number, and in exchange writes drop by two-thirds.

## A second model is a new column and a config change

Suppose the team trains a new availability model and wants to test it against the current one. The whole framework is config-based:

- Each model's score gets its own column in the table, so the carton's row now carries two scores and no SQL join changes.
- A service-level config maps each model to its column.
- Feature flags map each experiment to a column, with control columns alongside, so an A/B test is a flag change rather than a schema change.

## Thresholds and per-segment deltas turn a score into a decision

The storefront needs a threshold: at or above it the carton is treated as available, below it the customer is warned or the item is held back. Raise the threshold and fewer items are selected but more of them are found; lower it and the reverse. Instacart needed specific operating points on that selection–found-rate curve, so it built a Deltas Framework:

- The **Threshold Resolver** sets a base threshold per model, found through experimentation.
- **Deltas Application** adjusts the base with fixed deltas computed at runtime, cumulatively, for segments. Our carton's store falls into some segments, each contributes its delta, and the sum of base and deltas is the threshold the carton is judged against.

This worked until the number of segments grew. Each segment's delta was tuned independently, and independent adjustments could not reach the global optimum. Multi-Segment Optimization replaces the hand tuning: it monitors customer interactions and suggests per-segment delta adjustments that move the system toward the optimal point on the curve. Instacart calls these Dynamic Deltas.

The reported outcomes:

- Order quality returned to pre-pandemic levels at greater scale.
- The score surfaces directly to customers as "Low stock" and "many in stock" badges plus a "Request" button, which set expectations before the shopper leaves.
- Orders containing high-in-stock items rose consistently.

## What to check in your own system

If your own model output is read on several surfaces of one page, pull the same item through each surface and see whether the number agrees. If it does not, the scores are being computed at read time, and that is the point where a stored score starts to pay for itself.
