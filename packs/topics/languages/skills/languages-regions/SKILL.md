---
name: languages-regions
description: How to build products in several languages and countries: texts, plurals, dates, money, right-to-left, addresses, fonts, search and translation work. Use when more than one language or country is planned, even later.
---

# Languages and regions

## User decides

Which languages and countries, now and later? Who translates and who checks? Same content everywhere? Domain, folder or subdomain? Suggest folders (`/de/`): simple and good for search.

## Texts

- No text in the code. Keys by meaning (`cart.empty.title`), with a note for translators and a picture.
- Whole sentences with places: `"{name} invited you"`. Never glue pieces together, because word order differs.
- Plurals by rules of the language with ICU MessageFormat. English has 2 forms, Arabic 6, Polish 4. Never add "s".
- German and Finnish need about 30 percent more room, Chinese less. Test with a false language that makes texts longer: `[!!! Šéttîngš !!!]`.
- Missing text: fallback language and a note in the log, never the key.

## Numbers, dates, money

Use `Intl` in the browser and the matching library on the server. Language and region are two things: English in India writes ₹12,34,567. Currency follows the price, not the language. Names of people have no fixed first and last part. Addresses and phone numbers differ: save phones as `+91...`.

## Right-to-left

`<html lang="ar" dir="rtl">`, logical CSS (`margin-inline-start`). Arrows and progress turn, logos, clocks, play buttons and phone numbers do not. Mixed text: `<bdi>` or `dir="auto"`.

## Letters

Fonts with the needed letters, loaded only for that language. More line height for Hindi, Thai and Arabic. No letter spacing in Arabic or Hindi, because letters are connected. Do not cut text by number of letters in the middle of a sign: `Intl.Segmenter`. Sort with `Intl.Collator`.

## Which language

From the address, then the saved choice, then the browser. Never force by country of the connection. A switch with names in their own language ("Deutsch", "हिन्दी"), no flags, stays on the same page.

## Search engines

Own address for each language, `hreflang` in both directions plus `x-default`, translated titles and addresses, `lang` set.

## Translating

Machine first and a person after is fine if the user agrees. Law, health, safety and prices always need a person who speaks the language. Say which texts nobody has checked.

## Check

False language, longest language, Arabic, Hindi, numbers 0, 1, 2, 5, 21, mails and PDFs too.
