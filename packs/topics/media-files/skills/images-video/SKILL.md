---
name: images-video
description: How to deliver pictures and video fast: formats, sizes, lazy loading, image services, streaming, captions and players. Use for galleries, product pictures, courses and film.
---

# Pictures and video

## Pictures

```html
<img src="/img/chair-800.avif" srcset="/img/chair-400.avif 400w, /img/chair-800.avif 800w, /img/chair-1600.avif 1600w"
     sizes="(min-width: 60rem) 33vw, 100vw" width="800" height="600" alt="Oak chair by a window" loading="lazy" decoding="async">
```

- `sizes` says how wide it is shown. Wrong or missing, and phones load the largest one.
- The main picture of the first screen: no `lazy`, `fetchpriority="high"`.
- AVIF or WebP with quality 50 to 75, look at skin, sky and text. PNG only for few colours, SVG for drawings.
- Make sizes at upload, in the build, or by a service (framework, CDN, imgproxy). With a service allow only fixed sizes or signed addresses, or strangers make you pay for millions.
- Keep the original, private. Turn by its rotation mark, then remove the hidden data.
- Changed picture, new address. Then it can be cached for a year.

## Video

- Short and silent: MP4 file, see `omni-media-motion`.
- Longer: streaming in several qualities (HLS). Suggest a service (Mux, Cloudflare Stream, Bunny, YouTube or Vimeo). Making and delivering it yourself costs work and data. Compare price, ads, privacy and place of data.
- Embedded players load a lot and set cookies. Show a picture first, load the player on click.
- Work in the background: uploaded, converting, ready, failed. Say it to the person.
- Private videos: signed addresses that expire. Nothing prevents filming the screen: say it honestly.

## For everyone

Captions for speech, a text for sound, description where the picture alone tells something. Keyboard control. No autoplay with sound. Subtitles made by a machine need a human look.

## Gallery

Real links to each picture, arrow keys, swipe, Escape, focus comes back, neighbours loaded ahead, zoom.

## Check

Network panel on a phone size: is each file about as large as shown? Slow connection, broken picture, 200 pictures, tall and very wide pictures.
