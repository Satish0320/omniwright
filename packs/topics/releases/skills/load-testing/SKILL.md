---
name: load-testing
description: How to find out how many users a system can handle, safely and realistically, with k6 or similar, and read the results. Use before launches, campaigns and sales, and for capacity questions.
---

# Load tests

**Only against systems the user owns, with permission in writing, never by surprise.** Tell the hosting company if its rules ask for it. Outside services (payment, mail, maps) are replaced or excluded: they are not yours to test.

## Question first

"Can 2,000 people buy tickets in the first 10 minutes?" Calculate: people, actions for each, seconds between. 2,000 people with one click every 10 seconds are 200 requests a second. Take real numbers from logs if they exist. The user names the goal and what "good" means, for example 95 of 100 answers under 500 ms, errors under 1 percent.

## Kinds

| | Finds |
|---|---|
| Smoke: 1 to 5 users | Is the test itself right? |
| Load: expected peak, 15 to 30 minutes | Goal reached? |
| Stress: rise until it breaks | Where, and does it recover? |
| Sudden peak | Scaling too slow? |
| Long: normal load for hours | Memory leaks, full disks |

## Write it

k6, Locust, Gatling or Artillery. A small k6 script:

```js
import http from 'k6/http';
import { check } from 'k6';
export const options = {
  scenarios: { peak: { executor: 'ramping-arrival-rate', startRate: 5, timeUnit: '1s', preAllocatedVUs: 200,
    stages: [{ target: 50, duration: '2m' }, { target: 50, duration: '10m' }, { target: 0, duration: '1m' }] } },
  thresholds: { http_req_duration: ['p(95)<500'], http_req_failed: ['rate<0.01'] },
};
export default function () {
  const r = http.get(`${__ENV.BASE}/events/42`);
  check(r, { ok: (x) => x.status === 200 });
}
```

No `sleep` at the end here, because the arrival rate sets the pace. Fixed arrival rate, not a fixed number of users: with fixed users a slow system gets less load and looks fine. Real mix of actions, different data for each user (or only the cache is tested), logins, thinking time, pictures through the CDN.

System like the live one: same size, same amount of data. Otherwise say what the result does not prove.

## Read

Slowest 5 and 1 percent, not the average. At which load does it bend? What is full then: processor, database connections, locks, memory, an outside limit? Fix **one** thing, test again. Is the test computer itself the limit?

## Report

Goal, reached or not, first limit, room to spare, next step with cost. One number: "holds 180 requests a second, needed 200".
