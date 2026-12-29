---
name: charts-tables
description: How to show numbers as charts, dashboards and large tables that are honest, readable, fast and usable by everyone. Use for reports, dashboards and data grids.
---

# Charts and tables

## First the question

What should someone decide after looking? One question for each chart, its answer as the title: "Orders fell after the price change". Three to seven things on a dashboard, the most important at the top left. More belongs behind a click.

| Question | Form |
|---|---|
| One number now | Number, with comparison and period |
| Over time | Line |
| Compare things | Bars lying, sorted |
| Parts of a whole | Stacked bar. Pie only for 2 to 4 parts |
| Relation | Points |
| Look up exact values | Table |

## Honest

- Bars start at 0. Lines may not, but say so.
- No two different scales in one chart, no 3D.
- Unit, period, time zone, last update and source are visible. The running day or month is marked as not finished.
- "No data" is not 0.
- Define each number once ("active customer = paid in the last 30 days"), calculate it in one place. Two dashboards with different numbers lose all trust.

## For everyone

Name lines directly instead of a legend. Colours that differ for colour-blind people, plus form or text. Enough contrast in dark mode. A table with the same data, or a text summary. Works on touch, not only by hover.

## Library

What the project has. New: Recharts, Chart.js, ECharts for much, D3 or Visx for special ones. The user decides about new packages. Above some thousand points use canvas and combine points on the server.

## Large tables

- Paging, sorting and filtering on the **server**. Draw only visible rows (TanStack Virtual) above some hundred.
- Numbers to the right, same decimals, digits of equal width (`tabular-nums`). Text to the left.
- Head stays, first column stays. Columns can be chosen, choice is remembered.
- Real `table` element, sort state with `aria-sort`. A grid like a spreadsheet: a ready component (AG Grid, TanStack), because keyboard, copy and paste are hard.

## Speed

Do not calculate large sums for each visit: prepared tables with "as of 10:05". See `omni-data-pipelines`.

## Check

Compare three numbers by hand with the database. Empty, one value, negative, huge, missing days, change of clocks, printing, phone.
