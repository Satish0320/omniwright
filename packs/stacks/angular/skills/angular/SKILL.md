---
name: angular
description: Traps and good habits for modern Angular: standalone components, signals, RxJS, forms and change detection. Use when the project uses Angular 15 or newer.
---

# Angular

Fits Angular 15 or newer. Official: https://angular.dev

| Version | Notes |
|---|---|
| 15, 16 | Standalone components exist. `*ngIf`, `*ngFor`. Signals only as a preview in 16 |
| 17 and newer | `@if`, `@for` with required `track`, deferred loading |
| 19 and newer | Standalone is the default, so NgModule parts need `standalone: false` |

## Habits

- Follow what the project does: modules or standalone. Move one feature at a time, only when asked, with `ng generate` migrations.
- `computed()` for values made from signals. `effect()` only for things outside, not to copy one signal to another.
- End every subscription: `async` pipe, `takeUntilDestroyed()` or `toSignal()`.
- Pick the right operator: `switchMap` for search, `concatMap` for saving in order, `exhaustMap` for a submit button, `mergeMap` when order does not matter.
- Do not subscribe inside a subscribe.
- `OnPush` components update when an input gets a new object, not when it is changed inside.
- Use typed reactive forms for anything larger than one field.
- Login headers and error handling belong in one interceptor. Guards help the user, the server protects the data.
- Do not use `bypassSecurityTrust...` with user text.
- Load feature routes only when needed.

## Check

`ng build` with production settings, `ng test`, strict templates on. Use `ng update` for upgrades, one major version at a time.

## Always

Check the exact installed version first and read the official guide for **that** version. The project's own style wins over this page. Changing a version or adding a library is the user's decision.
