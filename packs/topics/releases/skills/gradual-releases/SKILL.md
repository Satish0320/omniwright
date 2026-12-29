---
name: gradual-releases
description: How to release without stopping and with a fast way back: feature switches, canary, blue-green, compatible database steps and measuring. Use for live products with real users.
---

# Releases in small steps

**Releasing code and showing a feature are two things.** Every release needs the user's permission (`omni-devops`).

## Feature switches

```
if (on("new-checkout", { userId, team })) ...
```

- Start in the database or a config, or use a tool (Unleash, GrowthBook, LaunchDarkly, PostHog).
- Default is **off**, also when the switch system does not answer. The same person always gets the same.
- Decided on the server. A switch is no protection: rights are checked separately.
- Each has an owner and an end date. Two weeks after full use the old code goes away. Many old switches are a danger of their own.
- Order: own team, 1 percent, 10, 50, 100, with a pause and a look at the numbers. The user decides the steps.
- An emergency switch for costly or risky parts.

## Ways to release

| | How | Fits |
|---|---|---|
| Rolling | Servers one after another | Normal. Old and new run together for a while |
| Blue-green | Second full system, switch over | Fast way back, double cost for a short time |
| Canary | Few visitors get the new one, compare errors and speed | Many visitors |

Needed for all: readiness check that is honest, running requests may finish, sessions not in the memory of a server, files with a hash so old pages still find their scripts.

## Database without stop

Old and new code run together. So never rename or remove in the same release:

1. Add new, optional. 2. Release code that writes both. 3. Fill old rows in portions. 4. Release code that reads the new. 5. Later remove the old.

Each step can be taken back alone.

## Way back

Written before: who, how, how long, what happens to data written meanwhile. Tried in the test system. Go back first, look for the cause later. When error rate, response time or payments leave the agreed range, go back without discussion.

## Check

A release during a small load test: no failed request. Way back with a clock. Page open since yesterday still works.
