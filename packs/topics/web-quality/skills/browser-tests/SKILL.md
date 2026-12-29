---
name: browser-tests
description: How to test websites in real browsers with Playwright: main paths, pictures before and after, accessibility, phones and tests that do not break by chance. Use for end-to-end tests and before releases.
---

# Browser tests

If the project has Cypress, Selenium or another tool, stay with it. Playwright is the suggestion for new ones. A new package is the user's decision.

## What to test

Five to fifteen paths that would hurt if they broke: register, log in, buy, pay, search, send, change, delete. Not every detail: small rules belong in unit tests.

## Write them so they last

```ts
test('a guest can order', async ({ page }) => {
  await page.goto('/product/oak-chair');
  await page.getByRole('button', { name: 'Add to cart' }).click();
  await page.getByRole('link', { name: 'Cart' }).click();
  await expect(page.getByRole('row', { name: 'Oak chair' })).toContainText('1');
});
```

- Find things like a person does: role, label, text. A `data-testid` only when nothing else fits. Never long CSS paths.
- `expect(...)` waits by itself. `waitForTimeout` is a mistake waiting to happen.
- Each test makes its own data and can run alone, in any order, at the same time as others.
- Log in once and save the state for the others. Never real accounts or live payments: use the test mode of the service, or answer the request in the test.
- Fix time, random numbers and animations when they matter: `page.clock`, `reducedMotion: 'reduce'`.

## Pictures before and after

`await expect(page).toHaveScreenshot()` for a few important pages. Make pictures on the same system each time (a container), hide parts that change, wait for fonts. Look at every difference before accepting it. Accepting all of them blindly makes the test useless.

## Also

- Accessibility: `@axe-core/playwright` on each main page.
- Sizes: one desktop, one phone. Browsers: Chromium, WebKit and Firefox before a release.
- Fail on errors in the console and on failed requests.

## A test that sometimes fails

Do not just repeat it. Open the trace (`trace: 'on-first-retry'`), find what was not ready, wait for that. A test that was switched off gets a task and a date.

## In the pipeline

Main paths on every change in a few minutes, the rest at night. Keep traces and pictures of failures. Never against the live system without permission.
