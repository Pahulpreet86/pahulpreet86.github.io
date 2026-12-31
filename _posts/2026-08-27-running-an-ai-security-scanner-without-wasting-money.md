---
layout: post
title: "Running an AI Security Scanner Without Wasting Money"
author: Pahulpreet Singh Kohli
categories: [Security, DevSecOps, AI Tooling, Codex]
description: "Notes from a weekend with OpenAI's Codex Security CLI: how to scope a scan so it finds real, reachable vulnerabilities instead of burning your cost cap on node_modules."
image: assets/images/heroes/running-an-ai-security-scanner-without-wasting-money.png
comments: false
---

> **In short:** OpenAI's Codex Security CLI found real, reachable vulnerabilities in my project, but only after I scoped the scan to my source directories. Pointed at the repository root, it spent my cost cap on dependency folders before it reached any findings.

- Scoping the scan to your source directories decides whether you get findings or an empty budget.
- A short checklist of flags and runtime versions avoids most of the setup friction.
- The cost cap, deep mode and results directory each have a limitation worth planning around.

I spent a weekend running OpenAI's Codex Security CLI against a vibe-coded project to see how useful it is in practice. It is an AI-driven tool that finds, validates and fixes security vulnerabilities in a codebase. It behaves more like a reasoning agent than a pattern matcher: before flagging a finding it tries to prove that the vulnerable path is actually reachable.

The findings were good. Getting to them cost me a couple of hours of setup friction and more money than it should have, so here is what I learned about running it well and where the sharp edges are.

## Scope decides whether you get findings or a spent budget

My first run pointed the scanner at the repository root. Discovery swept in far more than my source: `node_modules`, `.venv`, even a `.env` file. The scope ballooned from roughly 66 real files to more than 18,000, and the run burned through my cost cap before it ever reached findings.

{% include diagram.html name="codex-scope" caption="Figure 1. The same repo scanned from the root and scoped to the source directory. Only the second run produced findings before the budget ran out." %}

So the first rule is to scope the scan with explicit `--path` flags pointed at your actual source directories, and never let a scan touch a folder that contains secrets. Everything else follows from that.

## A short checklist avoids most setup friction

- Run `--dry-run` first. It validates your paths, the Python interpreter and auth resolution before you start a real, billed scan.
- Scope with `--path`, as above. This is the one that costs money if you skip it.
- Pass a real Python 3.10+ interpreter with `--python`. Do not rely on whatever `python3` happens to resolve to.
- Use Node 24.x LTS. Node 22.x worked in theory but hit a real `node:zlib` ESM import bug for me.
- Set `--max-cost` and start with `--effort medium`. The default effort is `xhigh`, which is thorough but pricey.

## Three limitations to plan around

- `--max-cost` is a soft ceiling. It is checked between steps, and in-flight requests are allowed to finish, so my $5 cap overshot to about $6.39. Treat it as a rough guardrail rather than an exact cutoff.
- Deep mode is not tunable from the CLI. `--mode deep` runs on the discovery engine's defaults, and the standalone CLI does not expose flags for its worker or stopping settings, so "deep" is a fixed gear for now.
- The results directory has to live outside the repository and outside any enclosing Git worktree. The obvious `./results` is rejected, which is sensible, but it caught me out.

## What to do before your first billed scan

Once the scan was scoped correctly, the findings were real and reachable rather than a wall of noise to triage. Most of the gotchas above cost me money or time to learn, so the check you can run before your first billed scan is simple: list the paths you are about to pass, and make sure none of them is a dependency folder or a secrets file. The tool is at [github.com/openai/codex-security](https://github.com/openai/codex-security).
