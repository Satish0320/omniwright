---
name: web-games
description: Traps and good habits for browser games: loop, input, sound, scaling, saving, speed and fair play. Use for 2D or 3D games in the browser and playful parts of websites.
---

# Browser games

## User decides

Idea in one sentence, for whom, how long one round is, devices, one or many players, how it earns money. Then a **grey playable version** in the first days: is it fun with rectangles? Pictures and levels come after.

| Kind | Tool |
|---|---|
| Small, 2D | Canvas without a library, or Kaplay |
| 2D game | Phaser (version 3 and 4 differ, read the right guide), PixiJS for drawing only |
| 3D | Three.js (`three-d` pack), Babylon.js, PlayCanvas |
| Larger, also for shops | Godot, Unity: big download in the browser |

## Loop

Game rules in fixed steps (for example 60 a second), drawing as often as the screen can:

```js
let last = performance.now(), rest = 0; const STEP = 1 / 60;
function frame(now) {
  rest += Math.min(0.25, (now - last) / 1000); last = now;
  while (rest >= STEP) { update(STEP); rest -= STEP; }
  draw(rest / STEP);
  requestAnimationFrame(frame);
}
requestAnimationFrame(frame);
```

Without it the game runs twice as fast on a 120 Hz screen. Pause when the tab is hidden.

## Feel

Answer to input within a frame or two. Small forgiveness: jump shortly after the edge, press shortly before landing. Every important action has picture, sound and a small movement. Screen shake can be turned off.

## Input

Keyboard by place (`event.code`), so other keyboards work. Touch: large areas at the edges, no scrolling or zoom while playing. Controller. All keys can be changed. Released keys when the window loses focus.

## Technique

Reuse objects instead of making new ones (shots, particles). Sprites in atlases. Sound in one file, starts after the first click, with volume and mute. Fixed game size, scaled to the screen, black edges or more view. Loading with progress, first level small.

## Saving and fairness

Save version with the data. Browser storage can vanish: offer an account or export. Points from the browser can be faked: with prizes the server plays the inputs again or decides everything. Several players: the server is the truth. Chance for money is gambling in many countries: the user needs legal advice. Children: no pressure to buy.

## For everyone

Pause anywhere, slower mode, readable text, not only colour, subtitles, no strong flashing.

## Check

New player without explanation: what do they do in the first 30 seconds? Weak phone, 120 Hz, lost focus, full storage, an hour of play without growing memory.
