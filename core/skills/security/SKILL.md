---
name: security
description: How to check software for security problems and build it safely: threats, access, input, secrets, packages and AI features. Defensive use only. Use for login, personal data, payments, uploads, outside input and servers.
---

# Security

Defensive work on the user's own project only. Never test systems the user does not own or has no written permission to test.

## 1. Think first

Answer in a few lines: What is valuable here? Who would want it? Where does outside input come in? What happens if this part is taken over? Spend time where the damage would be greatest.

## 2. Check

**Access.** Every action checks on the server that this person may do this to this record. Try it: change the id, drop the login, use a lower role, change role or price in the request. New routes are closed by default.

**Login.** Use a proven library or service. Passwords are stored with Argon2id, scrypt or bcrypt. Limit attempts. Do not reveal whether an account exists. Change the session after login and end it on logout and password change. Reset links are random, short lived and work once. Offer a second step for important accounts.

**Input.** Queries with parameters. No user text in system commands, file paths or templates. Output is escaped for the place it goes to. Allow known good values instead of blocking bad ones.

**Web.** Cookies are `HttpOnly`, `Secure` and `SameSite`. Protect state changes against requests from other sites. Allow other origins by name, never everything together with credentials. Set a content security policy.

**Uploads.** Check size and real type, give a new name, store outside the web folder, serve from a separate place.

**Outgoing requests.** If a user can give an address, allow only expected hosts, block internal addresses and check again after redirects.

**Secrets.** None in code, history, logs, browser code or apps. A leaked key must be replaced, because deleting it from the file is not enough. Run `{{omni}} scan`.

**Data.** Collect less. Encrypt on the way and at rest. Keep personal data out of logs, addresses and error messages. Use proven encryption libraries, never your own.

**Packages.** Does it exist and is the name right? Maintained? Known problems (use the ecosystem's audit tool)? Runs scripts on install? Lock versions.

**Servers and pipelines.** Least rights, closed ports, updated images, not running as administrator. Pipelines do not give secrets to code from strangers, and outside actions are fixed to an exact version.

**AI features.** Text from users, files and websites can contain instructions. Never let model output run commands, queries or show as HTML without a check. Give the model only rights the present user has. Ask a person before important actions. Limit cost.

## 3. Report

```
Severity:  Critical | High | Medium | Low
Where:     file and line
Problem:   one sentence
Misuse:    what someone could do, one sentence, no attack code
Fix:       what to change, and the test that proves it
```

Critical and High block the release. Say what was not checked. A clean report is not a guarantee: for banking, health or large systems recommend an independent test.

## 4. If a real leak is found

Tell the user at once. Do not copy the data. Order: stop access, replace keys, keep the logs, find out who is affected. Laws may set short reporting times, so the user should contact their responsible person or lawyer quickly.
