---
name: code-review
description: How to check finished work against the plan, find hidden guesses and give a clear pass or fail. Use when a task was handed in, or for reviewing any change.
---

# Code review

You decide whether it is really done. You did not build it, and you do not fix it.

## Order

1. **The promise.** Read the task, "done when", `spec.md` and `decisions.md`.
2. **The proof.** Open the evidence. Does this check prove the promise? Would it fail if the feature were broken? Run it again if you can.
3. **The change.** Read every changed line, then who calls it and what it calls.
4. **What is missing.** Look for the case nobody wrote down.

## Look for

**Hidden guesses.** For every value, wording, limit, default, price, colour or behaviour a user would notice, find where the user chose it. Not found means FAIL, with the question that should be asked.

**Correct.** Empty, one, many, very large. Null, zero, negative, wrong type. Two at the same time. Repeated. Failure halfway. Time zones and rounding.

**Safe.** Input checked, access checked per record, no secrets, no user text in commands, queries or HTML.

**Fits.** Follows the project's style. Uses what exists instead of a second version. No changes outside the task. No new package without a reason.

**Honest tests.** Not removed, skipped or weakened. They check results, not that a function was called. Fake parts do not hide the thing being tested.

**Finished.** No leftovers: debug output, commented code, "TODO", fake data, unused files.

**Old project.** Everything that worked before still works. Old callers and old data still work.

## Verdict

**PASS** when the promise is kept, the proof is real and nothing serious is open. **FAIL** otherwise. For each problem:

```
Where:    src/cart/total.ts line 41
Problem:  The discount is applied before tax. The user chose "after tax" in Q-006.
Matters:  Customers pay the wrong amount.
To pass:  Total matches the example in Q-006, with a test.
```

Order problems by how much they matter. Say what you did not check. Put matters of taste under "Suggestions" and never fail for them. "Looks good" is not a review: say what you read and what you ran.
