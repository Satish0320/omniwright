---
name: cloud-cost
description: How to know, lower and limit what servers, databases, AI calls and data transfer cost, without risking the product. Use for high or unknown bills and before choosing hosting.
---

# Cost of running

Prices change: look them up on the day, in the user's region and currency. Buying, cancelling and long contracts are the user's decision and done by them.

## Safety first, today

1. Budget with alarms at 50, 80 and 100 percent, to a person who reads it. Most clouds only warn and do not stop. Say it.
2. Hard limits where possible: maximum of servers, AI spending, requests to maps.
3. Labels on everything: product, environment, owner.

## Find the large parts

Sort the bill of last month by service, then by thing. Usually five lines are 80 percent. Then cost for one customer or order: is it growing?

| Common waste | |
|---|---|
| Test systems run at night and weekends | Switch off by schedule |
| Machines at 5 percent use | Smaller, after two weeks of measuring |
| Forgotten disks, snapshots, addresses, load balancers | List to the user, delete after a yes |
| Logs kept for ever, debug in live | Shorter, less |
| Data leaving the cloud or crossing zones | CDN, same zone |
| Database for peak all day | Read copy or cache, or a type that adapts |
| Nobody uses reserved prices | After stable use, 1 year first |
| AI: large model for simple tasks, long prompts repeated | Smaller model with tests, saved prompt parts, limits |

## Rules

- Never delete to save before it is sure that nobody needs it: owner asked, switched off for two weeks, backup.
- Do not save on backups, safety or the second server without a clear decision about the risk.
- Work costs too. 20 a month saved is not worth a week.

## Choosing hosting

Calculate three sizes: now, ten times, hundred times. Include data transfer, database, logs, support and somebody's hours. Fixed price machines are cheap and need care. Platforms cost more and take work away. Serverless is cheap when quiet and surprising when busy. What does it cost to leave?

## Report

Table: what, cost now, cost after, risk, work, who decides. Largest gain with lowest risk first. Check on the next bill whether it came true.
