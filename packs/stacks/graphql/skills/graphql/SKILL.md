---
name: graphql
description: Traps and good habits for GraphQL: schema design, access per field, batching, limits and safe changes. Use when the project uses GraphQL.
---

# GraphQL

Official: https://graphql.org/learn

## Schema

- Describe the business, not the database tables.
- A field is nullable unless it can always be given. One failing non-null field removes its whole parent.
- Changes take one `input` and return a result with the changed thing and a list of expected problems. Unexpected ones go to `errors`.
- Lists that can grow use connections with a cursor and a maximum.
- Never remove or rename at once. Add the new field, mark the old one `@deprecated`, measure its use, then remove.

## Server

- **One query per row** is the normal failure. Use a DataLoader, made new for every request, so nobody sees another user's data.
- Check access in the business layer for each thing, not only at the entry. The same record can be reached by many paths.
- Limit depth, cost, number of aliases, size and time. For your own apps allow only known queries.
- Turning off introspection hides little. It is not protection.
- Give short error messages to the outside and write the details to the log.
- Uploads are simpler and safer with a signed link than through GraphQL.

## Client

- Ask only for the fields of this part. Keep a fragment next to the component that uses it.
- Always ask for `id`, or the saved copy can not be updated.
- After a change, say what in the saved copy must be refreshed.
- An answer with status 200 can still contain `errors`. Handle both.

## Check

Compare the schema with the old one for breaking changes in the pipeline. Generate types from it. Test access for each type as a stranger.

## Always

Check the exact installed version first and read the official guide for **that** version. The project's own style wins over this page. Changing a version or adding a library is the user's decision.
