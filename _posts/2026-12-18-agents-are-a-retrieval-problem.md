---
layout: post
title: "Agents Are a Retrieval Problem Wearing a Reasoning Costume"
author: Pahulpreet Singh Kohli
categories: [Engineering, LLM, RAG, AI Agents]
description: "Most agent failures I have debugged were retrieval failures. Following one agent that answers one question from the wrong chunk shows how query expansion, Chain-of-Verification and a knowledge graph each change the outcome, and when they do not."
image: assets/images/heroes/agents-are-a-retrieval-problem.png
comments: false
---

> **In short:** Most agent failures I have debugged were retrieval failures: the agent reasoned correctly over the wrong context. The quality of what you put in front of the model decides the outcome more than the model does, so fix retrieval before you worry about planning.

- In the typical failure the plan is right, the retriever returns the wrong chunk, and the agent answers wrongly with a citation.
- Query expansion finds the right chunk when retrieval is weak, but it adds noise when retrieval is already strong.
- Chain-of-Verification stops the agent from repeating a wrong answer, at the cost of extra calls, without improving the retriever.
- A knowledge graph fixes retrieval itself, and it works only because someone owns the definitions it encodes.
- Your last ten agent failures will tell you whether you have a retrieval problem.

## The plan was right and the context was wrong

The common framing defines an agent by two things: the tools it can call and its ability to plan a sequence of calls. That is fair, but in production the step that fails most often is neither: the agent reasons correctly over the wrong context.

Suppose an internal support agent is asked: "What is our refund window for enterprise customers?" It has two tools, a retriever over the policy wiki and a ticket lookup. Its plan is correct: retrieve the refund policy, read the window, answer.

- The retriever returns the top chunk for "refund window", which is the consumer policy: 30 days.
- The enterprise policy exists, but the document that holds it never uses the word "enterprise". Internally those customers are "Tier-A accounts", and it says 60 days.
- The agent answers "30 days", with a citation, confidently.

Every number here is invented; the shape of the failure is not.

## Query expansion helps weak retrievers and hurts strong ones

The first pattern is query expansion. Instead of one query, the agent generates variants, retrieves for each, and fuses the ranked lists, which is the mechanism in [RAG-Fusion](/rag-fusion-reciprocal-rank-fusion/). Suppose the variants are "refund terms for business accounts", "returns policy for large customers" and "refund period for enterprise contracts". The consumer chunk ranks first for the original query alone. The Tier-A chunk, which mentions "business" and "contracts", appears in two of the three lists. Reciprocal rank fusion rewards a document that several phrasings agree on, so the Tier-A chunk moves to the top and the agent answers 60 days.

Now change one condition. Suppose the retriever was already strong: a reranker trained on this wiki puts the Tier-A chunk first for the original query. The same three variants now pull in the consumer policy, a partner-programme refund page and a billing FAQ, each ranking well for one phrasing. The right chunk is still present, but the top of the context is blurred by three near-misses that were not there before. More variants add noise as readily as coverage, so:

- use expansion when retrieval is weak or the vocabulary has shifted;
- skip it when the top result is already right.

## Verification stops a repeated mistake but does not fix the retriever

Back to the weak retriever and the wrong chunk. The second pattern is [Chain-of-Verification](/chain-of-verification/). The agent drafts "30 days", then writes check-questions: "Which customer tier does the retrieved policy cover?" and "Is there a separate refund policy for enterprise or Tier-A accounts?" It answers those questions without re-reading its own draft. If it could see "30 days", it would tend to confirm it.

Without the draft in view, the first question is answered from the chunk alone, "consumer accounts", and the second triggers a fresh retrieval for "Tier-A refund". The revised answer either reports 60 days or states that the enterprise policy was not found. It cannot copy a mistake it has not seen.

The cost is visible: extra model calls and possibly extra retrievals per answer. Verification does not improve the retriever; it limits how far a bad chunk can travel.

## A knowledge graph fixes retrieval when someone owns the definitions

The third pattern changes the retrieval itself. A knowledge graph can plug into each RAG stage:

- At query time it rewrites "enterprise customers" to include "Tier-A accounts", because the graph records that one is the internal name for the other, so the right chunk ranks first with no expansion and no verification.
- At retrieval time it applies access control, so a rep who may not see negotiated exceptions never has that chunk in context.

Replay the question: the query carries the internal term, the Tier-A chunk ranks first, and the agent answers 60 days on the first pass. The model is the same; what it was given got better.

Across all three patterns, the quality of what you put in front of the model decides the outcome more than the model does, and the graph only works because someone owns the fact that "enterprise" and "Tier-A" mean the same thing. Which brings us back to who owns the definitions.

## Check whether the right answer was in the context

The check is cheap:

- Take your last ten agent failures and, for each, look at the retrieved chunks rather than the final answer.
- Count how often the correct answer was absent from the context.
- If it usually was, you have a retrieval problem, and you should fix retrieval before you worry about planning.
