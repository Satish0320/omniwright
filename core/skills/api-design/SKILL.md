---
name: api-design
description: How to design interfaces between parts: names, errors, paging, versions, safe repeats and access. Use before building or changing any API, event or shared module.
---

# Interface design

An interface is a promise. Other people will depend on everything they can see, planned or not.

## Before code

Write the definition first, in the format the project uses (OpenAPI, GraphQL schema, typed interface). Include one example of success and each kind of failure. Builders on both sides then work at the same time.

## For web APIs

- Names are things, not actions: `/orders/123/items`. Use the project's existing style above any rule here.
- `GET` changes nothing. `PUT` and `DELETE` can be repeated safely. For `POST` that creates or charges, accept a unique request key so a retry does not act twice.
- Return the right code: 400 wrong input, 401 not logged in, 403 not allowed, 404 not found, 409 conflict, 422 valid form but not possible, 429 too many, 5xx our fault. Pick between 400 and 422 once and keep to it.
- For another user's record, prefer 404 when even its existence is private.
- One error shape everywhere: a stable code for programs, a clear message for people, the field that is wrong and a request id. Never show internal details.
- Every list has a limit and a stable order. Use a cursor for long or changing lists.
- Dates in ISO 8601 with time zone. Money as whole smallest units or exact decimals with a currency, never floating point.
- Ids are text to the outside.

## Checking input

Check type, length, range, allowed values and unknown fields at the edge. Never let a caller set fields such as owner, role, price or status unless they may.

## Changing it

Adding an optional field is safe. Removing, renaming, making something required or changing meaning is not. For those: add the new form, move the callers, measure that the old one is unused, then remove it. Mobile apps may use the old form for years.

## Events and incoming webhooks

Verify the signature on the raw body. Expect the same event twice and in the wrong order. Store its id, answer quickly and do the work in the background.

## Check

- [ ] Someone can use it from the definition alone.
- [ ] Every failure has an example.
- [ ] Access is checked per record, not only per page.
- [ ] Old callers still work, and a test proves it.
