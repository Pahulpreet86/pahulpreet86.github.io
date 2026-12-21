---
layout: post
title: "“Low Stock” Is a Product Decision, Not a Model Metric"
author: Pahul Preet Singh Kohli
categories: [Product Management, ML Systems, UX, Decision Design]
description: "One item's availability probability followed from model output to a badge and a Request button, and why the business metric moved at the badge rather than at the model."
comments: false
---

The biggest win in the availability system I covered in [my notes on the availability system](/instacart-real-time-availability/) was not a better model. It was a badge.

The system itself is serious ML work. Scores are synced in bulk into the product database, items that surface in search get a lazy refresh when their score is stale, each model gets its own column so an experiment needs no schema change, and thresholds are tuned per segment. All of that produces one number per item per store: the probability that the shopper who walks to the shelf will find it.

Follow one number. Suppose a customer searches for oat milk, one result is a carton at one store, and the model scores it at 0.3.

## What can the storefront do with 0.3?

The number alone does nothing. The storefront has to decide what the customer sees, and the simplest decision is a single threshold. Above it the carton is shown as available; below it the carton is hidden. At 0.3 the carton disappears. The customer never learns it existed, the shopper never looks for it, and the model's accuracy is spent on silence.

Now suppose the storefront shows the carton anyway with no signal. The customer adds it, the shopper walks to an empty shelf, and the order arrives short. The model knew this was likely and the customer was never told.

Both outcomes come from the same 0.3. The model did its job identically in each case. What differed is a product decision about what to do with a probability that is neither confidently high nor confidently low.

The third option is the one that worked: show the carton, and show the customer what the model thinks. Below one threshold the carton carries a "low stock" badge. Above a higher one it carries "many in stock". Next to the low-stock carton sits a "Request" button, so the customer can say "try for it, and I know you might not find it", or can pick the carton on the next shelf that says many in stock.

## Why did the badge move the business metric?

Trace the customer's behaviour under the badge. She sees "low stock" on the carton she wanted. She now has a choice she did not have before: request it with her expectations set, or switch to an item the model is confident about. Enough customers switch that orders fill with items the model expects the shopper to find, and the shopper finds them. Orders with high-in-stock items rose consistently, and that is the business metric, because an order that arrives complete is what the whole availability system exists to produce.

Notice where the gain came from. The probability was already in the database before the badge existed. The lazy refresh and the per-segment thresholds had already made it accurate enough to act on. The gain came at the moment the number became a choice the customer could make. Set the expectation before the shopper leaves and the customer's own decision does the work that a more accurate model would have been asked to do.

The decision has edges, and they are product edges too. Where the two badge thresholds sit decides how many items are labelled at all; too many low-stock badges and customers stop trusting the store, too few and the badge stops meaning anything. Whether a low-stock item is badged or hidden decides whether the customer or the system makes the call. Whether there is a Request button decides whether a low probability is a warning or a dead end. None of these are model metrics. They are choices about what a person is allowed to do with a number.

I think about this whenever a team asks for a more accurate model. Sometimes the accuracy is already there and what is missing is the moment in the UI where the number becomes a choice the user can make.

So before you fund the next model iteration, find where its output is consumed. Pull one item, one row, one prediction through to the screen and ask what the user can do differently because of it. If the answer is nothing, that is where the next win is, and it does not need a training run.
