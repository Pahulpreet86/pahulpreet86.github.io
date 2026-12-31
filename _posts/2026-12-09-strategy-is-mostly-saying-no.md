---
layout: post
title: "Strategy Is Mostly Saying No"
author: Pahulpreet Singh Kohli
categories: [Strategy, Product Management, Semantic Layer]
description: "Why the real cost of a good feature request is the definition it adds, worked through one request against a single test: does this add a meaning our system must keep consistent forever?"
image: assets/images/heroes/strategy-is-mostly-saying-no.png
comments: false
---

> **In short:** The real cost of a good feature request is the definition it adds. Before saying yes, ask whether the feature adds a meaning our system must keep consistent forever.

- Product strategy means saying no to good ideas that do not fit, and now that almost anything can be built in a weekend, "can we" no longer helps decide.
- A trial segment adds a definition the system must keep consistent forever, while a CSV export only reads definitions that already exist.
- The cost of a new definition lands on every future query, agent and report that can now get it wrong.
- So the choice is yes with an owner and a written definition, or no until someone will own it.

## Strategy means saying no to good ideas

The classic definition of strategy is choosing what not to do. Operational effectiveness, doing the same things better than the next company, is necessary and not sufficient, because whatever you do better can be copied. Positioning is what competitors cannot copy without giving something up. The product version of the same idea is blunter: product strategy means saying no. Not to bad ideas, which is easy, but to good ideas that do not fit.

The second half is where roadmap meetings go wrong, so I want to follow one good idea through the test I use.

Suppose we run an analytics product on top of a semantic layer. "Active customer" is defined once: an account with a paid order in the current billing period. Every dashboard, every saved query and the AI assistant that answers questions over the data read that one definition, so when sales and finance disagree about the active count, we can point at the definition and settle it.

A large account asks for a trial segment. Their sales team wants to see trial accounts separately from paying ones so they can watch conversions. The request is good. The need is real, the customer matters, and in a weekend we can add a trial flag and a filter. Almost everything is buildable in a weekend now, which is why "can we" has stopped being a useful question. The constraint has moved to "should we, and what does it cost us to maintain the meaning of what we already have".

## A trial segment adds a definition; an export does not

The test is one question: does this feature add a new definition our system has to keep consistent forever?

The trial segment does. "Trial" needs a start, an end, and a rule for the account that converts mid-period. Is that account a trial customer or an active customer for the period in which it converted?

- If both, the two segments no longer add up to the customer total, and the first dashboard that sums them is wrong.
- If one, we have to choose, write the choice down and make every surface honour it.

The flag is a weekend. The meaning is permanent.

Compare a second request from the same account: export any dashboard to CSV. It is also good and also a weekend, but it adds nothing to the semantic layer, because the export reads definitions that already exist. We can say yes to this one without thinking very hard, since nothing downstream can drift because of it.

## The cost lands on every future reader of the data

The cost of the trial segment is not the build. It is every future query, agent and report that now has one more thing to get wrong:

- A new analyst writes a query that forgets to exclude trials and reports an inflated active count.
- The assistant is asked "how many customers do we have" and has to decide, silently, whether trials count.
- A finance report built next year on a column that was added in a hurry inherits a definition nobody owns.

Each of these is a small error, the kind the semantic layer existed to prevent.

## The answer is yes with an owner, or no for now

So the choice is not yes or no to trials. It is yes with an owner, a written definition, a version history and a decision on the convert-mid-period case, or no until someone is willing to own that. Said that way, the account's sales team may prefer a saved filter on an existing field, which gives them most of what they wanted and gives us nothing new to keep consistent.

Operational effectiveness would have shipped the flag on Monday. Strategy asks what we would be unable to stop maintaining afterwards.

## What to do before your next roadmap review

Take each item on the list and mark whether it adds a definition the system must keep consistent forever or only reads definitions that already exist. Items in the first column need an owner before they need an engineer. If that column is short, you are saying no often enough. If it is long, the semantic layer is about to pay for your yeses.
