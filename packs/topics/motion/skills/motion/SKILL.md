---
name: motion
description: How to decide what moves on a website or app, at which level (calm, rich or showcase), with which tool, and how to keep it smooth and safe. Use first for any animation, effect or 3D wish.
---

# Motion

Start here for everything that moves. Then open the skill for the exact job.

## 1. The level is the user's decision

Ask once for each part of the product, with an example of each, and record it. The suggestion depends on what people do there.

| Level | Feels like | Typical |
|---|---|---|
| **Calm** | Under 300 ms, almost invisible | Banking, health, admin, tools used all day |
| **Rich** | Scroll reveals, smooth page changes, one or two special moments | Company, product and shop pages |
| **Showcase** | The page is the experience: 3D, scroll story | Launches, portfolios, brands |

A showcase home page and a calm account area can live in one project.

**Which advice wins.** `omni-frontend-design` and the interface skills ask for little motion. That is right for calm and rich. For parts marked showcase, `omni-showcase-direction` wins. These always win over all of them: reduced motion, keyboard use, readable text, speed.

## 2. Open the right skill

| Job | Skill |
|---|---|
| Buttons, menus, dialogs, drawers, toasts, accordions | `omni-interface-motion` |
| Several things moving together | `omni-choreography` |
| Drag, swipe, sheets | `omni-gestures` |
| Anything tied to scrolling | `omni-scroll-motion`, and the GSAP pack for pinned stories |
| Lottie, Rive, SVG, canvas, video, sound | `omni-media-motion` |
| 3D | pack `three-d` |
| A page people remember | pack `showcase` |
| Before handing in | `omni-motion-check` |

A pack that is off: `{{omni}} packs add three-d`, then `{{omni}} build`.

## 3. Cheapest tool that can do it

1. CSS transition: a state changes and nothing else.
2. CSS animation, `@starting-style`, view transitions, scroll-driven CSS.
3. The browser's own `element.animate()`.
4. **Motion** (`motion/react`): React, springs, layout changes, exit animations.
5. **GSAP**: timelines, pinned scroll scenes, SVG, text splitting, any framework.
6. **Three.js** or React Three Fiber: real 3D.

One animation library for each project. In an old project use the one that is there. A new library is the user's decision: name its size and licence. GSAP is free, also for commercial use, under its own licence, which does not allow building a competing visual animation tool with it.

## 4. Browser support

Data from the web platform project, December 2026. The number is the first version.

| Feature | Chrome | Safari | Firefox | Without it |
|---|---|---|---|---|
| Page changes inside one page (View Transitions) | 111 | 18 | 144 | Change happens at once |
| Page changes between pages | 126 | 18.2 | 162 | Normal page load |
| Scroll-driven CSS | 115 | 26 | 159 | Show the end state |
| `@starting-style` | 117 | 17.5 | 129 | No entrance |
| WebGPU | 144 | 26 | not on all | Three.js uses WebGL 2 |

New means: older phones do not have it. So the page is complete without it, and motion is added on top with `@supports`.

## 5. Rules for every level

- **Move only `transform` and `opacity`**, plus `clip-path` and small filters with care. Never animate `top`, `left`, `width` or `margin` in a loop.
- **Content is there without JavaScript.** Never hide text in CSS and hope a script shows it. Add the hiding class from the script itself.
- **Reduced motion:** fewer and gentler, not broken. No parallax, no zoom, no auto-moving background. Fades may stay.
- Anything that moves by itself for more than 5 seconds next to other content needs a pause button. Nothing flashes more than 3 times a second.
- Motion never delays an action. A click works before the animation ends.
- Clean up: remove listeners, observers, timelines and render loops when a part leaves the page.
- Stop what is not visible.
- Same kind of thing, same duration and curve. Keep them as design tokens.

## 6. Start from working code

`examples/interface.html` in this skill shows a menu, dialog, drawer, accordion, tabs, toast and page change with no library. `examples/scroll.html` shows reveals, a pinned story, parallax and a sideways section. Copy the part you need and adapt it to the project's style. Do not copy the look.

## 7. Done when

The user saw it move, on a phone too. `omni-motion-check` has no open problem. With reduced motion the page is complete and calm.
