---
name: php-laravel
description: Traps and good habits for Laravel: mass assignment, Eloquent, queues, policies and upgrades. Use for Laravel 9 or newer.
---

# PHP and Laravel

Fits Laravel 9 or newer. Official: https://laravel.com/docs (pick the installed version)

## Habits

- Form Requests check the input **and** `authorize()`. Then use `$request->validated()`, never `$request->all()`.
- Set `$fillable` on models. An open model lets users set any field.
- Policies for "may this user do this to this record". Load through the owner: `$user->orders()->findOrFail($id)`.
- `with()` against one query per row. In development use `Model::preventLazyLoading()`.
- `{!! !!}` prints without escaping. Avoid it for user text.
- `env()` only inside config files. After `config:cache` it returns nothing elsewhere.
- Use `DB::transaction`, and `lockForUpdate()` for stock and balances.
- Start jobs with `afterCommit()` when they need saved data. Jobs carry ids, are safe to repeat, and have `$tries`, a time limit and a `failed()` method.
- Large lists: `chunkById` or `lazy()`.
- Never edit an old migration. The folder structure changed in Laravel 11, so follow the one present.

## Live system

`APP_DEBUG=false`, storage and `.env` not reachable from the web, scheduler and queue workers running and restarted after each release, `composer install --no-dev -o`.

## Check

`php artisan test`, Pint and Larastan if present, `composer audit`.

## Always

Check the exact installed version first and read the official guide for **that** version. The project's own style wins over this page. Changing a version or adding a library is the user's decision.
