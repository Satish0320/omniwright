---
name: media-motion
description: How to use Lottie, Rive, moving SVG, canvas, background video and sound on websites without hurting speed or people. Use for illustrations, icons, loaders, films and audio.
---

# Lottie, Rive, SVG, canvas, video and sound

| Need | Use | Watch out |
|---|---|---|
| Icon draws itself, small change | SVG with CSS or GSAP | Keep `viewBox`, few points |
| Illustration made by a motion designer | Lottie (`.lottie` file) | Player and file size, effects that are not supported |
| Character or button that reacts to states | Rive | Player loads a WebAssembly file |
| Hundreds of moving points, drawing | Canvas 2D, or WebGL above a few thousand | Screen readers see nothing |
| Real film | Video | Data use, autoplay rules |

## SVG

- Draw a line: `pathLength="1"`, `stroke-dasharray: 1`, animate `stroke-dashoffset` from 1 to 0.
- Set `transform-box: fill-box; transform-origin: center`, or it turns around the corner of the picture.
- Clean files with SVGO, but keep ids that are animated. Never insert an SVG from a user without cleaning it: it can contain scripts.

## Lottie and Rive

- Load the player only when the animation is near the screen. Pause outside.
- Ask the designer for: no pictures inside, no expressions, text as shapes or the real font, one file under about 100 KB.
- For reduced motion show the last or best frame.
- Check who owns the file. Free libraries have different licences.

## Canvas

- Size it by `devicePixelRatio`, at most 2. Set the size only when it changes.
- Time-based movement, not frame-based: a 120 Hz screen must not run twice as fast. Limit the step after a hidden tab.
- One `requestAnimationFrame` loop for the page. Stop it when hidden.
- Give the canvas a text description, or `aria-hidden="true"` when it is only decoration.

## Background video

```html
<video autoplay muted loop playsinline poster="hero.avif" preload="metadata" width="1920" height="1080">
  <source src="hero.av1.mp4" type='video/mp4; codecs="av01.0.05M.08"'>
  <source src="hero.mp4" type="video/mp4">
</video>
```

- `muted` and `playsinline` are needed for autoplay on phones. Low power mode can still refuse: the poster must look finished.
- 5 to 10 seconds, no sound track, a few MB at most, smaller file for phones.
- A pause button. No video for reduced motion or data saving.
- Speech needs captions.

## Sound

- Off until the user turns it on. Browsers block sound before the first click anyway, so start or resume the `AudioContext` in that click.
- A clear button that shows its state, and remember the choice.
- Short files, quiet, stop when the tab is hidden. Nothing important only as sound.
- Rights: music needs a licence for websites. A licence for videos is often not enough.

## Check

Size of what is loaded, processor use when nothing happens (should be near zero), battery phone, reduced motion, no sound, slow connection.
