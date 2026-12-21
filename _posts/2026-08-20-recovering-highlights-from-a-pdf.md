---
layout: post
title: "Recovering Highlights from a PDF"
author: Pahul Preet Singh Kohli
categories: [PDF, Knowledge Management, Claude, Python, Tooling]
description: "A PDF stores where you highlighted, not what. Recovering the text means mapping annotation coordinates back onto the page's text layer, and that turns out to be a weekend's work."
comments: false
---

I read most of my books digitally and rely on highlighting key passages to revisit later. Kindle makes that easy: highlights are stored in a format you can access and export. With Adobe PDFs it is surprisingly hard. You can annotate a document freely, but for most people there is no straightforward way to export those highlights for further use.

When I looked for a tool, I found very few options, and most were paid products, some charging more than $75 for what is a relatively simple workflow. That gap felt like the right size for vibe coding, but before writing anything I wanted to understand how the PDF actually stores a highlight.

## Where the highlight lives

Suppose you drag across one sentence on page 12 and release. Acrobat does not store the sentence. It stores an annotation whose `QuadPoints` array holds the coordinates of the highlighted region: eight numbers per rectangle, one rectangle per line the highlight spans. The text under those rectangles is not part of the annotation at all.

So the extraction problem is geometric. The page still has its text layer, and every word in that layer has its own bounding box. If we intersect the highlight's rectangles with the word boxes, the words that fall inside are the ones you highlighted. Once that step was clear, the rest of the path was straightforward.

{% include diagram.html name="pdf-highlights" caption="Figure 1. The annotation carries coordinates; the words are recovered by intersecting those coordinates with the page's text layer, then grouped by the outline." %}

## What the plugin does

Using Claude, I built a small plugin that walks every highlight annotation in a PDF, recovers the words under it, and writes them out as clean Markdown grouped under the chapter each highlight falls in. The chapter comes from the PDF's outline (its bookmarks); when there is no outline, highlights fall back to grouping by page. I extended it to pull in the book's metadata (title, author, publisher, year) and any sticky-note comment attached to a highlight, in the format I wanted for my personal knowledge workflow. Underneath, it is a single Python script on PyMuPDF.

One limitation worth knowing. If you run the plugin inside the Claude app, each PDF page counts toward the chat's 100-image limit, so a long book, or several runs in one chat, can hit that wall. The fix is simple: because the plugin is just a Python script, you can run it locally against any PDF and skip the limit entirely. No page ceiling, no re-uploading.

The broader reminder is that many of the tools we wish existed can now be built in a weekend. The barrier between noticing a problem and having a solution has never been lower. If you want to try it or build on it, the code is at [github.com/Pahulpreet86/pdf-clips](https://github.com/Pahulpreet86/pdf-clips).
