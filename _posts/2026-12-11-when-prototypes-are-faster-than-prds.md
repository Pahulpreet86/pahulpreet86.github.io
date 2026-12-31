---
layout: post
title: "When Prototypes Are Faster Than PRDs"
author: Pahulpreet Singh Kohli
categories: [Product Management, AI, Engineering Culture]
description: "One feature idea followed from a customer call through five working prototypes to the PRD written afterwards, and what a product person still does when building is nearly free."
image: assets/images/heroes/when-prototypes-are-faster-than-prds.png
comments: false
---

> **In short:** A working prototype is now often cheaper than the PRD describing it, so build first and write the PRD afterwards as the record of what survived. The product person's job moves to speed, deciding which prototypes to kill, and taste.

- Cheap building breaks the old loop of de-risking with documents and interviews before anyone writes code.
- Five prototypes shown to the customer in the time a PRD would take settled what the document could only have guessed.
- The product person still supplies speed, the judgment to kill the wrong prototypes, and the taste to see what nobody asked for.
- The PRD still exists, but it comes after the prototypes and is shorter and better tested.

## Cheap building breaks the document-first loop

The PRD took a week. The prototype took an afternoon. Which one should we have written first?

Lean startup practice assumed building was expensive, so you de-risked with documents and interviews before anyone wrote code. That assumption is gone. A working prototype is now often cheaper than the document describing it, so I want to follow one idea through what that changes.

Suppose a customer says on a call that she spends Monday morning reconciling two dashboards. Both show revenue. The numbers differ, and before she can answer her VP she has to work out why. The idea that falls out of the call is obvious: help her explain the difference.

The old loop would start a PRD: a week of writing a problem statement, user stories, candidate solutions, open questions and a request for design time, then interviews with more customers to confirm the problem. By the time engineering sees the document, the idea has been de-risked on paper and nothing has been built.

## Five prototypes settled what the PRD would have guessed

Now suppose that on the afternoon after the call, with an AI coding tool and the product's existing data model, we build the first version instead: two dashboards side by side with the differing filters highlighted. It works by evening, against real data.

It is also not very useful, which we only learn by showing it to her. She already knows the filters differ. She wants to know which one is right. So we keep building:

- the second prototype asks a model to write a plain-English explanation of the gap;
- the third traces each number back through the semantic layer and shows the exact definition each dashboard used;
- the fourth is a scheduled alert that fires when the two diverge;
- the fifth is a button that switches the stray dashboard to the governed definition.

That is five prototypes in the time the PRD would have taken, each one real enough to put in front of a customer. Three of them die quickly:

- The side-by-side died first.
- The alert dies because she does not want to know about a gap on Thursday; she wants it gone before Monday.
- The generated explanation dies for a more interesting reason: it is fluent and occasionally wrong, and a confident wrong explanation of a revenue gap is worse than none.

The trace survives because she can check it herself. The button survives because it ends the Monday morning.

## The product person supplies speed, judgment and taste

Three things still matter in this loop, maybe more than before.

- Speed. We shipped the fifth prototype while the old process would still be debating the first. Each prototype was an interview with a working thing in the middle of it, and the customer's reaction to a thing is sharper than her answer to a question.
- Handling uncertainty. Five prototypes are only useful if you know which to kill. Killing the explanation prototype required noticing that fluency was hiding errors, and that the trust cost of one wrong answer outweighed the convenience of many right ones. Nothing in the loop makes that call for you.
- Taste. Nobody asked for the button. It came from watching the trace and realising that showing the gap was half the job and closing it was the other half. A fast loop produces options, but someone still has to judge which one is worth keeping.

For engineers this is good news. The gap between "I have an idea" and "I can show you" has collapsed, and the people who can carry an idea from the customer conversation to a working thing in one sitting are the ones shaping the product.

## The PRD comes after the prototypes

The PRD is not dead. It comes after the prototype now, as the record of what survived:

- the problem as the customer described it;
- the five things we tried, and why three died;
- what the two that lived need in order to ship, including the access controls and definition ownership that a prototype can skip and a product cannot.

It is shorter than the one we would have written first, and every line in it has been tested against a person.

## What to do next

The next time an idea comes out of a customer call, ask whether you can show it to that customer by the end of the day. If you can, write the document after you know what it should say.
