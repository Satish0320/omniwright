---
name: github-actions
description: Traps and good habits for GitHub Actions: rights, secrets, fixed versions, speed and releases. Use for workflow files.
---

# GitHub Actions

Official: https://docs.github.com/actions

## Safety

- Set `permissions:` at the top to `contents: read`, and add more only for the job that needs it.
- Fix outside actions to a full commit id, with the version in a comment. A tag can be moved.
- **Never put `${{ github.event... }}` text directly in `run:`.** A title or branch name can contain commands. Pass it through `env:` and use `"$TITLE"`.
- `pull_request_target` and `workflow_run` have secrets. Never check out and run code from a stranger in them.
- Use OIDC for cloud login instead of stored keys.
- Live releases use an environment with a required person who approves.
- No self-hosted runners for public repositories.

## Reliable and quick

- `timeout-minutes` on every job. The default is hours.
- `concurrency` with `cancel-in-progress: true` for checks, but not for releases.
- Install with the lock file and use the setup action's cache.
- Run quick checks first, and the test matrix only for versions that are supported.
- Build once, save it as an artifact, and release that same one.
- In `bash` steps add `set -euo pipefail` when using pipes.
- A path filter on a required check can leave a pull request waiting forever.

## Check

Run `actionlint`. Try the workflow on a branch. Break something on purpose once, and see that the check turns red.

## Always

Check the exact installed version first and read the official guide for **that** version. The project's own style wins over this page. Changing a version or adding a library is the user's decision.
