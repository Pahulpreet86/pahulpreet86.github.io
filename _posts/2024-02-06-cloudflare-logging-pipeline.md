---
layout: post
title: "Following One Log Line Through Cloudflare"
author: Pahul Preet Singh Kohli
categories: [Systems, Observability, Kafka, Case Study]
description: "Notes on Cloudflare's logging pipeline post: one line from a service's stdout through journald, syslog-ng, two core data centers and Kafka to Elasticsearch or ClickHouse."
comments: false
---

Cloudflare published [an overview of its logging pipeline](https://blog.cloudflare.com/an-overview-of-cloudflares-logging-pipeline/), which handles millions of logs per second. These are my notes on it, following a single line the whole way.

Suppose a service on one Cloudflare machine writes a line to stdout. It does not open a file or call a logging library's network sink; it just prints. systemd manages the service and pipes its stdout and stderr into systemd-journald, so the line's first stop is the journal on that machine. journald collects logs on every machine the same way.

This is also where the first limit applies. If the service starts printing too fast, journald's RateLimitBurst and RateLimitInterval settings control how much output it accepts, so a misbehaving service cannot flood the rest of the pipeline from its own box.

## How does the line leave the machine?

syslog-ng runs on the machine and implements the BSD syslog protocol. It reads our line from journald, applies rate limiting and rewriting rules, adds common fields, wraps the result in JSON and forwards it to Cloudflare's core data centers. So the line that leaves the machine is no longer the raw text the service printed; it is a JSON object carrying the fields that every downstream consumer can rely on.

There is a second way into syslog-ng. journald keeps a global order across every service on the machine, and that ordering costs throughput. A service that needs more can write to a Unix domain socket instead and bypass journald, giving up the global ordering for higher throughput.

{% include diagram.html name="cloudflare-logs" caption="Figure 1. One log line: stdout → journald → syslog-ng → both core data centers → Kafka → Elasticsearch or ClickHouse." %}

## What happens when a data center is unreachable?

Cloudflare has two core data centers, one in the US and one in Europe, and syslog-ng ships our line to both, called log-a and log-b, for redundancy. In the normal case each core receives one copy.

Now suppose log-b is unreachable for a few minutes while our line is in flight. The line still reaches log-a, and on failure logs are sent twice, using a Dead Letter Queue and Mirror Maker to sync between the cores. So log-b receives our line after the fact, and each core keeps a full copy even through transient failures. The cost of that guarantee is the duplicate send; the alternative is a core whose copy is silently missing the minutes it was down.

## Where does the line wait, and where does it land?

Inside each core data center the line goes into Kafka. Nothing reads it off syslog-ng directly; it sits in a queue so that consumers can be added without touching the producers. The buffer is sized to tolerate up to eight hours of consumer outage without loss, so a storage cluster can be down for most of a working day and our line is still waiting when it comes back.

Kafka partitions the stream by host and service name. Our line shares a partition with every other line from the same service on the same host, so within that partition the order the service printed in is preserved. The same choice causes unbalanced partitions, because a chatty service on one host fills its partition while quiet ones sit nearly empty. Cloudflare is moving toward OpenTelemetry Logs to address that.

From Kafka the line is consumed into one of two storage backends. Elasticsearch is a 90-node cluster split into master, data and HTTP nodes. ClickHouse is a 10-node cluster used for service logs. Which one our line reaches depends on what it is, but by this point it is JSON with common fields, so either backend can index it without caring which service printed it.

Replay the whole path. stdout, journald on the machine, syslog-ng adds fields and wraps JSON, two copies to log-a and log-b, Kafka buffers for up to eight hours, then Elasticsearch or ClickHouse. Each hop exists to absorb one failure: a flooding service, a slow machine, a lost data center, a consumer outage.

The check you can run on your own pipeline is the eight-hour question. Stop the consumer that writes to your search cluster and ask how long before lines are dropped. If the answer is measured in minutes, you have a transport, not a buffer, and the first long outage will tell you which lines you cared about.
