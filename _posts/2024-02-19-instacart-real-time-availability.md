---
layout: post
title: "Serving Availability Scores Without a Scoring API"
author: Pahul Preet Singh Kohli
categories: [ML Systems, Architecture, Data Engineering, Case Study]
description: "Notes on Instacart's real-time availability post: why model scores live in the product database, how a lazy refresh cut ingestion load by two-thirds, and how per-segment deltas move a threshold."
comments: false
---

Instacart's engineering blog has a post on how it modernized the prediction of real-time availability for hundreds of millions of items. These are my notes on it, following one item through each piece of the design.

Suppose a customer searches for oat milk and one result is a carton at one particular store. Before the storefront shows that carton, Instacart wants a score: the probability that the shopper who walks to the shelf will find it. The pandemic moved that probability around quickly, so Instacart built a Real-Time Availability (RTA) infrastructure to keep the score current.

The simplest design is a scoring API. The storefront sends the carton and the store to a model service and waits for the number. But a search page holds many items, so one page becomes many RPCs, and the latency of those calls made a real-time scoring API impractical. There is a second constraint. The customer meets the same carton in search, on its product page and in the cart, and if those surfaces disagree about availability, the customer stops trusting all of them. So Instacart needed fast bulk fetching and a consistent score across the UI, which pushes the score out of the model service and into the product database the storefront already reads.

## How does the score get into the database?

Two ways. With Full Sync, the model scores every item multiple times a day and database workers periodically upsert the results. Our carton gets a fresh row on every run whether or not anyone searched for it, and so does every other item, which is why the method is accurate for all items and why it is expensive for all of them too. With Lazy Score Refresh, the carton is rescored only when it appears in a search result and its stored score is past an age limit; a background job then updates the row. Items nobody searches for keep their old score, so the work concentrates on high-demand items. Instacart reports this cut ingestion load by two-thirds.

{% include diagram.html name="instacart-rta" caption="Figure 1. Full sync rewrites every item's score on a schedule; lazy refresh updates only items that surface in search past their age limit." %}

Trace the carton under lazy refresh. A customer searches in the morning, the stored score is older than its limit, the search returns that stored score anyway, and the background job writes a new one. The next customer reads the fresh value. The cost is that the first reader after the age limit sees a stale number; the gain is the two-thirds reduction in writes.

## Where does a second model go?

Suppose the team trains a new availability model and wants to test it against the current one. Each model's score gets its own column in the table, so the carton's row now carries two scores and no SQL join changes. A service-level config maps each model to its column. Feature flags map each experiment to a column, with control columns alongside, so an A/B test is a flag change rather than a schema change. The whole framework is config-based.

## How does a score become a decision?

A score is not a decision. The storefront needs a threshold: at or above it the carton is treated as available, below it the customer is warned or the item is held back. Raise the threshold and fewer items are selected but more of them are found; lower it and the reverse. Instacart needed specific operating points on that selection–found-rate curve, so it built a Deltas Framework.

The Threshold Resolver sets a base threshold per model, found through experimentation. Deltas Application then adjusts the base with fixed deltas computed at runtime, cumulatively, for segments. Our carton's store falls into some segments, each contributes its delta, and the sum of base and deltas is the threshold the carton is judged against.

This worked until the number of segments grew. Each segment's delta was tuned independently, and independent adjustments could not reach the global optimum. Multi-Segment Optimization replaces the hand tuning: it monitors customer interactions and suggests per-segment delta adjustments that move the system toward the optimal point on the curve. Instacart calls these Dynamic Deltas.

The reported outcome is that order quality returned to pre-pandemic levels at greater scale. The score also surfaces directly to customers as "Low stock" and "many in stock" badges plus a "Request" button, which set expectations before the shopper leaves, and orders containing high-in-stock items rose consistently.

If your own model output is read on several surfaces of one page, the check is simple: pull the same item through each surface and see whether the number agrees. If it does not, the scores are being computed at read time, and that is the point where a stored score starts to pay for itself.
