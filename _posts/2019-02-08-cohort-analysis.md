---
layout: post
title:  "Cohort Analysis in Python"
author: Pahulpreet Singh Kohli
categories: [Data Analytics, Cohort, Python] 
image: assets/images/heroes/cohort-analysis.png
description: "Cohort Analysis is done by companies to get a better understanding of the behaviour of customers or users. Cohort refers to a group of people in a study that share some common characteristics such as the same date, week, month or year of acquisition by the company."
comments: false
---
> **In short:** Cohort analysis groups customers by when the company acquired them and follows each group over time, so you can see whether, say, January's customers keep buying and what they are worth.

- A monthly sales total hides whether newly acquired customers stay, so we group them into cohorts by acquisition date.
- The retention rate shows how many of a cohort are still buying after each period.
- Customer lifetime value (LTV) shows the net profit a cohort's customers have generated.
- A cohort grid puts both measures on one chart, so you can follow one cohort or compare cohorts at the same age.

## Sales totals hide whether new customers stay

Suppose a retail store wants to know whether the customers it acquired in January are still buying months later. A monthly sales total mixes them with everyone else. We need to group customers by when the company acquired them and follow each group forward.

Such a group is a cohort: people in a study who share a common characteristic, such as the same date, week, month or year of acquisition by the company. Cohort analysis follows each cohort over time so a company can better understand how its customers or users behave.

## Retention rate shows how many keep buying

Take the January cohort, every customer whose first purchase fell in January. In February we count how many bought again, then in March, and so on. The share still buying after a given period is the customer retention rate: the company's or product's ability to retain its customers over a specified period. Retention begins with the organisation's first contact with the customer and continues through the entire lifetime of the services.

## Lifetime value shows what each cohort is worth

We can also total what they were worth. Customer lifetime value (LTV) is the net profit a customer has generated, and companies take it into account when deciding on marketing, sales, products and customer support.

## One grid shows both measures

The figure above puts both on one grid. Each row is a cohort by month of purchase from the retail store; each column steps forward in time. Colour intensity shows the retention rate and the rectangular boxes hold average customer lifetime values. The same layout can show retention alone or lifetime value alone.

- Read across a row to watch one cohort age.
- Read down a column to compare cohorts at the same age before deciding which month's customers to acquire more of.

**Dataset** : [http://archive.ics.uci.edu/ml/datasets/Online+Retail\#](http://archive.ics.uci.edu/ml/datasets/Online+Retail\#)

**Code** : [https://github.com/Pahulpreet86/sales\_and\_marketing\_dashboard](https://github.com/Pahulpreet86/sales\_and\_marketing\_dashboard)
