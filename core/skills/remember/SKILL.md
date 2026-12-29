---
name: remember
description: How to save proven lessons, find them before a task and suggest useful ones for the shared memory. Use after a failure, a user correction or a finished milestone, and before starting a task.
---

# Remember

## Before a task

`{{omni}} lesson find payment retry` searches this project and the shared memory. Give matching lessons to the helper.

## When to save a lesson

- The user corrected something.
- A check failed for a reason that can happen again.
- Something took several attempts.
- The project has a trap that is not visible in the code.

Do not save what any good developer knows, or what the code already says.

## How to write it

```
{{omni}} lesson add --applies "backend, payments" \
  --problem "A customer was charged twice after the network failed" \
  --cause "The payment request had no unique key" \
  --fix "Send one unique key per order and reuse it on retry" \
  --proof "Test: the same request sent twice creates one charge"
```

- The problem is what someone would notice. The cause is why it happened.
- The fix is an instruction that can be followed next time.
- Leave out `--proof` when it is only a guess. It then stays in this project.
- Never write names, addresses, keys or real data.

If the same mistake happens again although a lesson exists, the lesson is not enough. Suggest a test, a check or a change to the agent's instructions.

## Sharing with other projects

`{{omni}} lesson propose L-0003` checks for private details and puts a copy in `{{kit}}/project/proposals/`. Tell the user in the last update. Only the owner of the core decides, and only in the core repository. This never holds up the project.

## Keep notes honest

At each milestone compare `spec.md`, `decisions.md` and `map.md` with the code. Fix what is out of date. A wrong note is worse than none.
