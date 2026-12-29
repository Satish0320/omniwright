---
name: testing
description: How to choose, write and run tests that really prove something: levels, risky cases, screens, old code without tests and unreliable tests. Use for any testing work.
---

# Testing

A test is useful when it fails for the right reason. If you never saw it fail, you do not know that it works.

## What to test

1. Start from each success criterion in `spec.md`.
2. Add what would hurt most: money, access, lost data.
3. Then the edges: nothing, one, maximum, one more than the maximum, wrong type, strange characters, two at once, repeated, interrupted.

## Which level

| Level | For | How many |
|---|---|---|
| Small, one rule | Calculations and decisions | Many |
| Joined, with a real test database | Saving, queries, interfaces | Some |
| Full, through the screen | The few paths the business lives on | Few |

Use the project's own tools and folders. Do not add a second test tool.

## Write them well

- The name says what is promised: "refuses an expired coupon".
- Prepare, act, check. One reason to fail.
- Check the result a user or caller sees, not internal steps.
- Replace only what is outside your control (payment service, clock, email). Keep the rest real.
- Each test makes its own data and runs alone, in any order.
- For a bug: first write the test that shows it, see it fail, then fix.

## Screens

- Find elements the way a person does: by role, label or text.
- Wait for a visible result, never for a fixed time.
- Check that there are no console errors and no failed requests.
- Take pictures at phone and desktop size and really look at them.
- Run an automatic accessibility check, then use the keyboard yourself. The automatic check finds only part of the problems.

## Old code without tests

Write tests for what it does today, also where that looks wrong. Note the odd results and ask the user. Then changes are safe. Do not rewrite code only to make it testable. Find the nearest edge where you can put in and read out.

## A test that sometimes fails

It is a bug, in the test or in the app. Usual causes: fixed waiting time, shared data, order, clock, real network. Find the cause. Do not just repeat it until it passes, and do not skip it silently.

## Speed

Define "fast enough" first. Test with realistic amounts of data. Report the slow tail (95 of 100 requests), not only the average. Never load test a system without permission.

## Report

```
Tested:      what, where, how
Result:      passed, failed, skipped, with the command
Problems:    steps, what was expected, what happened, how bad
Not tested:  and why
```

Never say "tested" for something you only read.
