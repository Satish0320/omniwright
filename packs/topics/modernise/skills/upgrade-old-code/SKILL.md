---
name: upgrade-old-code
description: How to bring old code to new versions or another framework in small safe steps while the product keeps running. Use for outdated versions, end of support, jQuery or legacy apps, and rewrites.
---

# Bringing old code up to date

Read `omni-study-old-project` first. The product must work after **every** step.

## Why, and how far?

Ask: security updates ended, new people can not be found, too slow to change, or only "looks old"? The user decides goal, budget and what may wait. Not every old part must move.

**Rebuilding everything at once is the most dangerous way.** It takes longer than planned, old rules get lost, and the old one keeps changing. Say it clearly, and suggest steps.

## New version of the same framework

1. Everything saved, tests as a safety net for the main paths (`omni-browser-tests`), first test run recorded.
2. List: current, goal, every version between, end of support, packages that block. Read the official upgrade guide of **each** version. Do not work from memory.
3. First clean warnings about outdated use in the old version.
4. One large version at a time. Official change tools (codemods) first, then by hand. Look at every change.
5. Packages: update, replace, or keep with a reason. Abandoned ones first.
6. Separate steps for: version, new style of code, new features. Never mixed.
7. Release each step, watch for some days.

## Another framework

Side by side, moved piece by piece:

- A door in front (proxy or router) sends some addresses to the new part. Login, look and session are shared.
- Or small islands of the new inside old pages.
- Order: one simple page to learn, then the one that changes most often. Not the most difficult first.
- Before moving a page write down what it **really** does, with the strange cases. Ask about each: rule or mistake?
- New and old run together for a while: compare results in silence for calculations.
- Remove the old code at once when its page has moved. Half-moved for years is worse than old.

## Design refresh of an old site

Tokens and shared parts first, then page by page. Keep addresses and texts that bring visitors (`omni-seo`). Animation comes after the page is correct and fast.

## Show progress

List of parts: old, moving, done, stays. Numbers the user understands: pages moved, time for a build, errors.

## Check

Comparison with the first test run, pictures before and after, speed, the oldest browser that customers use, way back tried.
