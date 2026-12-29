---
name: motion-check
description: How to test animation, scroll effects and 3D: frames, jumps, long tasks, reduced motion, weak phones, leaks and accessibility, with a script that measures in a real browser. Use before handing in anything that moves, and when something stutters.
---

# Motion check

An agent sees pictures, not movement. So measure, look at frames, and let the user judge the feeling.

## 1. Run the script

`scripts/motion-check.mjs` opens the page in a real browser, scrolls it, measures and saves pictures. It needs Playwright (`playwright` or `playwright-core`) in the project. Adding it is a new package, so ask first.

```
node <this skill>/scripts/motion-check.mjs http://localhost:3000 --out motion-report
```

| Option | Meaning |
|---|---|
| `--slow 4` | Slows the processor 4 times, close to a normal phone. The default |
| `--mobile` | Phone size with touch |
| `--channel chrome` | Uses the installed Chrome |
| `--click ".menu"` | Clicks this first, for menus and dialogs |

It reports: slow frames while scrolling, longest frame, layout jumps, long tasks, errors, moving parts under reduced motion, size of all files, and frames for your eyes. It reads your own page only and sends nothing anywhere.

**A slow test computer without a graphics card gives low numbers for 3D.** Then compare before and after, and test on a real phone.

## 2. Goals

| | Good | Must be fixed |
|---|---|---|
| Frames over 33 ms while scrolling | under 5 percent | over 15 percent |
| Longest single stop | under 100 ms | over 200 ms |
| Layout shift | under 0.1 | over 0.25 |
| Largest content visible (LCP) | under 2.5 s | over 4 s |
| Reaction to a click (INP) | under 200 ms | over 500 ms |
| First load, calm or rich | under about 1.5 MB | |
| First load, showcase | under about 3 MB before the first useful picture, the rest later | |

The last two rows are our own goals. The page speed goals are Google's, measured on real visitors at the 75th percentile.

## 3. Find the cause

| Sign | Look for |
|---|---|
| Purple or green bars in the performance panel | Animated size or position, reading sizes after writing styles |
| Fine on a laptop, bad on a phone | Large blur, shadows, `backdrop-filter`, too many layers, pixel ratio 3 |
| Stutters only the first time | Pictures decoded late, shaders compiled late |
| Gets worse with time | Listeners, triggers or 3D objects not removed |
| Jumps on scroll | Sizes of images missing, `vh` on phones, refresh missing |
| Blinks at the start | The start state is set by a late script |

`will-change` is a last step for one element, not for everything.

## 4. Check by hand

- Interrupt it: click twice, open and close quickly, press Escape, go back.
- Only with the keyboard: the focus is visible, goes into the dialog and back, hidden parts can not be reached.
- Reduced motion on: all content is there.
- JavaScript blocked: text is readable.
- Zoom 200 percent, phone turned, dark mode.
- Leave the page open for five minutes, change pages ten times: memory does not grow.

## 5. Report

Measured numbers, before and after. Pictures of start, middle and end. And one sentence for the user: what to look at and how it should feel. Never write "it is smooth" if nobody saw it move.
