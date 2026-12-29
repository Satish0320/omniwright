---
name: plan-work
description: How to turn answers into a specification, small tasks with files and checks, and an approval message. Use before building anything larger than a small fix.
---

# Plan the work

## 1. Write the specification

Fill in `{{kit}}/project/spec.md`. Keep it short enough for the user to read. Every feature has a line that says how we know it works, for example: "A customer who pays twice by accident is charged once."

Write down what is **not** included. Put your own ideas under "Ideas, not planned".

## 2. Choose the packs

Run `{{omni}} packs suggest`. It reads the specification and the project and lists fitting packs. Words can mislead it, so think before you switch on, and only take what the next tasks need: `{{omni}} packs add react-nextjs three-d`. All packs: `{{omni}} packs list`. If a pack stays off because the project's version is older, follow the official guide for that version. If no pack fits, use skill `omni-find-skill`.

Who does what: screens go to `frontend`, everything that moves and 3D to `motion`, outside services and messages to `integrations`, search and texts of public pages to `growth`.

## 3. Cut it into tasks

A good task:

- gives one result that can be shown or tested
- can be finished in one sitting
- names the files it may change, and shares them with no other open task
- says what "done" means in one checkable sentence
- waits only for what it truly needs

```
{{omni}} task add "Login with email" --agent backend --files "src/auth/**" "tests/auth/**" \
  --done-when "Login tests pass, wrong password is refused" --sensitive
{{omni}} task add "Login page" --agent frontend --files "src/pages/login/**" --needs T-001 \
  --done-when "A user can log in and sees a clear message when it fails"
```

Kinds: `study` and `plan` may run before approval. `build`, `test` and `docs` need it.

Mark `--sensitive` for login, access rights, personal data, payments, uploads, outside input, secrets and servers. Security then has to pass it too.

## 4. Order them

1. The first task proves the project can be installed, run and tested. Save the commands: `{{omni}} set test "npm test"`, also `run`, `build` and `lint`.
2. Next comes one thin path from screen to database and back.
3. Then the riskiest part, while change is cheap.
4. Then the rest. Agree on interfaces first, so screens and server can be built at the same time.
5. Tests belong inside each task. One last task tests everything together.

**Separate what waits for an answer.** If payment depends on a question, the cart must not. Split them now.

## 5. Ask for approval

Send one message:

1. What will be built, in five lines or fewer
2. What is not included
3. The main screens, as simple drawings or a short description
4. Technology, with the reason in one line
5. The task list, in order
6. All open questions
7. "Shall I start? You can still change things later."

Start only after a clear yes: `{{omni}} approve "<their exact words>"`. If the plan changes a lot later, show the change and ask again.

## Small jobs

For a small fix, write two or three lines in `spec.md`, add one task and ask one short question: "I will change X so that Y. OK?"
