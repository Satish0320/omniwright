---
name: seo
description: How to make pages findable: crawling, indexing, titles, headings, addresses, structured data, sitemaps, redirects, and moving an old site without losing visitors. Use for every public website.
---

# Search engines

Official: https://developers.google.com/search/docs. Rules change, so check there. **Nobody can promise a place in the results.**

## First: can it be found at all?

1. Each page has its own address, answers with status 200, and is linked from another page with a normal `<a href>`.
2. The text is in the HTML that the server sends. Google can run JavaScript, later and not always, and many other services do not. Use server rendering or prepared pages for public content.
3. Nothing blocks it: `robots.txt`, `noindex`, login, a firewall against bots. `robots.txt` stops visiting, not showing. To keep a page out use `noindex` **and** let it be visited.
4. Test sites are protected by a password, or they appear in results. Remove their `noindex` when going live. This is the most common launch mistake.

## Every page

- `title`: unique, the main thing first, about 50 to 60 letters.
- `meta description`: honest reason to click, about 150 letters. It does not change the place.
- One `h1`, headings that say what follows.
- Short, readable, lasting address. One version only: `rel="canonical"`, and one of www or not, slash or not.
- Links with words that say where they go. Not "click here".
- Pictures with alt text and real file names.
- Lists over many pages: each has its own address. "Load more" needs links too. Filters can make endless addresses, so decide which may be found.
- Missing pages answer 404 or 410, not a friendly page with 200.

## Site

`sitemap.xml` with only good, canonical addresses and true `lastmod`. `robots.txt` with a link to it. Several languages: `hreflang` both ways, see `omni-languages-regions`.

## Structured data

JSON-LD that describes what is **visible** on the page. Use only kinds Google lists in its gallery, for example Organization, Breadcrumb, Article, Product, Local business, Event, Recipe, Video, Job posting, Q&A. As of December 2026 FAQ and How-to are not in the list. Test with the Rich Results Test. Invented reviews or stars are forbidden.

## Content

Write for people who have the question: first-hand knowledge, real pictures, facts with a date and an author. Many nearly equal pages made to catch searches count as spam, whether people or AI wrote them. Buying links too.

## Moving or rebuilding a site

The largest danger for an old site:

1. Before: save all addresses (sitemap, server logs, Search Console, a crawl) and the pages with most visitors.
2. Map each old address to its new one. Permanent redirect (301 or 308), directly, no chains, not all to the home page.
3. Keep titles, headings, texts and structured data of strong pages.
4. After: test every line of the map automatically, new sitemap, watch 404s and Search Console for weeks. Keep redirects for at least a year.

The user decides about the day and accepts that numbers can move for some weeks.

## Check

View the page source, not the inspector: is the text there? Then `site:` search, URL inspection in Search Console, a crawl of the whole site for errors, `omni-web-speed`.
