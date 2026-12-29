---
name: observability
description: How to see what happens inside a running system with logs, numbers, traces and useful alarms, using OpenTelemetry. Use when errors are hard to find, for several services, or before a serious launch.
---

# Seeing inside

Basics are in `omni-operations`. This page is for more than one server or service.

## Start with questions

Is it working for people? Which customers have a problem? Since which release? Where is the time lost? Every signal must answer one of them.

## Three kinds, joined by one id

- **Trace:** the way of one request through all parts, with times. Best for "why slow".
- **Metric:** numbers over time. Best for alarms.
- **Log:** one event with details, as JSON. Best for "what exactly".

Use **OpenTelemetry**: free, and the target can be changed (Grafana, Sentry, Datadog, Honeycomb, cloud's own). Automatic parts for web framework, database and HTTP first, then own steps for important business actions. Pass the trace id through queues too, and put it in every log and in the error message for people ("Code 7f3a").

## What to add

`service, version, environment, route (/orders/:id, not /orders/123), customer id, result`. Route with real ids as a metric label makes thousands of series and a large bill.

Never: passwords, tokens, card data, whole bodies, names, health data. Filter centrally, and test the filter.

## Cost

Keep all errors and slow ones, and a small part of the normal ones. Short time for details, long for sums. Limit and alarm for the amount. The user sees the monthly price before.

## Goals and alarms

1. Agree with the user what people must be able to do: "99.5 percent of checkouts work, 95 percent under 2 seconds, in 30 days".
2. The rest (0.5 percent) is the budget for mistakes. When it is used up, stability comes before features.
3. Wake somebody only when people are hurt and something can be done: budget burns fast. All else is a ticket.
4. Each alarm has a page: meaning, first look, steps. An alarm without action is deleted.
5. Watch from outside too, and watch that jobs **did run**.

## Browser

Errors with source maps (uploaded, not public), release number, real speed. Privacy and consent as in `omni-analytics`. Recording of screens only with a clear decision by the user and masked fields.

## Check

Cause an error in the test system: how many minutes until you know what, where, who, since when? That is the real test.
