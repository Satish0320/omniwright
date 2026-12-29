---
name: showcase-build
description: How to build an award-style page: loading, one timeline, scroll and 3D together, page changes, quality levels, fallbacks and the finishing details. Use after the storyboard was approved.
---

# Building a showcase page

`examples/opening.html` in this skill is a small working example: opening, scroll story, 3D from code, sound button, reduced motion and a version without 3D. Start from its structure, not from its look.

## Structure

```
page content (real HTML, readable without JavaScript)
canvas behind it, fixed, aria-hidden
one state:  progress 0..1, pointer, quality, reduced
one loop:   read state, smooth values, update, render
```

- **One source of truth.** Scroll gives one progress value. 3D, text and sound all read it. Two separate timelines drift apart.
- Smooth values independent of the frame rate: `value += (goal - value) * (1 - Math.exp(-speed * seconds))`.
- Each scene part knows its range, for example 0.2 to 0.4, and does nothing outside it.
- Render only when something changed.

## Loading

1. The HTML shows the name, the first sentence and a still picture at once. This is also the largest content for the speed measurement, so do not hide it behind a loader.
2. Load the engine and the first scene. Then the opening plays.
3. Load later parts while people read. Never wait for everything.
4. A counter shows real progress, or none is shown. Never a fake wait. If loading fails or takes over about 8 seconds, show the version without 3D.
5. Prepare materials before they are seen: `await renderer.compileAsync(scene, camera)`, and draw large pictures once. Otherwise the first scroll stops for a moment.

## Quality levels

Start in the middle. Measure the frame time over one second, then go down or up one step. Change slowly, not back and forth.

| | Low | Middle | High |
|---|---|---|---|
| Pixel ratio, at most | 1 | 1.5 | 2 |
| Shadows | Baked or none | One light | One light, softer |
| After-effects | None | One | Two or three |
| Particles | 10 percent | 40 percent | All |

The story stays the same on every level. No 3D at all when WebGL is missing, with data saving, or after the context was lost and did not come back.

## Reduced motion

A real design, not an empty page: still pictures of each part of the story, normal scrolling, soft fades. Offer a switch on the page too.

## Page changes

- Keep the canvas alive and change only the content, or use view transitions between normal pages.
- After a change: title, address, focus and screen reader message are right, and the browser's back button works.
- Remove old triggers before making new ones.

## Text on top of 3D

Enough contrast at every point of the scroll, not only in the best frame. A soft dark or light area behind it helps. Text stays selectable HTML. Text inside 3D is only decoration.

## Finishing details

Cursor and hover answer at once. Buttons feel pressed. The tab title, the icon, the 404 page and the link preview belong to the same world. Numbers and lines are aligned exactly. The end of the page is as good as the start.

## Search engines and people

Headings, links and texts are in the HTML. Every part can be reached with the keyboard. Menus and forms are normal ones. See `omni-seo` and `omni-accessibility`.

## Check

`omni-motion-check` on slow and mobile settings. A three year old Android phone. An iPhone in low power mode. No graphics card. Someone who has never seen it: do they know what it is about after 5 seconds, and what to do at the end?
