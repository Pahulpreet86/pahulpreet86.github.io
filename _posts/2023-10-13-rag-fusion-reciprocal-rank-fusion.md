---
layout: post
title: "Why One Query Is Not Enough for RAG"
author: Pahulpreet Singh Kohli
categories: [LLM, RAG, Information Retrieval, Search]
description: "RAG-Fusion rewrites a user's question into several queries, retrieves for each, and merges the ranked lists with reciprocal rank fusion. A tiny worked example shows why a consistently good document beats a one-off top hit."
image: assets/images/heroes/rag-fusion-reciprocal-rank-fusion.png
comments: false
---

> **In short:** RAG-Fusion asks the retriever the user's question several ways and merges the results with reciprocal rank fusion, which favours a document that many phrasings agree on over one that a single phrasing puts on top. That recovers context a single query loses, at the cost of extra model and retrieval calls.

- A single query loses whatever nuance the user left out of their one phrasing.
- RAG-Fusion generates several variants of the question and retrieves for each one separately.
- Reciprocal rank fusion rewards a document that appears in many lists far more than one that tops a single list.
- The extra cost is one model call and a few more retrievals, and you can test whether it pays off on your own logs.

## A single query loses what the user did not type

A plain RAG pipeline takes the user's question, embeds it, retrieves the nearest documents and hands them to the model. Adrian Raudaschl's Towards Data Science article "Forget RAG, the Future is RAG-Fusion" points at the weak link: the question is mapped linearly to an answer, so whatever nuance or context the user left out of their one phrasing is lost before retrieval even starts.

Suppose a user asks, "How do I keep my sourdough starter alive while I travel for two weeks?" The retriever sees one string. If the best document in the corpus talks about "drying a starter for long-term storage" and never uses the words "travel" or "alive", a single query can miss it entirely.

## RAG-Fusion asks the question several ways

RAG-Fusion inserts one step before retrieval:

- the model generates several variations of the user's query;
- each variation is sent to the retriever separately;
- the resulting ranked lists are merged into one order with Reciprocal Rank Fusion (RRF).

The variations recover context the user implied but did not type. Because each one is a fresh phrasing, the set tends to auto-correct a clumsy original and occasionally surfaces a document nobody would have searched for directly.

{% include diagram.html name="rag-fusion" caption="Figure 1. One question becomes several queries; each retrieves its own ranked list; reciprocal rank fusion merges them into one order." %}

For our sourdough question, suppose the model produces three variants: "store sourdough starter in the fridge for two weeks", "dry a sourdough starter for storage", and "revive a neglected sourdough starter". Suppose the corpus has five documents, d1 to d5, and each retrieval returns its top three. All of these lists and numbers are illustrative.

| Document | Rank in list 1 | Rank in list 2 | Rank in list 3 |
| --- | --- | --- | --- |
| d1 | 1 | – | 3 |
| d2 | 2 | 2 | 2 |
| d3 | – | 1 | – |
| d4 | 3 | – | 1 |
| d5 | – | 3 | – |

## Reciprocal rank fusion rewards agreement over a single top hit

RRF gives each document a score that sums, over every list it appears in, 1 divided by (k plus its rank in that list). The common choice is k = 60. Nothing is added for a list the document is absent from.

- d2 sits at rank 2 in all three lists: 1/62 + 1/62 + 1/62 ≈ 0.0484.
- d1 is first in list 1 and third in list 3: 1/61 + 1/63 ≈ 0.0323.
- d3 is first in list 2 and nowhere else: 1/61 ≈ 0.0164.

d4 ties with d1 at about 0.0323 and d5 trails at about 0.0159. So the fused order starts d2, then d1 and d4, then d3, then d5.

d2 wins without ever being first. With k = 60 the difference between rank 1 and rank 3 is 1/61 versus 1/63, roughly 0.0005. The difference between appearing in a list and not appearing is a whole term, roughly 0.016. The large k flattens the gap between ranks within a list, so RRF rewards a document that several phrasings agree on far more than one that a single phrasing happens to put on top. d3 was the best match for the "drying" variant alone; d2 was a good match for all three ways of asking, which is the stronger signal about what the user meant.

Had we run plain RAG with the original question, list 1 is the closest stand-in, and d1 would have gone to the model first. RAG-Fusion hands over d2 instead, with d1 and d4 close behind, so the model's context now covers refrigeration, drying and revival rather than one of them.

## The extra cost is worth testing on your own queries

The cost is visible in the same trace: one extra model call to produce the variants, and three retrievals instead of one. Whether that is worth it depends on how often your users' first phrasing misses the document they need. The check is cheap:

- take ten real questions from your logs;
- retrieve with the original query and with three variants fused by RRF;
- count how often the top document changes.

If it rarely does, your queries are already precise enough; if it changes often, you have been answering a narrower question than the user asked.
