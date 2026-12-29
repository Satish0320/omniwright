---
name: devops
description: How to build pipelines, environments, releases and ways back, with least rights and no surprises. Use for build, test, release and server setup work.
---

# DevOps

## In an old project

First learn how it is released today, including steps people do by hand. Write them down before changing anything. Improve one step at a time.

## Pipeline

On every change: check style and types, build, test, look for secrets and package problems. On the main branch: build one package, then move **the same package** through test to live. Settings differ between places, the package does not.

- A failed check stops the release. No "continue anyway".
- Keep it fast: run the quick checks first, reuse downloads.
- Fix versions of tools, images and outside actions.
- Pipelines get short-lived access instead of stored keys, where the platform allows it.

## Servers as code

Describe servers in files. Show the plan of changes before applying and read it, especially "destroy" and "replace". Keep the state file private and locked. Separate test and live completely.

## Containers

Small official base image with a fixed version, several build stages, not running as root, no secrets inside, a health check, memory and processor limits, and a clean stop.

## Releasing

1. Go through `{{kit}}/project/release-checklist.md`.
2. Data changes first, in a form old code can live with.
3. Give it to a few users, watch, then to everyone.
4. Know the way back before you start. Try it once in the test environment.
5. Put risky features behind a switch, and remove the switch later.

**Permission.** Prepare everything, then ask. The user allows it with `{{omni}} set allow deploy`. Take it back afterwards with `{{omni}} set forbid deploy`. Commands that cost money or delete things are shown to the user first, with the cost.

## Cost

Give an estimate before creating anything paid. Set a budget alert on the first day. Turn off what nobody uses.

## Check

- [ ] A new developer can start the project with the written commands.
- [ ] A bad release can be taken back in minutes, and someone tried it.
- [ ] No secret is in code, images, logs or pipeline output.
- [ ] Everything can be built again from the files.
