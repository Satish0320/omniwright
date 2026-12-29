---
name: performance
description: How to measure and fix slowness in pages, servers, databases and apps without guessing. Use when something is slow, costly or must handle more users.
---

# Performance

Measure, find the biggest cause, fix that one thing, measure again. Everything else is guessing.

## 1. Say what "fast enough" means

Example: "Search answers within 300 milliseconds for 95 of 100 requests, with 200 people at once." If nobody said it, ask.

## 2. Measure the real thing

Use a release build, realistic data and a normal device or network. Save the numbers before any change with `{{omni}} detail`.

| Part | Look at |
|---|---|
| Page | Browser performance tools: largest content, reaction time, layout shift, size and order of requests |
| Server | Time per step in a request, slow tail, processor, memory, waiting for connections |
| Database | Query plan, rows read against rows returned, waiting locks, number of queries per request |
| App | Start time, dropped frames, memory, network use |

## 3. Usual causes, in the order to check

1. Queries inside a loop
2. A missing index, or reading far more than needed
3. Requests one after another that could run together
4. Large pictures and too much script
5. Work inside the request that belongs in a background job
6. No limit on lists
7. The same expensive answer calculated again and again

## 4. Fix the biggest one

Prefer doing less over doing it faster. Then doing it once. Then doing it later. Then more or bigger machines.

**Saved copies (caches)** come last, because they add wrong answers. Before adding one, write down: what is the key, does it contain the user or tenant, when does it become old, who clears it, what happens when it is empty and everyone asks at once.

## 5. Prove it

Same measurement, before and after. Check that results are still correct. Add a limit or an alert so it does not come back. If the change did not help, take it out.
