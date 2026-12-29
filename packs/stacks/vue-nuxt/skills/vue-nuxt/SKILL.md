---
name: vue-nuxt
description: Traps and good habits for Vue 3 and Nuxt: reactivity, composables, server rendering and data loading. Use when the project uses Vue 3 or Nuxt 3 and newer.
---

# Vue and Nuxt

Fits Vue 3. Official: https://vuejs.org and https://nuxt.com/docs

## Vue

- Follow the style in the project: `<script setup>` or Options API. New files in a new project use `<script setup>`.
- Taking a value out of a `reactive` object loses its connection. Use `toRefs`, or use `ref` everywhere. Props taken apart stay connected only in newer versions (3.5 and later).
- Use `computed` for values made from other values. `watch` is for actions, not for calculating.
- Do not change props. Send an event, or use `defineModel` when available.
- Give `v-for` a stable `key`. Do not put `v-if` and `v-for` on one element.
- `v-html` with user text is a security hole.
- Composables start with `use`, return refs and clean up timers and listeners.
- Shared state goes to Pinia when the project has it. Use `storeToRefs` when taking parts out.

## Nuxt

- `useFetch` and `useAsyncData` run on the server and are reused in the browser. Plain `$fetch` in setup runs twice. Use `$fetch` in event handlers.
- State outside a component is shared by **all users** on the server. Use `useState` or a store created per request.
- `runtimeConfig` is private, `runtimeConfig.public` is visible to everyone.
- Browser-only code goes in `onMounted`, a `.client` file or `<ClientOnly>`.
- Check input and access in every file in `server/api`.

## Check

`vue-tsc` or `nuxi typecheck`, a production build, and no hydration warnings.

## Always

Check the exact installed version first and read the official guide for **that** version. The project's own style wins over this page. Changing a version or adding a library is the user's decision.
