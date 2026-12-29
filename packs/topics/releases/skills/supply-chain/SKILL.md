---
name: supply-chain
description: How to keep outside packages, build systems and releases safe: updates, lock files, checks, signed builds and a list of parts. Use for dependencies, security audits and customers who ask for an SBOM.
---

# Safe packages and builds

Most code in a product was written by strangers. This is about taking it in carefully.

## New package

Needed at all? Name exactly right (invented and similar names are a known trick, also in AI suggestions)? Who keeps it, last release, users, open problems, size, licence, scripts at installation? Outside packages with money, login or encryption need an extra look. The user agrees to new ones.

## Fixed

- Lock file saved in git. The pipeline installs exactly that: `npm ci`, `pip install --require-hashes`, `cargo --locked`.
- Wait some days before taking brand-new versions: most harmful ones are found quickly. Package managers have a setting for minimum age.
- Installation scripts off by default, allow single ones (`ignore-scripts`, pnpm's allow list).
- Own package names reserved, or a private registry first, so nobody outside can take the name.
- Containers and pipeline actions by digest, not by a moving tag.

## Updates

Renovate or Dependabot: small ones together each week with tests, large ones alone with the change notes read. Known security problems: is the bad part used by us, and reachable? Serious ones in days, not months. Never an automatic large jump. `audit fix --force` breaks things.

## Pipeline

Least rights, short-lived access to the cloud instead of saved keys, secrets not for changes from outside people, protected main branch, second person for changes to the pipeline itself. Build once, and release that same file everywhere.

## Proof

- List of parts (SBOM, in CycloneDX or SPDX) made in each build and kept. Many customers and laws ask for it, the EU's Cyber Resilience Act among them. The user confirms what applies.
- Signed files and origin (Sigstore, SLSA) when others run your software.
- Licences: list, and a check for ones that do not fit the product.

## If a package was bad

Stop builds, find where it was installed (lock files, SBOM), replace all keys that were on those machines, look at logs, clean versions, tell the user at once. See `omni-security`.

## Check

Fresh installation from the lock file on a clean computer gives the same result. No package without a known reason.
