---
name: debugging
description: How to find the real cause of a bug before changing anything, prove the fix and stop after repeated failures. Use for any error, failing check or strange behaviour.
---

# Debugging

Do not change code until you can explain the failure.

## 1. See it

Read the whole message, from the first error, not the last. Repeat it with the fewest steps. Write down: expected, actual, how often, where. If you can not repeat it, collect more facts. Do not guess.

## 2. Narrow it

- What changed? Look at recent commits, versions, settings and data.
- Where does it turn wrong? Check the value at each step from input to result. The error usually appears later than its cause.
- What is different from a similar case that works?
- `git bisect` finds the change that caused it, when an older version worked.

## 3. One idea, one test

Say it in one sentence: "It fails because X, and if so, Y must be true." Check Y with the smallest look or change. Wrong? Put the change back before the next idea. Never keep three "maybe" fixes.

## 4. Fix the cause

1. Write a test that shows the bug and see it fail.
2. Fix the cause where it starts, not where it hurts.
3. See the test pass, then run the rest.
4. Look for the same mistake in other places.
5. Take out the debug output.

## 5. After three failed attempts

Stop. The picture in your head is wrong, or the design is. Park the task with a note: what is known, what was ruled out, what was tried. Another look or a decision from the user is needed.

## Quick helps

| It looks like | Check |
|---|---|
| Works here, not there | Versions, settings, time zone, letter case in file names, data |
| Sometimes | Order, two at once, time limits, saved copies |
| After an update | Release notes, second copies of a package, changed defaults |
| "Impossible" | Is the changed code really running? Old build, cache, wrong server |
| Slow | Measure first. See skill `omni-performance` |

When it is solved and could return, save it with skill `omni-remember`.
