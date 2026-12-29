---
name: docker-kubernetes
description: Traps and good habits for Dockerfiles, Compose and Kubernetes: small safe images, health checks, limits and rollouts. Use for container work.
---

# Docker and Kubernetes

Official: https://docs.docker.com and https://kubernetes.io/docs

## Image

- Official base with a fixed version, never `latest`. Several stages, so build tools do not reach the final image.
- Copy the package files and install first, then copy the code. This keeps the saved layers useful.
- `.dockerignore` has `.git`, `node_modules`, `.env` and test data.
- Run as a normal user. Start with the list form `CMD ["node","server.js"]`, so stop signals arrive.
- Secrets never in `ENV`, `ARG` or a layer. They can be read from the image. Use `RUN --mount=type=secret`.
- Alpine uses another C library, which can break some packages. "Slim" images are the safer start.

## Compose

`depends_on` alone waits for start, not for ready. Add a health check and `condition: service_healthy`. Put data in named volumes. `down -v` deletes them.

## Kubernetes

Suggest it only when the project truly needs it. A managed container service is often enough. This is the user's decision.

- Set requests and memory limits. No limit can take down the whole machine.
- Readiness: may it get requests? Liveness: must it be restarted? Never check the database in liveness, or one slow database restarts everything. Use a startup check for slow starts.
- At least two copies, spread over machines, with a disruption budget.
- Stop cleanly: handle `SIGTERM`, and wait a moment before ending so traffic can move.
- Secrets are only encoded, not encrypted, by default. Use encryption at rest or an outside store.
- Least rights per service account, no root, read-only file system where possible, network rules.
- Always name the cluster and namespace in commands. Show `kubectl diff` before a change.

## Check

Build from nothing, look for known problems (`docker scout` or `trivy`), start it, stop it, and check that it ends within a few seconds.

## Always

Check the exact installed version first and read the official guide for **that** version. The project's own style wins over this page. Changing a version or adding a library is the user's decision.
