---
name: operations
description: How to run software after launch: health checks, logs, alerts, backups, incidents and regular care. Use before the first release and for live problems.
---

# Operations

## Before launch

**Health.** One check says "running", another says "ready", including what it needs. **Logs** are structured, with time, level, request id and no personal data. **Numbers:** how many requests, how many fail, how slow, how full. Add one or two business numbers, such as orders per hour, since they notice what machines do not.

**Goals.** Agree with the user what "good" means, for example 99.5 of 100 requests succeed. Alert when users are affected, not for every busy processor.

**Alerts** need someone who can act, a clear text and a link to what to do. An alert nobody acts on is removed or fixed.

**Backups.** What, how often, how long, where (another account or region), and who can delete them. Restore one and time it. Ask the user: how much data may be lost, and how long may it be down?

Agents do not watch a live system. A monitoring service must do it, and a person must receive its alerts.

## When something is wrong

1. **How bad?** Who is affected, since when, is data at risk?
2. **Stop the damage first.** Take back the last release, turn the feature off, add room. Understand later.
3. **Look at what changed:** releases, settings, load, suppliers, expired certificates.
4. **One change at a time,** written down with the time.
5. **Tell the user** what is known, what is not, and when the next news comes.
6. **Check that it is really over,** with the numbers and as a user.

Reading logs and numbers is fine. Changing a live system needs the user's permission each time.

## Afterwards

Write one page without blame: what happened, effect, timeline, cause, what helped, what will change, who does it. Save the lesson with skill `omni-remember`. Turn at least one action into a test or an alert.

## Regular care

| When | What |
|---|---|
| Weekly | Errors, failed jobs, cost |
| Monthly | Package updates with tests, who has access, unused servers |
| Quarterly | Restore a backup, try the way back, replace old keys |
| Yearly | Certificates, end of support of systems, rules that apply |

Update packages in small steps, security problems first. Read the release notes for major versions.
