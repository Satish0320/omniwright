---
name: terraform
description: Traps and good habits for Terraform and OpenTofu: plans, state, modules and safe changes. Use for infrastructure code.
---

# Terraform and OpenTofu

Official: https://developer.hashicorp.com/terraform and https://opentofu.org/docs. HashiCorp also publishes skills at https://github.com/hashicorp/agent-skills

## Safety first

1. `fmt`, `validate`, then `plan -out=plan.bin`.
2. Read the plan line by line. **"destroy" and "must be replaced" on a database, disk or network stop the work.** Show them to the user.
3. Apply only that saved plan, only after the user allowed it.
4. Never `-auto-approve` by hand, never `-target` as a habit.

## State

- It can contain passwords. Store it remotely, encrypted, locked, with old versions. Never in git.
- One state per environment, and split large systems by how often they change.
- Never edit it by hand. Use `moved` blocks to rename, `import` blocks to take over existing things and `removed` blocks to let go.

## Code

- Fix versions of the tool and providers, and commit the lock file.
- `for_each` with names, not `count`, for lists. Removing one item with `count` shifts and rebuilds the others.
- `prevent_destroy` on data stores.
- Variables have a type, description and check. Mark secrets as `sensitive`, but remember that they are still in the state.
- Small modules with a clear job. Do not wrap a single resource.
- Tags on everything: project, environment, owner.
- In an old account, import before writing something new. Look for things made by hand.

## Check

`tflint` and a security scan (`trivy config` or `checkov`). A second plan after applying shows no changes.

## Always

Check the exact installed version first and read the official guide for **that** version. The project's own style wins over this page. Changing a version or adding a library is the user's decision.
