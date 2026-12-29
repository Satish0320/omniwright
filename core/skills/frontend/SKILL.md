---
name: frontend
description: How to build web interfaces that are correct, accessible and fast: components, state, forms, data loading and safety. Use for any browser code, together with the pack for the framework.
---

# Frontend

## Before you start

Read a similar part of the project and copy its way of working. Check exact versions in the package file. Read the design and the interface definition.

## Components

- One job each. Split when a part has its own state or is used twice, not earlier.
- Give data in, send events out. Avoid passing the same thing through many levels.
- Use normal HTML first: `button`, `a`, `form`, `label`, `dialog`. Add ARIA only when HTML can not do it.

## State

- Keep it as close as possible to where it is used, and store it once.
- Calculate what can be calculated. Two copies will disagree.
- Data from the server is a cache, not your state. Use the project's tool for loading, refreshing and errors.
- Things people want to share or go back to (filters, tabs, page) belong in the address.

## Loading and errors

Every request has four results: waiting, empty, failed, success. Build all four. Cancel or ignore old answers, so a slow first search does not replace a newer one. After a failure keep the user's input.

## Forms

Real labels, right field types and autocomplete values. Check after leaving a field, not on each letter. On a failed send, move focus to the first problem. Stop double sending, but do not disable the button without saying why. The server decides what is valid.

## Safety

- Never put text from users into the page as HTML. If it is needed, clean it with a maintained library.
- Nothing in browser code is secret, including settings that are built into it.
- Prefer secure, http-only cookies for login over local storage.
- Hiding a button is not access control.
- Check links that come from users: allow only `https:` and other expected kinds.

## Speed

Measure first. Usual causes: large pictures, too much script, requests one after another, very long lists. Set width and height on pictures. Load below-the-fold parts later. Good targets for real users: largest content within 2.5 seconds, reaction within 200 milliseconds, layout shift under 0.1.

## Check

- [ ] Tests act like a user: find by label or role, click, see the result.
- [ ] Keyboard only works. An automatic accessibility check is clean.
- [ ] Looked at on a 320 pixel and a wide screen, light and dark if supported.
- [ ] No errors in the browser console.
- [ ] Very long text, no data and a failed request look right.
