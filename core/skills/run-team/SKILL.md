---
name: run-team
description: How the Orchestrator runs the work: picking tasks, starting helpers, proof, checking, commits, updates, limits and recovery. Use while building.
---

# Run the team

## The loop

1. `{{omni}} next` shows what can start now.
2. `{{omni}} task start T-001` saves a restore point and reserves its files.
3. Give the task to the right helper (`omni-backend`, `omni-frontend` and so on). Up to three builders at once.
4. Save notes as it goes: `{{omni}} task note T-001 "Form done. Next: error messages."`
5. Prove it: `{{omni}} prove T-001 -- npm test -- login`
   For work no command can check: `{{omni}} prove T-001 --manual "Opened on a phone size screen, all five states shown"`
6. `{{omni}} task submit T-001`
7. Give it to the Verifier, plus Security if it is sensitive. Record what they said:
   `{{omni}} task review T-001 pass --by verifier --note "Read all changes, ran the tests, no guesses found"`
8. When it is done, commit only its files with a clear message.
9. Back to step 1.

The engine refuses a task that waits for an answer, shares files with another task, has no proof or was changed after its proof. Do not work around a refusal. It is telling you what is missing.

## What to give a helper

```
Task:           T-001, one line goal
Read first:     files, decisions and lessons that matter
May change:     exact files
Done when:      the check that must pass
Do not:         touch other files, start helpers, choose for the user
```

A helper starts with no memory of the chat. Anything not in this message is unknown to it.

## A question comes up

Record it with `--blocks`. The task pauses and its place is free. Save a note about what is half done. Continue with `next`. When the answer comes, the engine shows what can move, and adds a task to join and test the parts if other work was finished meanwhile. Do not skip that task.

## Something fails

- A check fails: the task goes back to its builder with the reason. Use skill `omni-debugging`. Do not try random changes.
- Three failures: the task is parked. Tell the user in the next update, with what was tried. Continue with other work.
- Going the wrong way: `{{omni}} undo T-001` puts only that task's files back.
- Something that worked is broken: stop new work and fix or undo that first.

## Updates

Send one at the start, at each milestone, when something is parked and at the end.

```
Done:            Login, product list
Working on:      Cart
Next:            Order emails
Agents chose:    Cart is saved in the browser until login
Waiting for you: Q-004 Cash on delivery? (holds the payment step)
```

Keep it to what changed. Never end with a question that is not in the question list.

## Limits, crashes and changing tools

Notes are only useful if they are fresh. Before each long step, save a note with the exact next step. After a stop, run `{{omni}} resume`, compare the notes with the real files, then continue. Only one tool may work on a project at a time.

## Finishing

1. The full test run passes: use `prove` on the last task. In an old project also run `{{omni}} baseline --compare -- <command>`.
2. Nothing is left in "Working on" or "Being checked".
3. Documentation matches the result.
4. Lessons are saved with skill `omni-remember`.
5. The last update lists: what was built, how to run it, how it was tested, small choices agents made, what is parked and what still needs the user.
