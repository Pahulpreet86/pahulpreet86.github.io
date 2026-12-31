---
layout: post
title:  "Overview of HEART Framework"
author: Pahulpreet Singh Kohli
categories: [HEART Framework, Goals, SIgnal, Metrics, UX Design, Product Management, Product Strategies, Web Analytics, Web Applications]
image: assets/images/heroes/overview-of-heart-framework.png
description: "The HEART Framework was designed by Google to focus on only a few primary user metrics and to quantify those metrics to evaluate them critically."
comments: false
---

> **In short:** The **HEART Framework** was designed by Google to focus on a few primary user metrics and then quantify those metrics so they can be evaluated critically. Its five categories tell you what to measure, and the Goals - Signals - Metrics process turns a category into a number on a dashboard.

- Web products at scale need user-centered metrics to track progress and direct product decisions.
- HEART sorts those metrics into five categories: Happiness, Engagement, Adoption, Retention and Task Success.
- Goals - Signals - Metrics turns a chosen category into a metric tracked over time.
- A metric earns its place only if it moves when the feature changes.

## Web products need user-centered metrics

As more products and services are deployed on the web, evaluating customer engagement at scale gets harder. User-centered metrics for web applications are necessary to track progress and direct product decisions.

To make each letter concrete, suppose a notes app ships a feature that lets a user share a note with a colleague. We measure that one feature.

## HEART sorts user metrics into five categories

### H - Happiness

Happiness metrics are attitudinal in nature. They relate to the subjective aspects of the user experience: user satisfaction, visual appeal, likelihood to recommend, and perceived ease of use. For sharing, we ask users who shared a note how satisfied they were.

### E - Engagement

Engagement describes how much users interact with the product or feature. Its metrics refer to frequency, intensity and depth of interaction over a period of time, generally reported as averages, ratios or percentages. For sharing: the average number of notes shared per user per week.

### A - Adoption

Adoption describes use of the product or feature by new users during a period of time. The definition of use changes with the goal: visiting the feature page, or completing a specific task. We have to decide whether opening the share dialog counts, or only a completed share.

### R - Retention

Retention describes the users of a given period who are still present in some later period, measured week to week, monthly, or over a 90 day period. Of the users who shared in week one, how many share again in week two?

### T - Task Success

Task Success describes the traditional metrics of user experience: efficiency, effectiveness and error rate. If an optimal path exists for a task, we can measure how closely users follow it. Sharing has one: open the note, tap share, pick a recipient, confirm. We count how many users take exactly that route.

## Goals - Signals - Metrics turns a category into a number

HEART gives us the categories. The three steps below take one of them to a number on a dashboard.

{% include diagram.html name="heart-flow" caption="Figure 1. A HEART category gives the goal its frame; Goals → Signals → Metrics turns it into a number." %}

### Goals

We articulate the goals of the product or feature. Every user-centered metric is attached to a goal and tracks progress towards it. This step includes:

- identifying the goals of the product or feature
- identifying what users need to accomplish
- stating what the redesign is trying to achieve
- using the HEART Framework for articulation

For our feature, users need to get a note to a colleague without leaving the app: an Engagement goal and a Task Success goal.

### Signals

We identify signals that indicate success of those goals: translate success or failure into user behaviour or attitude, and pick attitudinal or behavioural signals that are sensitive and specific to the goals. A completed share is a behavioural signal; a satisfaction rating after sharing is attitudinal. Total app opens is not specific enough.

### Metrics

We build specific metrics to track on the dashboard by translating the signals into metrics tracked over time. We make sure the metrics are:

- stable over time, using averages, ratios and percentages
- accurate, based on application or web logs
- extended beyond the standard set, so we can compare the product with competitors or with our other products

Our completed-share signal becomes the percentage of active users who complete at least one share per week, read from the logs.

## Test each metric by changing the feature

To check whether a metric earns its place, change the feature and watch it: if the share flow loses a step and the Task Success metric does not move, the metric is not measuring the goal.

### Reference
-   [Measuring the User Experience on a Large Scale: User-Centered Metrics for Web Applications - Google Research Publications](https://research.google/pubs/pub36299/)
