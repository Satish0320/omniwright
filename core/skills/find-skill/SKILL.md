---
name: find-skill
description: How to find, check, write or add a skill when no pack fits a technology, version or industry. Use when the team lacks reliable knowledge.
---

# Find a skill

A skill is a set of instructions that agents will follow, so a bad one can do real harm. Treat it like code from a stranger.

## 1. Is one needed?

Use the official documentation for a single question. A skill is worth it when the team will need the same knowledge many times.

## 2. Look in this order

1. Packs: `{{omni}} packs suggest "<what you need>"`, then `{{omni}} packs list`. All skills with one line each: `{{kit}}/SKILLS.md`
2. The makers of the technology: many publish skills in their own repository
3. Skills by known engineers with an open licence
4. Write one yourself from the official documentation

The list in `{{kit}}/SKILL-REVIEW.md` shows what was already looked at.

## 3. Check it

Download it outside the project. Then:

```
{{omni}} skill check /path/to/skill
```

The check finds common tricks only. After it, read **every** file, scripts included, and answer:

- Does it send data anywhere, read passwords, or tell the agent to hide something?
- Does its licence allow this use? What credit is needed?
- Does it fit the exact version in this project?
- Does it disagree with a skill we already use?
- Does it make choices that belong to the user?

If you can not understand a part, do not use the skill.

## 4. Ask, then add

Show the user the result: where it is from, licence, what it does, what you found. After a yes:

```
{{omni}} skill add /path/to/skill --source "github.com/owner/repo at commit abc123" --approved "<their words>"
{{omni}} build
```

It is added to this project only.

## Writing one

```
my-skill/
  SKILL.md        name and description at the top, then instructions
  references/     longer details, read only when needed
```

- The description says what it does **and when to use it**.
- Write what an agent would get wrong without it: traps, order of steps, version differences, how to check. Leave out general knowledge.
- Keep it under 500 lines. Say which versions it is for and link the official source.
- Try one real task with it and without it. If the result is not better, delete it.
