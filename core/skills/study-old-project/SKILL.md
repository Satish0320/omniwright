---
name: study-old-project
description: How to join an existing project safely: permission, a project map, recording what already works, protecting tests and small changes. Use before the first change in any existing codebase.
---

# Study an old project

The goal is to understand first and to break nothing. Do not change any project file during the study.

## 1. Permission

Ask whether AI tools may read this code, especially for company or client work. Without a yes, stop. After a yes: `{{omni}} set ai-allowed yes`.

## 2. Look around

Add a study task: `{{omni}} task add "Study the project" --agent architect --kind study --done-when "map.md is complete and the user agrees"`.

Read in this order: README and docs, package files with exact versions, folder structure, settings (names only, never values), the entry point, one full path from screen or request to database, tests, release scripts, and the last 30 or so commits. In a large project, map the whole at a high level and study in detail only the area you will change.

Fill in `{{kit}}/project/map.md`. Separate what you saw from what you think. Mark guesses with "Not sure".

If code and documentation disagree, the code shows what happens now. Ask which one is right.

## 3. Record today's condition

Find the project's own commands. Before running one, read what it does. Make sure it can not reach a live database or a real service.

```
{{omni}} baseline -- npm test
{{omni}} baseline -- npm run build
{{omni}} set test "npm test"
```

A failure now is not your fault, but it must be written down. Add it to "What was already broken" in the map. Do not fix it unless the user asks.

If the project can not be run, write down exactly what is missing and ask.

## 4. Show the user

Send a short summary: what it does, how it is built, what is risky, what is already broken, and what the code can not explain. Ask those questions together. Let the user correct the map.

## 5. Protect before changing

For the area you will change, check whether tests would notice a break. If not, first write tests for how it behaves **today**, even if today's behaviour looks wrong. Ask before changing behaviour other people may depend on.

## 6. Change little

- Work on a branch: `git switch -c omni/<short-name>`.
- Follow the project's style, even if you would do it differently.
- No rewrites, no new libraries, no version upgrades, no mass formatting unless the user asked.
- Use only advice that fits the installed version.
- Data changes must work while the old code is still running.
- After each task: `{{omni}} baseline --compare -- npm test`.

## Warning signs

Stop and ask when you find: code nobody can explain, settings that point to live systems, passwords in the repository, tests that write to real services, or two parts that do the same thing differently.
