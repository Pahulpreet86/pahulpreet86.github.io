---
layout: post
title: "Asking the Model to Check Its Own Answer"
author: Pahulpreet Singh Kohli
categories: [LLM, Hallucination, Prompting, AI]
description: "Chain of Verification has the model draft an answer, write questions that would test it, answer those questions without seeing the draft, and then rewrite. One invented example shows where the hallucination gets caught."
image: assets/images/heroes/chain-of-verification.png
comments: false
---

> **In short:** Chain of Verification (CoVe) lets a model catch some of its own hallucinations by checking each claim with a separate question it answers without seeing its draft. It fixes errors caused by how a question was framed, not gaps in what the model knows.

- CoVe checks a draft in four steps and adds no external search.
- Turning a list answer into one question per claim stops a wrong name hiding inside a correct sentence.
- The verification questions must be answered without the draft in context, or the model copies its own mistake.
- The gain comes from reframing the question, so CoVe cannot fix a fact the model gets wrong even when asked directly.

## CoVe checks a draft in four steps without external search

A language model asked about something rare in its training data will often produce a confident, plausible and wrong answer. The fact appeared too few times for the model to have learned it, so it fills the gap with something that sounds right. This is hallucination, and it is worst exactly where you most need a lookup: lesser-known people, small places, niche events.

Dhuliawala et al. propose a way to make the model catch some of these itself in [Chain-of-Verification Reduces Hallucination in Large Language Models](https://arxiv.org/abs/2309.11495). The method, CoVe, adds no external search. It reorganises how the model uses its own reasoning across four steps:

- produce a draft response;
- generate verification questions that would check it;
- answer those questions;
- produce a revised response.

The order matters less than one detail about what the model is allowed to see in step three.

{% include diagram.html name="chain-of-verification" caption="Figure 1. The draft is checked by questions the model answers without seeing the draft, then rewritten." %}

## One question per claim exposes the wrong name

Suppose we ask, "Which politicians were born in Larkhollow?" Larkhollow is an invented small town, and every name below is invented too; the point is the shape of the failure, not the facts.

The draft comes back: "Politicians born in Larkhollow include Mira Vance, Tomas Reyes and Harriet Lowe." A list like this is the classic hallucination surface. The model knows the shape of the answer, several names in a sentence, and a small town is precisely the kind of fact it has seen too rarely to get right. Suppose Tomas Reyes was actually born somewhere else, and the model associated him with Larkhollow because he represented the district.

Step two turns the draft into questions. For a list of names, the natural ones are:

- "Where was Mira Vance born?"
- "Where was Tomas Reyes born?"
- "Where was Harriet Lowe born?"

Each question isolates one claim, so a wrong name cannot hide inside an otherwise correct sentence.

## The model must answer without seeing its draft

Step three is where CoVe differs from simply asking the model to double-check. The verification questions are answered without the draft in context. The model receives "Where was Tomas Reyes born?" on its own, not "You said Tomas Reyes was born in Larkhollow; where was he born?"

A model conditioned on its own draft tends to agree with it. If the draft sits in the prompt, the easiest continuation to "Where was Tomas Reyes born?" is "Larkhollow", because that token sequence is already present and already asserted. The model copies its own mistake and calls it verification.

Remove the draft, and the question becomes a fresh retrieval from the model's knowledge. Asked in isolation, the model answers "Mira Vance was born in Larkhollow", "Tomas Reyes was born in Eastmere" and "Harriet Lowe was born in Larkhollow". The second answer disagrees with the draft, and nothing in the context pushed it to.

Step four gives the model the draft, the questions and the independent answers together, and asks for a revised response: "Politicians born in Larkhollow include Mira Vance and Harriet Lowe." The paper reports that the revised response improves significantly over the original.

## CoVe fixes framing errors, not missing knowledge

The model did not gain any new knowledge; the correct birthplace for Tomas Reyes was available to it from the start. What changed is that the open-ended question "who was born here" invited a plausible list, while the pointed question "where was this person born" has a single answer the model happened to know. CoVe converts the first kind of question into several of the second, and the attention control keeps the second kind honest.

The method still fails when the model is wrong about the isolated fact too. If it believed Tomas Reyes was born in Larkhollow even when asked directly, the verification would confirm the error and the revision would keep it. CoVe removes hallucinations that come from the framing of the question, not from the absence of knowledge.

## What to do next

To check this behaviour in your own pipeline:

- take a response the model produced and write one verification question per claim;
- send each question in a fresh prompt without the original answer;
- count how many come back different.

Those are the claims you were about to ship on the strength of a confident sentence, and they are the ones this method would have caught.
