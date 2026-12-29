---
name: admin-panels
description: How to build internal tools for staff: lists, editing, bulk actions, rights, records of changes and safe dangerous actions. Use for back offices, moderation, support and settings.
---

# Admin panels

## Build or take

Ask first. Django admin, Laravel Filament, Rails tools, Refine, React-admin, Retool or Directus can save weeks. Own building pays off when staff use it all day in a special way.

## Look at the work

Which five things do staff do most? How often, how fast, on what screen? Watch or ask one person. Build those five well. Data tables for every database table are not an admin panel.

## Lists

Search, filters and order in the address, saved views, 25 to 100 rows, columns that matter, state in words with colour, link to the detail in a new tab, empty and error states. See `omni-charts-tables`.

## Detail page

What is it, state, history, connected things, allowed next steps. A support person answers a call with this one page.

## Dangerous actions

- Say what will happen in numbers: "Refund 49.00 EUR to Ana Silva". Button with the same words.
- Undo is better than a question. For things that can not come back: type the name, or a second person approves above a limit the user sets.
- Bulk: show the number and some examples, run in the background, report each failure, can be stopped.
- Reason as a field for corrections.

## Safety

- Own login rules: second step for all staff, short sessions, perhaps only from the company network. Not findable by search engines.
- Roles by job. Hide personal data that a job does not need.
- **Record of changes:** who, when, what, before, after, why. Nobody can change it here.
- "Log in as customer": see `omni-teams-roles`.
- The panel uses the same business rules as the product. Never write to tables around them.

## Two people at once

Save with a version number. "Changed by Lea 2 minutes ago" with both values, never silently overwrite.

## Check

Each role by the table of rights. Two people editing the same thing. 100,000 rows. Slow network and double click. Whole work with the keyboard.
