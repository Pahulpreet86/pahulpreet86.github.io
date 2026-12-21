---
layout: post
title: "Agents Are a Retrieval Problem Wearing a Reasoning Costume"
author: Pahul Preet Singh Kohli
categories: [Engineering, LLM, RAG, AI Agents]
description: "Most agent failures I have debugged were retrieval failures. Following one agent that answers one question from the wrong chunk shows how query expansion, Chain-of-Verification and a knowledge graph each change the outcome, and when they do not."
comments: false
---

Most agent failures I have debugged were retrieval failures. The common framing defines an agent by two things: the tools it can call and its ability to plan a sequence of calls. That is fair, but in production the step that fails most often is neither. It is the agent reasoning correctly over the wrong context.

Suppose an internal support agent is asked: "What is our refund window for enterprise customers?" It has two tools, a retriever over the policy wiki and a ticket lookup. Its plan is correct: retrieve the refund policy, read the window, answer. The retriever returns the top chunk for "refund window", which is the consumer policy: 30 days. The enterprise policy exists, but the document that holds it never uses the word "enterprise". Internally those customers are "Tier-A accounts", and it says 60 days. The agent answers "30 days", with a citation, confidently. Every number here is invented; the shape of the failure is not.

## Can asking differently find the right chunk?

The first pattern is query expansion. Instead of one query, the agent generates variants, retrieves for each, and fuses the ranked lists, which is the mechanism in [RAG-Fusion](/rag-fusion-reciprocal-rank-fusion/). Suppose the variants are "refund terms for business accounts", "returns policy for large customers" and "refund period for enterprise contracts". The consumer chunk ranks first for the original query alone. The Tier-A chunk, which mentions "business" and "contracts", appears in two of the three lists. Reciprocal rank fusion rewards a document that several phrasings agree on, so the Tier-A chunk moves to the top and the agent answers 60 days.

Now change one condition. Suppose the retriever was already strong: a reranker trained on this wiki puts the Tier-A chunk first for the original query. The same three variants now pull in the consumer policy, a partner-programme refund page and a billing FAQ, each ranking well for one phrasing. The right chunk is still present, but the top of the context is blurred by three near-misses that were not there before. Expansion helps weak retrievers and hurts strong ones, because more variants add noise as readily as coverage. Use it when retrieval is weak or the vocabulary has shifted; skip it when the top result is already right.

## Can the model catch its own wrong answer?

Back to the weak retriever and the wrong chunk. The second pattern is [Chain-of-Verification](/chain-of-verification/). The agent drafts "30 days", then writes check-questions: "Which customer tier does the retrieved policy cover?" and "Is there a separate refund policy for enterprise or Tier-A accounts?" The decisive detail is that it answers those questions without re-reading its own draft. If it could see "30 days", it would tend to confirm it. Without the draft in view, the first question is answered from the chunk alone, "consumer accounts", and the second triggers a fresh retrieval for "Tier-A refund". The revised answer either reports 60 days or states that the enterprise policy was not found. It cannot copy a mistake it has not seen.

The cost is visible: extra model calls and possibly extra retrievals per answer. Verification does not improve the retriever; it limits how far a bad chunk can travel.

The third pattern changes the retrieval itself. A knowledge graph can plug into each RAG stage. At query time it rewrites "enterprise customers" to include "Tier-A accounts", because the graph records that one is the internal name for the other, so the right chunk ranks first with no expansion and no verification. At retrieval time it applies access control, so a rep who may not see negotiated exceptions never has that chunk in context.

Replay the question: the query carries the internal term, the Tier-A chunk ranks first, and the agent answers 60 days on the first pass. The model did not get smarter. The thing in front of it got better.

That is the common thread. The quality of what you put in front of the model decides the outcome more than the model does, and the graph only works because someone owns the fact that "enterprise" and "Tier-A" mean the same thing. Which brings us back to who owns the definitions.

The check is cheap. Take your last ten agent failures and, for each, look at the retrieved chunks rather than the final answer. Count how often the correct answer was absent from the context. If it usually was, you have a retrieval problem. Fix retrieval first. Then worry about planning.
