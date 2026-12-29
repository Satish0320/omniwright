---
name: ai-search
description: How to be understood and quoted by AI answers such as Google AI Overviews, ChatGPT, Perplexity and Copilot (also called AEO or GEO), without useless tricks. Use when the user mentions AEO, GEO, AI answers or AI visibility.
---

# AI answers

**Honest start:** for Google this is normal search work. Its guide says that special AI files, `llms.txt`, cutting text into small pieces, rewriting for AI and special markup are not needed. A page must be indexed and allowed to show a snippet. So do `omni-seo` first. Source: https://developers.google.com/search/docs/fundamentals/ai-optimization-guide

## What helps

1. **Something only you know:** own data, tests, prices, pictures, experience. Copies of common knowledge give no reason to name you.
2. **A clear answer near the question.** Heading asks or names it, the next one or two sentences answer it completely, details follow. It helps people too.
3. **Facts that can be checked:** number, unit, date, source, author with real background.
4. **One clear identity:** same name, description, address and links everywhere: site, profiles, directories. Organization data on the home page, `sameAs` to real profiles.
5. **Fresh:** a visible date of the last real change.
6. **Named by others** because it is good. Never fake mentions or reviews.

## Who may read the site

A decision for the user, because reading for search and reading for training are different things:

| Name in `robots.txt` | For |
|---|---|
| `Googlebot` | Google Search, including its AI answers |
| `Google-Extended` | Use for Gemini. Not needed for Search |
| `OAI-SearchBot` | Being shown in ChatGPT search |
| `GPTBot` | OpenAI training |
| `Claude-SearchBot` / `ClaudeBot` | Claude's search / training |
| `PerplexityBot` | Perplexity's index |

Names change: check each maker's page. Look at the firewall as well. Many block all bots by default. `nosnippet` and `max-snippet` limit what may be shown, also in Google's AI answers.

`llms.txt` does no harm and can help tools that read developer documentation. Do not sell it to the user as visibility.

## Measure

Write 10 to 20 real questions of customers. Ask them in the important assistants once a month, note: named, quoted, right? Answers differ each time, so compare trends, not single results. In analytics look at visits from these assistants, and at searches for the brand.

Wrong facts about the company in answers: correct them at the source pages first.

## Say clearly

No one can guarantee being quoted. Tools and agencies that promise it are guessing.
