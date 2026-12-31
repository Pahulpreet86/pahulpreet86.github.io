---
layout: post
title: "“Low Stock” Is a Product Decision, Not a Model Metric"
author: Pahulpreet Singh Kohli
categories: [Product Management, ML Systems, UX, Decision Design]
description: "One item's availability probability followed from model output to a badge and a Request button, and why the business metric moved at the badge rather than at the model."
image: assets/images/heroes/low-stock-is-a-product-decision.png
comments: false
---

> **In short:** The biggest win in the availability system I covered in [my notes on the availability system](/instacart-real-time-availability/) came from a badge, not a better model. A probability moves the business metric only when the product turns it into a choice the user can make.

- The same model score can hide an item, mislead the customer, or inform them, depending on what the storefront does with it.
- The "low stock" badge moved the metric because it let customers act on a probability that was already accurate.
- Thresholds, hiding and the Request button are product decisions about what a person can do with a number.
- Before funding the next model iteration, trace its output to the screen.

## One score of 0.3 can lead to three different outcomes

The system itself is serious ML work:

- Scores are synced in bulk into the product database.
- Items that surface in search get a lazy refresh when their score is stale.
- Each model gets its own column, so an experiment needs no schema change.
- Thresholds are tuned per segment.

All of that produces one number per item per store: the probability that the shopper who walks to the shelf will find it. Suppose a customer searches for oat milk, one result is a carton at one store, and the model scores it at 0.3. The number alone does nothing until the storefront decides what the customer sees.

- **Hide it.** The simplest decision is a single threshold: above it the carton is shown as available, below it the carton is hidden. At 0.3 the carton disappears. The customer never learns it existed, the shopper never looks for it, and the model's accuracy goes unused.
- **Show it with no signal.** The customer adds it, the shopper walks to an empty shelf, and the order arrives short. The model knew this was likely and the customer was never told.
- **Show it with what the model thinks.** This is the option that worked. Below one threshold the carton carries a "low stock" badge. Above a higher one it carries "many in stock". Next to the low-stock carton sits a "Request" button, so the customer can say "try for it, and I know you might not find it", or can pick the carton on the next shelf that says many in stock.

The first two outcomes come from the same 0.3, and the model did its job identically in each case. What differed is a product decision about what to do with a probability that is neither confidently high nor confidently low.

## The badge moved the metric by giving the customer a choice

Under the badge, the customer sees "low stock" on the carton she wanted. She can now request it with her expectations set, or switch to an item the model is confident about. Enough customers switch that orders fill with items the model expects the shopper to find, and the shopper finds them. Orders with high-in-stock items rose consistently, and that is the business metric, because an order that arrives complete is what the whole availability system exists to produce.

The model did not get better to make this happen. The probability was already in the database before the badge existed, and the lazy refresh and the per-segment thresholds had already made it accurate enough to act on. The gain came when the number became a choice the customer could make. Set the expectation before the shopper leaves and the customer's own decision does the work that a more accurate model would have been asked to do.

## The edges of the decision are product choices too

Each of these settings decides what a person is allowed to do with the number, and none of them is a model metric:

- Where the two badge thresholds sit decides how many items are labelled at all. With too many low-stock badges customers stop trusting the store; with too few the badge stops meaning anything.
- Whether a low-stock item is badged or hidden decides whether the customer or the system makes the call.
- Whether there is a Request button decides whether a low probability is a warning or a dead end.

## What to do before funding the next model

I think about this whenever a team asks for a more accurate model. Sometimes the accuracy is already there and what is missing is the moment in the UI where the number becomes a choice the user can make.

So before you fund the next model iteration, find where its output is consumed. Pull one item, one row, one prediction through to the screen and ask what the user can do differently because of it. If the answer is nothing, that is where the next win is, and it does not need a training run.
