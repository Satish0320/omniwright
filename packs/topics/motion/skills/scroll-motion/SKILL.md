---
name: scroll-motion
description: How to build scroll effects that stay smooth: reveals, pinned stories, parallax, sideways sections, image sequences, text reveals and smooth scrolling. Use for anything tied to scrolling.
---

# Scroll motion

## Choose the method

| Wish | First choice |
|---|---|
| Fade or slide in once | `IntersectionObserver` that adds a class, or `animation-timeline: view()` |
| Progress bar, parallax, simple link to scroll | Scroll-driven CSS |
| A part stays while the story changes | `position: sticky` in a tall wrapper, progress from scroll. GSAP ScrollTrigger when there are many steps |
| Sideways section | Sticky wrapper and `translateX`, or GSAP `containerAnimation` |
| 3D follows scroll | One progress value from 0 to 1 drives the scene |
| Film controlled by scroll | Image sequence on a canvas |

## Sticky story without a library

```html
<section class="story" style="height: 400vh">
  <div class="stage" style="position: sticky; top: 0; height: 100svh; overflow: clip"></div>
</section>
```

```js
const story = document.querySelector('.story');
let ticking = false;
function read() {
  ticking = false;
  const r = story.getBoundingClientRect();
  const p = Math.min(1, Math.max(0, -r.top / (r.height - innerHeight)));
  render(p); // only transform and opacity
}
addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(read); } }, { passive: true });
```

Why it breaks: a parent with `overflow: hidden` or `auto` stops `sticky`. Use `overflow: clip`. On phones use `svh` or `lvh`, not `vh`, or the stage jumps when the address bar moves.

## Scroll-driven CSS

```css
@media (prefers-reduced-motion: no-preference) {
  @supports (animation-timeline: view()) {
    .reveal { animation: rise linear both; animation-timeline: view(); animation-range: entry 10% cover 35%; }
  }
}
@keyframes rise { from { opacity: 0; transform: translateY(24px); } }
```

Write `animation-timeline` after the `animation` shorthand, because the shorthand resets it. Without support the content is simply visible.

## GSAP ScrollTrigger

Details are in `omni-gsap-scrolltrigger`. The traps that cost the most time:

- Fonts and images change heights after the start: call `ScrollTrigger.refresh()` when they are loaded, and give images a width and height.
- Create triggers from top to bottom of the page.
- Never animate the pinned element itself, only its children.
- Remove everything on page change: `ctx.revert()` or `useGSAP`.

## Image sequence

Draw on one canvas. 60 to 150 frames, WebP or AVIF, sized for the screen, a smaller set for phones. Load the first frame at once, then every 8th, then the rest. Decode before drawing with `createImageBitmap`. Often a short video is smaller and good enough, but jumping to exact places in a video needs many key frames and stutters on some phones.

## Smooth scrolling libraries

They change how the page feels, so the user decides. Suggest one only for showcase parts. With Lenis:

- One loop only: drive it from the same ticker as GSAP or Three.js, and call `ScrollTrigger.update` on its scroll event.
- Off for reduced motion. Native scrolling on touch screens is usually better.
- Test keyboard, find in page, links to a part of the page, browser back, and scrolling inside dialogs. Mark inner scroll areas as excluded.

Never slow down or take over scrolling so that people can not leave a part.

## Rhythm

One idea for each screen height. Leave quiet parts between strong ones. Text stands still long enough to read: about 100 to 150 percent of the screen height for each step. Not every section fades up, because that is what every template does.

## Check

Fast flick, slow scroll, scroll back up, reload in the middle, turn the phone, resize, a link into the middle, zoom to 200 percent. No jumping, no empty stage, nothing stuck.
