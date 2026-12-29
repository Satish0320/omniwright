---
name: web-speed
description: How to make web pages load, react and stay stable: images, fonts, scripts, server, caching, and measuring with real visitors. Use for slow pages, Core Web Vitals, or before a launch.
---

# Web speed

General method: `omni-performance`. This page is about pages in the browser.

## Goals

Google's numbers for real visitors, three of four visits: largest content visible (LCP) within 2.5 s, reaction to input (INP) within 200 ms, layout shift (CLS) at most 0.1.

A test on your computer is a hint, real visitors are the truth. With no data yet, use Lighthouse on phone settings, three runs, the middle one. Never promise a score of 100, and never make a page worse for people to get it.

## LCP: four parts

1. **Server answer slow** (over about 0.8 s): cache the page, prepare it ahead, move it closer to people.
2. **The main picture is found late:** it must be in the HTML as `<img>`, not a CSS background or added by a script. `fetchpriority="high"`, never `loading="lazy"` for it.
3. **It is large:** AVIF or WebP, right width with `srcset` and `sizes`.
4. **Something blocks painting:** render-blocking styles and scripts, a loader screen, a font without `font-display`, an entrance animation from invisible.

## INP

Long scripts block taps. Split work over 50 ms, load parts only when needed, show an answer first and calculate then, keep the number of elements low, use lists that draw only what is visible. Outside scripts (chat, ads, trackers) are often the largest cost: list each one with its size and owner, and ask the user which are still needed.

## CLS

Width and height on pictures, videos and frames. Space reserved for banners and ads. Messages do not push the page down. Fallback font with `size-adjust`. Animate with `transform`.

## Loading order

- `preconnect` for one or two important other servers. `preload` only for the font and picture seen first.
- Scripts with `defer` or `type="module"`. Below the first screen: `loading="lazy"`.
- Files with a hash in the name: cache for a year, `immutable`. The HTML: short or always checked.
- Brotli or zstd compression, HTTP/2 or 3.
- Fonts: WOFF2, only the needed letters, two files at most, from the own server.
- Do not block the browser's back cache: no `unload` listeners, careful with `Cache-Control: no-store`.
- Next pages can be prepared with speculation rules. Browsers without them ignore it. Never for pages that change something when opened.

## Keep it

Limits in the build: for example 170 KB of compressed JavaScript for a page. Lighthouse or a size check on every change. Real visitor data with the `web-vitals` library or Search Console.

## Report

Before and after, same page, same settings, phone.
