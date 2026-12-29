---
name: responsive-layout
description: How to build layouts that work from small phones to large screens with modern CSS: grid, container queries, safe areas, long texts and print. Use for new pages, broken phone layouts, or old CSS that is hard to change.
---

# Layouts for every screen

## Method

1. Start with the content in one column at 320 pixels. Add columns when there is room, not at the size of a certain device.
2. The part decides, not the page: `container-type: inline-size` on the wrapper and `@container (min-width: 30rem)` inside. Page-wide `@media` only for the frame of the page.
3. Let the browser do the work:

```css
.cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 16rem), 1fr)); gap: 1rem }
h1 { font-size: clamp(1.75rem, 1.2rem + 2.5vw, 3.5rem); text-wrap: balance }
```

## Traps

- A child in flex or grid does not shrink below its content: `min-width: 0`.
- Sideways scrolling: find it with `document.documentElement.scrollWidth`, then look for fixed widths, long words (`overflow-wrap: anywhere`), tables and `100vw` (which includes the scrollbar).
- Phone height: `100dvh` changes with the address bar, `100svh` is safe for first screens.
- Notches: `viewport-fit=cover` with `env(safe-area-inset-bottom)` for bars at the edge.
- Fields with text under 16 pixels make iPhones zoom in.
- The on-screen keyboard covers fixed bars. Test each form on a phone.
- `z-index: 9999` is a sign of a missing layer plan. Native `dialog` and `popover` are always on top.
- Never forbid zooming in the viewport tag.
- Hover is not available on touch. Nothing important only on hover.

## Order in CSS

`@layer reset, base, components, utilities` ends fights about weight. Logical properties (`margin-inline`, `inset-inline-start`) make right-to-left free. Old browsers get a simple version through `@supports`. In an old project follow its method, and change one part at a time with pictures before and after.

## Tables

Few columns: scroll inside an own box with a visible edge, first column stays. Many: on phones show each row as a card, with labels.

## Print

`@media print`: hide menus, black on white, `break-inside: avoid` for rows and cards, addresses of links where useful.

## Check

320, 375, 768, 1024, 1440, 2560 pixels, phone sideways, 200 percent text, the longest real text, no text, and right-to-left if it is planned.
