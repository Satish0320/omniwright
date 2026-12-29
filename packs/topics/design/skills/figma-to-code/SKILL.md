---
name: figma-to-code
description: How to turn designs from Figma or pictures into working screens that match, adapt to every size and use the project's own components. Use when the user has a design file, a link or a screenshot.
---

# From design to code

## Get it right

- With a Figma connection (MCP server) in the AI tool, read the frame, variables and components directly. Without one ask for: the frames as pictures, colours, type, spacing, and the icons as SVG. Never ask for a password.
- A picture of someone else's site is only a direction. Do not copy its brand, pictures or texts.

## Before code

1. List what the design does **not** show: phone and tablet, hover, focus, loading, empty, error, long texts, many items, dark. Ask the user together with a suggestion.
2. Match each part to an existing component and token. New ones only when nothing fits.
3. Say where the design would hurt people: low contrast, tiny touch areas, text inside pictures. Suggest the smallest change.

## Build

- Layout with flex and grid from the meaning, not with fixed positions copied from the file. Widths in the design are one example, not a rule.
- Real text, real headings, real buttons and links.
- Auto layout in Figma means gap and padding. "Fill" is `flex: 1`, "Hug" is the natural size.
- Letter spacing in Figma is in percent: 2 percent is `0.02em`. Line height as a number without unit.
- Export pictures at two or three sizes in AVIF or WebP. Icons as SVG with `currentColor`.
- Use the font files the user has a licence for.

## Compare

Same width as the design, picture beside picture, then on top of each other. Differences of a few pixels in text come from the browser and are fine. Wrong sizes, colours, order or gaps are not. Then test the widths the design did not show.

Report: what matches, what was changed and why, what is still open.
