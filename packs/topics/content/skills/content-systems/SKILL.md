---
name: content-systems
description: How to let editors change texts, pictures and pages without a developer: choosing a CMS, modelling content, preview, rights, publishing and moving content. Use for blogs, company sites, magazines and shops with much content.
---

# Content systems

## User decides

Who edits, how often, how good with computers? Which content changes: only news, or whole pages? Languages, approval steps, price, own server or service?

| Situation | Fits |
|---|---|
| Developer edits, few changes | Files in git (Markdown) |
| Editors want one ready system | WordPress |
| Modern site, content for web and app | Headless: Sanity, Contentful, Storyblok, Strapi, Payload, Directus |
| Drag blocks on the page | Storyblok, Builder, WordPress blocks |

Let the real editor try two systems for half an hour before deciding.

## Model the content

- By meaning, not by look: `Event(title, date, place, price)`, not `BlueBoxWithTwoTexts`.
- Short fixed list of blocks for free pages: text, picture, quote, cards, question, call to action. Editors choose content, the design system chooses the look. No colour pickers.
- Shared things (author, place, opening hours) once, linked.
- Help text, limits and examples at each field. Required alt text.
- Address, title and description for search are separate fields with good automatic values. Changing an address makes a redirect.

## On the site

- Pages are prepared and renewed by a webhook after publishing, checked by signature. Editors see the change within a minute, or they call you.
- **Preview** of unpublished content, only for logged-in editors.
- Works when fields are empty, very long, or a linked thing was deleted.
- The CMS can be down without the site being down.
- Rich text is shown by known parts, not as raw HTML.
- Keys for reading and writing are separate. Writing keys only on the server.

## Work

Roles, draft, check, publish at a time, history with undo. Changes of the model are code, tested and moved from test to live. Backup outside the provider: an export each week, tried once.

## Moving old content

Export, map, clean, script that can run again, pictures too, compare numbers, redirects. See `omni-data-migration`. Ask which old pages are still needed: often half can go.

## Check

The editor makes an event, changes it, publishes, undoes, without help. Watch where they stop. Then write a one-page guide with pictures.
