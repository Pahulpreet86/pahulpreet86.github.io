---
layout: post
title: "Recovering Highlights from a PDF"
author: Pahulpreet Singh Kohli
categories: [PDF, Knowledge Management, Claude, Python, Tooling]
description: "A PDF stores where you highlighted, not what. Recovering the text means mapping annotation coordinates back onto the page's text layer, and that turns out to be a weekend's work."
image: assets/images/heroes/recovering-highlights-from-a-pdf.png
comments: false
---

> **In short:** A PDF stores where you highlighted, not what, so recovering highlights means intersecting the annotation's coordinates with the page's text layer. With Claude, I turned that into a small Python plugin that exports highlights as Markdown.

- PDFs, unlike Kindle, give most people no straightforward way to export highlights, and the few tools that do are mostly paid.
- A highlight is stored as rectangles on the page, so recovering its words is a geometric problem.
- The plugin recovers those words and writes Markdown grouped by chapter, with the book's metadata and any attached comments.
- Running it locally avoids the Claude app's 100-image limit.

## PDFs make highlights hard to export

I read most of my books digitally and rely on highlighting key passages to revisit later. Kindle makes that easy: highlights are stored in a format you can access and export. With Adobe PDFs it is surprisingly hard. You can annotate a document freely, but for most people there is no straightforward way to export those highlights for further use.

When I looked for a tool, I found very few options, and most were paid products, some charging more than $75 for what is a relatively simple workflow. That gap felt like the right size for vibe coding, but before writing anything I wanted to understand how the PDF actually stores a highlight.

## A highlight is stored as coordinates, not text

Suppose you drag across one sentence on page 12 and release. Acrobat does not store the sentence. It stores an annotation whose `QuadPoints` array holds the coordinates of the highlighted region: eight numbers per rectangle, one rectangle per line the highlight spans. The text under those rectangles is not part of the annotation at all.

So the extraction problem is geometric. The page still has its text layer, and every word in that layer has its own bounding box. If we intersect the highlight's rectangles with the word boxes, the words that fall inside are the ones you highlighted. Once that step was clear, the rest of the path was straightforward.

{% include diagram.html name="pdf-highlights" caption="Figure 1. The annotation carries coordinates; the words are recovered by intersecting those coordinates with the page's text layer, then grouped by the outline." %}

## The plugin writes highlights as Markdown grouped by chapter

Using Claude, I built a small plugin that is a single Python script on PyMuPDF. It:

- walks every highlight annotation in a PDF and recovers the words under it;
- writes them out as clean Markdown, grouped under the chapter each highlight falls in, taken from the PDF's outline (its bookmarks), or by page when there is no outline;
- pulls in the book's metadata (title, author, publisher, year) and any sticky-note comment attached to a highlight, in the format I wanted for my personal knowledge workflow.

## Run it locally to avoid the 100-image limit

If you run the plugin inside the Claude app, each PDF page counts toward the chat's 100-image limit, so a long book, or several runs in one chat, can hit that wall. Because the plugin is just a Python script, you can instead run it locally against any PDF, with no page limit and no re-uploading.

## Try it or build on it

Many of the tools we wish existed can now be built in a weekend, and the barrier between noticing a problem and having a solution has never been lower. The code is at [github.com/Pahulpreet86/pdf-clips](https://github.com/Pahulpreet86/pdf-clips).
