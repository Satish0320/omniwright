---
name: design-system
description: How to set up one shared set of colours, type, spacing, components and dark mode so every page looks the same and changes are cheap. Use for new products, or when an old one looks different on every page.
---

# Design system

One place decides how things look. Pages only use it.

## Start small

1. In an old project count first: how many greys, font sizes, button styles are there? Show the user the list and suggest which to keep. Do not restyle everything in one task.
2. Write the values as tokens in three layers:

```css
:root {
  --green-700: #1d6b45;              /* 1. raw value, never used by pages */
  --color-action: var(--green-700);  /* 2. meaning */
  --button-bg: var(--color-action);  /* 3. part, only when needed */
}
```

3. Tokens for: colour by meaning (text, muted, surface, line, action, danger, success), type sizes, spacing, corners, shadows, layers, durations and curves, breakpoints.
4. Build only components that are used at least twice: button, field, select, dialog, table, message, card, tabs.

## Each component has

All states: normal, hover, focus, pressed, disabled, loading, error, empty, very long text, right-to-left. Keyboard and screen reader use. A short rule when **not** to use it. Use a well kept accessible base (Radix, Base UI, React Aria, shadcn/ui or what the project has) for dialogs, menus and date fields. The choice is the user's.

## Dark mode

- Only the meaning layer changes. Never write `if dark` inside components.
- Set `color-scheme: light dark`, so scrollbars and fields follow.
- Three choices: light, dark, like the system. Set it before the first paint with a tiny script in the head, or the page flashes.
- Dark is not inverted: softer contrast, lighter surfaces for things in front, less strong colours, adjusted pictures and shadows.
- Check contrast in both.

## Keep it alive

One page or Storybook shows every component and state. A change of a token shows on all pages, so compare pictures before and after (`omni-browser-tests`). New one-off colours or sizes in a review are refused, or become a token.

## Check

Search the code for raw colours and sizes outside the token file. Zoom to 200 percent, dark, longest language.
