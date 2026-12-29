---
name: svelte
description: Traps and good habits for Svelte and SvelteKit: runes, loading data, forms, server and browser code. Use when the project uses Svelte 4 or newer.
---

# Svelte and SvelteKit

Official: https://svelte.dev/docs. Look at the version first: Svelte 5 uses **runes**, Svelte 3 and 4 use `$:` and `export let`. Do not mix styles in one file. Update with the official tool (`npx sv migrate svelte-5`), file by file.

## Svelte 5

- `$state` for values that change the screen. `$derived` for everything that can be calculated. `$effect` only for the outside world (canvas, timers, libraries), never to copy state into state.
- `$state` objects are deep proxies. Give outside libraries `$state.snapshot(x)`. Large data that is only replaced: `$state.raw`.
- Taking values out of a state object loses the connection. The same for props: use `$props()` directly in the template.
- Props belong to the parent. Change them by a callback, or mark them `$bindable`.
- Events are attributes: `onclick`. Slots are snippets: `{@render children()}`.
- Keys in lists: `{#each items as item (item.id)}`.
- Shared state in a `.svelte.js` file: export an object or functions, not a variable that is set again.

## SvelteKit

- **State on the server is shared by all visitors.** Never keep a person's data in a variable of a module. Use `event.locals`, context or cookies.
- `+page.server.js` for secrets and database. `+page.js` runs on both sides. Only plain data goes to the browser, so send few fields.
- Private settings from `$env/static/private` can not be imported in browser code. Good: keep it so.
- Check login and rights in **every** server load and form action. A check in a layout alone does not protect the page, because they load at the same time.
- Forms: `<form method="POST" use:enhance>` with actions works without JavaScript. Give errors with `fail(400, ...)`.
- `load` runs again for used params and `depends`. Start independent loads together.
- `redirect` and `error` stop by throwing: not inside your own `try` without passing on.
- Browser only things: `onMount` or `if (browser)`.

## Check

`npx svelte-check`, production build, `npm run preview`, page without JavaScript, two different logins at once.
