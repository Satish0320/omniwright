---
name: astro
description: Traps and good habits for Astro: islands, content collections, server pages, images and upgrades. Use when the project uses Astro 4 or newer.
---

# Astro

Official: https://docs.astro.build. Astro has a large new version nearly every year. Read `package.json` and the upgrade guide for each step.

## Good for

Content sites: company, blog, documentation, shop front. Little JavaScript by default. For an app with many connected screens another framework fits better.

## Islands

- A component of React, Vue or Svelte is only HTML until it gets a `client:` word.
- `client:visible` for things further down, `client:idle` for less urgent, `client:load` only for what is needed at once. Each one adds the framework's code.
- `client:only="react"` has no HTML from the server: nothing for search engines, jumps in the layout.
- Islands do not share React context. Use nanostores.
- Props must be plain data. They are visible in the page: no secrets.
- Many small things (menu, tabs) need only a `<script>` in the `.astro` file. With page transitions run it on `astro:page-load`.

## Content

Collections with a schema stop broken content at build. Since version 5 they are defined with loaders in `src/content.config.ts`. MDX from strangers can run code: only for trusted authors.

## Pages

Static by default. One page on the server: `export const prerender = false` and an adapter. Then `Astro.cookies`, actions and server islands work. Check input and rights in endpoints and actions: they are public.

`set:html` puts raw HTML in the page: clean foreign text first.

`<Image>` from `astro:assets` for pictures inside `src`. Files in `public` are not made smaller.

## Known changes in version 7

From the official guide: Vite 8, a stricter Rust compiler (unclosed tags are errors, no longer repaired), another Markdown processor (add `@astrojs/markdown-remark` when remark or rehype plugins are used), spaces between inline elements can disappear, `@astrojs/db` was removed, and `src/fetch.ts` has a special meaning.

## Check

`npx astro check`, `astro build`, `astro preview`. Network panel: which JavaScript is loaded and why? Page without JavaScript.
