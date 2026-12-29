---
name: experiments
description: How to test ideas honestly with A/B tests or simpler ways: when it makes sense, size, running, reading results and common errors. Use when the user wants to improve conversion or decide between two versions.
---

# Experiments

## Is an A/B test possible?

It needs many visitors. To notice a change from 3.0 to 3.6 percent you need about 14,000 people **for each version**. Smaller changes need far more. With fewer visitors use other ways: watch five people use it, ask customers, fix obvious problems, compare weeks with care.

## Plan before starting

```
We believe that <change> for <people> will <effect>, because <reason>.
Main number: <one>. Must not get worse: <two or three>.
Smallest change worth having: <x>. People needed: <n>. Runs: <whole weeks, at least two>.
We ship it if: <rule>.
```

The user approves the plan and the texts.

## Build

- Assign on the server or before the first paint. No flash of the old version.
- The same person always sees the same version: hash of the id and the experiment's name.
- Count a person when they really see the difference, not on every page.
- Bots and staff out. A switch turns it off at once.
- Both versions work, are fast, accessible and honest. No test with prices, health or trust without the user's clear decision.
- Search engines: `rel="canonical"` to the original, temporary redirects, end it after the test.

## Read

1. First check the split. 50 to 50 planned and 52 to 48 with many people means a bug, not a result.
2. Do not look every day and stop when it looks good. That finds effects that are not there.
3. Give the range, not only "winner": "+4 percent, probably between -1 and +9".
4. Dividing the result into many groups afterwards always finds something by chance. Such finds are new ideas, not proof.
5. No difference is a result too. Keep the simpler version.

## Afterwards

Remove the loser's code and the switch. Write down: idea, numbers, decision, what was learned. Otherwise the same test is done again next year.
