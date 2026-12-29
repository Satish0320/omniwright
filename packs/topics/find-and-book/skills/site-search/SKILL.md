---
name: site-search
description: How to build search inside a product: database or search engine, typing errors, ranking, filters, suggestions, rights and keeping it fresh. Use when people must find things in larger amounts.
---

# Search inside the product

## Choose

| Amount and wish | Use |
|---|---|
| Up to some 10,000 things, simple | The database: Postgres full text with `pg_trgm` for typing errors |
| Fast suggestions, typing errors, filters, shops | Typesense, Meilisearch, Algolia |
| Millions, logs, own ranking | OpenSearch, Elasticsearch |
| "Something like this", questions in own words | Meaning-based (vectors) **together with** words, see `omni-ai-features` |

Start with the database. A second system must be kept equal for ever.

## Collect real searches first

Ask for 20 to 50 things people look for, and what should come first. This list is the test. Without it "better" is only a feeling.

## Keep it equal

The database is the truth. Changes go through a queue to the index, not from the page. Deleting too. One command builds everything new beside the old index and then switches. Check once a day: same number?

## Ranking

Exact name, start of the name, name, other fields, then popularity and date. Number codes and short words need an exact field. Languages differ: word stems, joined words in German, no spaces in Thai and Japanese, letters without accents. Synonyms from real searches without a result.

## Rights

Filter by rights **inside** the query, on the server. Not after it: then numbers and suggestions leak. Browser keys may only search, and only allowed data.

## On the screen

- Results while typing after about 150 ms, old answers are thrown away.
- Suggestions by keyboard, with the ARIA combobox pattern.
- Search and filters are in the address, so back and sharing work.
- Marked words are escaped text.
- Filters show numbers and can be removed one by one.
- **No result:** correct the word, show near things, offer a way out.

## Measure

Searches without result, searches without click, place of the clicked result. Look at the list each week. No private data in it.

## Check

The list of real searches, typing errors, accents, one letter, 200 letters, `%` and quotes, deleted thing, thing without right.
