---
name: ruby-rails
description: Traps and good habits for Ruby on Rails: strong parameters, Active Record, jobs, safe migrations and upgrades. Use for Rails 6 or newer.
---

# Ruby on Rails

Fits Rails 6 or newer. Official: https://guides.rubyonrails.org (pick the installed version)

## Habits

- Follow Rails' own way before adding a library or a pattern.
- Strong parameters list exact fields. Never `permit!`.
- Load through the owner: `current_user.orders.find(params[:id])`.
- `includes` or `preload` against one query per row. `strict_loading` helps to find them.
- A uniqueness validation alone does not stop two requests at once. Add a unique index.
- Callbacks only for the record itself. Emails, payments and other records belong in a plain object that is called on purpose.
- Start jobs from `after_commit`. They are safe to repeat and carry ids.
- `find_each` for many rows. `update_all` and `delete_all` skip validations and callbacks.
- `Time.current` and `Date.current`, not `Time.now`.
- `raw` and `html_safe` never on user text. No user text inside `where("...")`.

## Migrations on a live system

Add an index with `algorithm: :concurrently` and `disable_ddl_transaction!` on PostgreSQL. Remove a column in two releases: first `ignored_columns`, then the migration. Fill data in a separate job, not in the migration.

## Check

The project's tests (`bin/rails test` or `bundle exec rspec`), `rubocop`, `brakeman`, `bundler-audit`.

## Always

Check the exact installed version first and read the official guide for **that** version. The project's own style wins over this page. Changing a version or adding a library is the user's decision.
