---
name: accessibility
description: How to make websites and apps usable with keyboard, screen reader, zoom, low vision and motor limits, and how to test it. Use for every public product, and when accessibility law or an audit is mentioned.
---

# Accessibility

Goal: WCAG 2.2 level AA, unless the user's law or contract says otherwise. Many countries require it for public services and shops, for example the European Accessibility Act since June 2025. Which law applies is confirmed by the user, not by you.

## Build it in

1. **The right element first.** `button`, `a href`, `input` with `label`, `dialog`, `details`, `table`, headings in order, `nav`, `main`. A `div` with a click is a bug.
2. ARIA only when no element fits. Wrong ARIA is worse than none. Follow the patterns of the ARIA Authoring Practices guide exactly, including keys.
3. **Keyboard:** everything reachable, order like the page, focus always visible and not hidden by sticky bars, no traps. After opening a dialog focus goes in, after closing back.
4. **Names:** each control has one that matches its visible text. Icon buttons have `aria-label`.
5. **Colour:** text 4.5 to 1, large text 3 to 1, borders of fields and icons 3 to 1. Colour is never the only sign.
6. **Size:** touch areas at least 24 by 24 pixels, better 44. Works at 200 percent text and at 320 pixels width without sideways scrolling.
7. **Forms:** label always visible, error beside the field in words, linked with `aria-describedby`, focus on the first error. `autocomplete` set. No task that needs memory or a puzzle to log in, and pasting passwords is allowed.
8. **Changes** without a page load are announced: `role="status"` for messages, focus to the heading after a page change.
9. Dragging has another way with single clicks. Time limits can be extended.
10. Videos have captions, sound has a text.

## Test

| | Finds |
|---|---|
| axe in the browser tests | About a third to a half of the problems |
| Keyboard only, whole main path | Focus, order, traps |
| Screen reader: VoiceOver on Mac and iPhone, NVDA on Windows, TalkBack on Android | Names, order, announcements |
| 200 percent zoom, 320 pixels, high contrast mode, reduced motion | Layout |

An automatic test without errors does not mean accessible. Say what was tested by hand and what was not. Extra scripts that promise accessibility with one line do not fix the page. Do not add them.

Best proof: a person who uses these tools every day tries it.

## Report

Problem, who can not do what, where, the WCAG number, the fix. Blocking ones first.
