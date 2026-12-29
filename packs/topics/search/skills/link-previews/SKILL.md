---
name: link-previews
description: How to make links look right when shared in WhatsApp, iMessage, Slack, LinkedIn, X or Facebook, with titles, pictures and icons. Use for every public page that people share.
---

# Link previews

Most of these services read only the HTML the server sends. They do not run JavaScript.

```html
<title>Oak chair, handmade | Northwood</title>
<meta name="description" content="Solid oak, built to order in 3 weeks.">
<meta property="og:title" content="Oak chair, handmade">
<meta property="og:description" content="Solid oak, built to order in 3 weeks.">
<meta property="og:type" content="website">
<meta property="og:url" content="https://example.com/chairs/oak">
<meta property="og:image" content="https://example.com/og/oak-chair.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Light oak chair in a workshop">
<meta name="twitter:card" content="summary_large_image">
```

## Rules

- Picture 1200 by 630, JPG or PNG, full address with https. Keep it under about 300 KB, because WhatsApp often drops larger ones.
- Important things in the middle: some apps cut a square. Text large enough for a phone, a few words.
- Every page its own title and picture. For many pages make the picture from a template on the server, and save the result.
- The picture must be reachable without login and not blocked for bots.
- Private pages show a general preview without names or contents.
- Icons: SVG favicon, `apple-touch-icon` 180 by 180, `theme-color`.

## Old preview stays

The services save it for days. Use the maker's test page (for example Facebook Sharing Debugger, LinkedIn Post Inspector) to renew it, or give the picture a new file name.

## Check

`curl -s <address> | grep og:` shows the tags in the raw HTML. Then send the link to yourself in the three apps the user's customers really use, and take pictures as proof.
