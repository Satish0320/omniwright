---
name: tailwind
description: Traps and good habits for Tailwind CSS: theme, long class lists, dark mode, version 3 and 4 differences. Use when the project uses Tailwind.
---

# Tailwind CSS

Official: https://tailwindcss.com/docs. Version 3 and 4 are set up in different ways:

| | Version 3 | Version 4 |
|---|---|---|
| Settings | `tailwind.config.js` | In CSS: `@theme { --color-brand: ... }` |
| Start | `@tailwind base;` and others | `@import "tailwindcss";` |
| Files to look in | `content: [...]` | Found by itself, more with `@source` |
| Browsers | Older ones too | Safari 16.4, Chrome 111, Firefox 128 or newer |

Update with `npx @tailwindcss/upgrade` on a clean branch, then compare pictures. Names moved (`shadow-sm` to `shadow-xs`, `rounded-sm` to `rounded-xs`, `outline-none` to `outline-hidden`), the default border colour is now the text colour, and `ring` is thinner. If old browsers matter to the user, stay on version 3.

## Traps

- **Class names must stand completely in the code.** `text-${color}-600` is not found, so the style is missing in the live build only. Use a list: `{ ok: 'text-green-600', bad: 'text-red-600' }`.
- Which of `p-2 p-4` wins is decided by the CSS file, not by the order in `class`. Components that take classes from outside need `tailwind-merge`.
- Values like `mt-[13px]` again and again mean a missing token. Put it in the theme.
- `@apply` everywhere is normal CSS with more steps. Make a component instead.
- Colours by meaning (`bg-surface`, `text-muted`) from the theme, not `bg-gray-100` on each page. Then dark mode is one place. See `omni-design-system`.

## Order

Sort with the official Prettier plugin. Variants in one style: phone first, then `md:`, `hover:`, `focus-visible:`, `dark:`. `group-*`, `peer-*` and `has-*` save JavaScript. Container queries: `@container` with `@md:`.

Long lists are fine inside a component that is used by name. The same long list in five files is not.

## Accessibility

`sr-only` for hidden text, `focus-visible:` always visible, `motion-safe:` and `motion-reduce:`. The base styles remove list points: `role="list"` where it is a real list.

## Check

Live build, not only development. Size of the CSS file (some 10 to 30 KB compressed). Pictures before and after.
