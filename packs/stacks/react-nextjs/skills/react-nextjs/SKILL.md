---
name: react-nextjs
description: Traps and good habits for React and Next.js: effects, server and client parts, caching, data loading and actions. Use when the project uses React or Next.js.
---

# React and Next.js

Fits React 16.8 or newer (function components with hooks). Official: https://react.dev and https://nextjs.org/docs

## Which one do you have?

| Found | Then |
|---|---|
| React 18 or older | No `use`, no form actions, `forwardRef` is needed. Look up the older docs |
| React 19 | `ref` is a normal property, form actions and `useActionState` exist |
| Folder `pages/` | Pages Router: `getServerSideProps`, `getStaticProps`, `pages/api` |
| Folder `app/` | App Router: server components by default |
| React Compiler is on | Do not add `useMemo` and `useCallback` by habit |

Never mix habits of the two routers in one route.

## React

- **An effect is for the outside world** (subscriptions, timers, browser features). Do not use one to calculate a value from props or state, or to react to a click.
- Effects clean up after themselves and list everything they use. If the list hurts, change the design, not the list.
- Use a stable id as `key`, never the index for lists that change.
- Set state from the old value with `setX(old => ...)` when it depends on it. Never change arrays or objects in place.
- Reset a form for another record by giving it a new `key`.
- Load data with the framework or a data library. Hand-made loading in an effect must ignore old answers.

## Next.js App Router

- Put `"use client"` as low as possible. Everything it imports goes to the browser.
- Only plain data can go from server to client components. Send the few fields needed, not the whole record.
- Mark code with secrets with `import "server-only"`. Only names starting with `NEXT_PUBLIC_` reach the browser, and they are public.
- **A server action is a public address.** Check login, permission and input inside each one.
- Do not rely only on middleware (called `proxy` in newer versions) for access. Check again where data is read.
- Caching changed between major versions. Look up what this version saves by default, then say for each request what you want. Never share a saved answer that belongs to one user.
- Start independent requests together, and use `Suspense` to show the page while slow parts load.
- In newer versions `params`, `searchParams`, `cookies()` and `headers()` are asynchronous.
- `redirect()` and `notFound()` work by throwing, so do not catch them by accident.

## Check

Type check, lint and a **production build**. Some errors appear only there. No hydration warnings in the console.

## Always

Check the exact installed version first and read the official guide for **that** version. The project's own style wins over this page. Changing a version or adding a library is the user's decision.
