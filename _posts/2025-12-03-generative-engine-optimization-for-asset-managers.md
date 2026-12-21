---
layout: post
title: "When Investors Ask an AI Instead of Google"
author: Pahul Preet Singh Kohli
categories: [Strategy, Asset Management, AI Search, GEO]
description: "What happens to a fund page when an investor asks ChatGPT or Gemini to compare two funds instead of searching for them, and how asset managers can reorganise content so generative engines can read and cite it."
comments: false
---

Suppose an investor types this into ChatGPT or Gemini: "Compare Fund A and Fund B on fees, five-year performance and ESG." Until recently the same person would have typed a few keywords into Google, clicked through to both fund pages and done the comparison themselves. Now the assistant does the comparison and hands back a paragraph. In my experience, nearly half of investor queries like this one now end in an AI-generated answer rather than a visit to a website. That is the shift I am seeing, and it changes what a fund page is for: less traffic arrives through search, and visibility depends on whether an AI can understand and cite what you publish.

## What the engine can and cannot read

Follow the assistant as it tries to answer. It needs the expense ratio, the trailing returns and the ESG figures for both funds. For Fund A it lands on a page where those numbers sit in plain text under clear headings, with a dated performance table and a short Q&A on the strategy. The engine can read every figure, knows which date each belongs to, and can quote the page as its source.

For Fund B the page looks fine to a human. The fees sit behind a "Fees and charges" tab that only renders after a script runs. The performance table lives inside a factsheet PDF. The ESG section is a marketing paragraph with no numbers in it. The engine never sees the tab content, cannot pull the table out of the PDF, and finds nothing to cite on ESG. So the answer sets Fund A's figures against whatever the engine found about Fund B somewhere else, or it leaves Fund B out of the comparison altogether.

This happens because generative engines do not rank the way a search crawler does. They do not rely on keywords or backlinks. They prioritise structured, factual, machine-readable information, because they have to interpret it cleanly, summarise it accurately and trust it for investment-relevant detail. A page they cannot parse is a page they cannot cite, so fund data buried in tabs, PDFs or marketing pages might as well not exist for this reader.

{% include diagram.html name="geo-flow" caption="Figure 1. The same fund page read by a search crawler and by a generative engine. Content hidden behind tabs, scripts or PDFs never reaches the answer." %}

## Reorganising, not rewriting

The firms that are adapting describe the work as a move from SEO to Generative Engine Optimization (GEO). The changes are structural rather than editorial:

- Dedicated fund pages with clearly structured data, one fund per page.
- No content locked behind toggles or scripts. If the fee matters, it renders in the page.
- Q&A formats, clear headlines and precise data points, so an answer can be lifted without interpretation.
- Machine-readable, regularly updated data feeds alongside the pages.
- Automated schema validation and content QA, so a broken field is caught before an engine reads it.
- Compliance maintained throughout, because this is a reorganisation of approved content, not a rewrite of it.

Replay the investor's question after Fund B's page has been through this list. The fee now sits in plain text, the performance table is on the page with its as-of date, and the ESG section carries figures instead of adjectives. The engine reads both pages the same way, and the comparison it produces cites both.

The advantage compounds. Early adopters of GEO are becoming the sources engines cite whenever an investor asks about fund comparisons, performance, risk or ESG metrics. Being that source raises your visibility inside AI-generated recommendations, and it is a hard position to displace once generative engines become the main gateway for investor research.

The check you can run today takes a few minutes. Ask ChatGPT or Gemini to compare one of your funds with a competitor's, and look at which pages it cites and which numbers it gets wrong or leaves out. Then open your own fund page and find where each missing number lives. If it is behind a tab, inside a PDF or absent from the page, you have found the first thing to move.
