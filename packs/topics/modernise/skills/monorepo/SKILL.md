---
name: monorepo
description: How to keep several apps and shared packages in one repository with clear borders, fast builds and separate releases. Use when web, app and server share code or a repository with many packages is slow.
---

# Several packages in one repository

## Is it right?

Good: web, app and server share types, checks or design, and one change touches several. Not needed: one app, or teams and releases that have nothing in common. Joining or splitting repositories is the user's decision.

## Set up

Start with the package manager's workspaces (pnpm, npm, yarn, uv, Cargo, Go). Add Turborepo or Nx when builds get slow. Bazel only for very large teams.

```
apps/web   apps/api   apps/mobile
packages/ui   packages/schema   packages/config
```

- `apps` may use `packages`. Packages never use apps. Apps never use each other. A check enforces it.
- A new package needs two real users. `utils` or `common` becomes a waste bin: name by purpose.
- Import only through the public entry of a package, set by `exports`.
- One version of important libraries (React twice breaks hooks). pnpm catalogs help.
- Every package names all it uses. Things that only work because a neighbour installed them break later.

## Fast

- Only build and test what changed and what depends on it.
- Saved results need complete inputs: environment settings that change the result must be listed, or a wrong old result is used. No secrets in outputs. A shared store for results is a new service: ask.
- In git: only the needed part in the pipeline (`sparse-checkout`, `fetch-depth`), but the comparison needs the common ancestor.

## Releases

Each app alone, started by changes in its paths **and** in the packages it uses. Containers: copy only the needed part (`turbo prune`, `pnpm deploy`). Published packages: Changesets for versions and notes.

## With several AI agents

Files of tasks must not overlap. Changes in a shared package are one task first, users of it afterwards.

## Joining old repositories

Keep the history (`git subtree` or `git filter-repo`), one at a time, first without changes, then clean up. Look for passwords in the old history before.

## Check

Fresh copy, one command, everything runs. Change one line in a package: only the right things are built and tested.
