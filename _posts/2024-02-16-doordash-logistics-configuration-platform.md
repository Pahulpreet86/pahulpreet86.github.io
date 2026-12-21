---
layout: post
title: "When Configuration Outgrows Git"
author: Pahul Preet Singh Kohli
categories: [Platform Engineering, Architecture, Configuration, Case Study]
description: "Notes on DoorDash's logistics configuration post: what a one-line change costs when the config is a megabyte JSON file in GitHub, and what changes when it becomes a versioned row in CockroachDB."
comments: false
---

DoorDash's engineering blog describes its shift to CockroachDB for a self-service logistics configuration platform. These are my notes on it, following one preference change through the old flow and the new one.

Suppose an operations team wants to raise the tip-adjustment window for 3,000 stores in one state. That is a preference the logistics systems read when they assign Dashers, compute payments and estimate times, and DoorDash's logistics teams adjust many preferences like it.

## What did the change cost in GitHub?

The preferences lived in GitHub as JSON and CSV files, some over a megabyte, with no standardisation between them. Our change touches one field, but 3,000 stores share it, so the pull request edits 3,000 lines in a file nobody can read end to end. The reviewer sees a wall of near-identical lines and has to trust that none of them hides a typo. DoorDash describes these PRs as huge, hard to review and risky, and the risk scales with exactly the kind of bulk edit that configuration is supposed to make easy.

Now suppose the window is not an existing preference but a new one. Then the file edit is the small part. The new field has to be added to the DAC table, the consumer, the merchant service, the delivery service and the upstream clients, and that took a week.

There was a third problem, in how the change reached a delivery. Delivery assignment constraints, or DACs, were created when a delivery started, so a delivery already in flight when our PR merged kept the old window. DACs were preset at the business or entity level and updated through the order service, and nothing tracked clearly where a given value had come from.

## What does the same change look like on the platform?

The new platform stores configuration in CockroachDB as the single source of truth, with auditing. Our request to raise the window becomes a new version in the database, in an in-review state. Stakeholders approve or reject it there, and validation against predefined criteria can auto-approve or auto-reject it, so a value outside the allowed range never waits for a human to notice. Because the configuration is JSON at its base with a flexible schema, the platform can adopt and validate arbitrary configurations at any entity level, from a single store up to a state, so our 3,000-store change can be expressed at the level it actually applies to instead of 3,000 lines.

{% include diagram.html name="doordash-config" caption="Figure 1. From one-line edits in megabyte files to versioned, validated, auto-reverting configuration rows." %}

Two consequences follow. Engineers set up experiment configurations in the same JSON, so a trial of the wider window on a subset of stores does not need its own code path. Temporary configurations auto-revert, so if the wider window is meant for one weekend, nobody has to remember to open the second PR that undoes it. Businesses can also set preferences for specific time windows directly.

The read side had to hold up too, because the assignment path now consults the platform instead of a file baked into a deploy. DoorDash reports 500 requests per second with p99 latency under 10 ms for non-batch calls and 40 ms for batch calls. The architecture also removed unnecessary assignment components, which is what you would expect once DACs stop being a copy of configuration that drifts from its source.

Replay the change. In the old flow, 3,000 lines, a nervous reviewer, a week if the field is new, and in-flight deliveries that never see it. In the new flow, one versioned row at the state level, validation that can reject it on its own, an audit trail of who approved it, and a revert that happens by itself.

The behaviour to check in your own systems is the revert. Pick a temporary configuration change from the last quarter and find the commit that undid it. If you cannot find one, or it landed weeks late, the configuration has already outgrown the file it lives in.
