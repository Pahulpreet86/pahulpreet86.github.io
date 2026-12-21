---
layout: post
title: "Turning Short Videos into Knowledge Cards"
author: Pahul Preet Singh Kohli
categories: [Knowledge Management, Whisper, Gemini, Go, Tooling]
description: "A small Go service that takes a Reel or Short, transcribes it locally with whisper.cpp, and writes a structured knowledge card. One external call, everything else on your machine."
comments: false
---

We have quietly changed how we learn. Long video courses and detailed articles have given way to snippets; more and more, we build our knowledge from one-minute videos on Instagram and YouTube.

I had a habit of saving these by forwarding them to my own WhatsApp number, using it as a personal storage yard for anything useful. The problem was obvious in hindsight. The videos just sat there, and I learned nothing from them. So I built a system to fix it.

## From a URL to a card

Suppose you paste the link to a Reel. The service downloads just the audio, because the transcript is all that is needed downstream and there is no point paying for a full video fetch. For YouTube that is `yt-dlp` asking for the best audio stream. For Instagram there is no official route, so a headless Chromium session driven by Playwright reads the DASH manifest embedded in the page and pulls the best audio representation directly, along with the caption and uploader from the page.

`ffmpeg` re-encodes that audio to 16 kHz mono, which is what whisper.cpp wants, and whisper.cpp transcribes it locally, free and offline. The transcript, caption and links then go to one LLM call, on Gemini's free tier, that turns them into a structured knowledge card.

{% include diagram.html name="clips-pipeline" caption="Figure 1. Audio is fetched alone, transcribed on your machine, and only the final card-writing call leaves it." %}

Each card lands in a personal knowledge repo as Markdown, alongside the transcript and a JSON record of everything the run produced. From there it can feed your second brain, or you can ask an agent to use the card and generate a one-page primer on any topic you want to go deeper on. What was once a folder of forgotten videos is now a searchable library that compounds over time.

## Decisions worth knowing

Everything runs in-house except the card-writing call, and that one is swappable: a single function builds the Gemini request, so a Groq key, a local Ollama model or any OpenAI-compatible endpoint drops in without touching the rest of the pipeline.

Both download paths work for public posts only. Neither provides a login, so private or restricted content cannot be fetched. The Instagram path reads Instagram's own manifest rather than scraping a rendered download link, which makes it more resilient to page changes, but it is still an unofficial integration and can break if the manifest format changes. The YouTube path depends on `yt-dlp` staying current; a stale version fails in ways that look unrelated, so update it before chasing a different cause.

The behaviour to check is the transcript. whisper's `base.en` model is a good speed-to-accuracy balance for English short-form; if a card reads wrong, open `transcript.txt` first, and step up to `small` or `medium` before blaming the LLM. The code is at [github.com/Pahulpreet86/clips-to-card](https://github.com/Pahulpreet86/clips-to-card).
