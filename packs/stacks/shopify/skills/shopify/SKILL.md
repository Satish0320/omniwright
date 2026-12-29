---
name: shopify
description: Traps and good habits for Shopify themes, apps and headless shops: Liquid, sections, metafields, checkout, Functions and API versions. Use when the project is a Shopify store or app.
---

# Shopify

Official: https://shopify.dev. Rules and API versions change every quarter, so check there. The store, plan and apps belong to the user.

## Theme, app or headless?

A normal theme fits most shops. Headless (Hydrogen) costs much more work and loses many apps and the visual editor. Suggest it only for a clear reason.

## Themes

- Work on a copy: `shopify theme dev`, then `shopify theme push --unpublished`. Never `--live` without permission. Editors change the live theme too: `shopify theme pull` first, or their work is lost.
- Sections and blocks with settings, so the owner can change texts and order. Clear names, good standard values.
- Own data in **metafields and metaobjects**, not in tags or hidden text.
- Output escaped: `{{ x | escape }}`, in scripts `{{ x | json }}`.
- Loops inside loops over products are slow. Page lists with `paginate`.
- Pictures: `image_url` with width and `image_tag` with `sizes`.
- Prices with `money` filters and the visitor's currency. Links with `routes`, or languages break.
- Cart by the Ajax API and section rendering. Buttons work with keyboard, and changes are announced.
- Each app may leave scripts behind. List them with their speed cost.

## Checkout

`checkout.liquid` and the Script Editor are gone: Shopify Scripts stopped on 30 June 2026. Discounts, delivery and payment rules are **Shopify Functions**. Changes on the page are checkout UI extensions, partly only on the Plus plan. Tracking through web pixels. An old shop that depended on Scripts: look whether discounts still work.

## Apps

GraphQL Admin API with a fixed version, renewed each quarter. Only needed rights. Webhooks: check the HMAC with the raw body, answer quickly, once only, compare each night. Privacy webhooks are required. Limits are counted by cost of the query: use bulk operations for much. App blocks in themes, no changes to theme files.

## Search

Product data, canonical, redirects when addresses change, see `omni-local-shop-seo`.

## Check

`shopify theme check`, phone, cart with discount, two currencies, sold out, test order with the test payment. Real orders are made by the user.
