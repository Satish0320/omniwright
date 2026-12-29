---
name: mongodb
description: Traps and good habits for MongoDB: document design, indexes, validation and safe changes. Use for work on MongoDB.
---

# MongoDB

Official: https://www.mongodb.com/docs. MongoDB also publishes skills at https://github.com/mongodb/agent-skills

## Design

- Design for how data is read. What is read together is stored together.
- **Put inside** the document: small lists that belong to one parent. **Refer** to another document: lists that grow without limit, or things used in many places.
- No list that grows forever. A document may have at most 16 MB, and large ones are slow long before.
- Copy a field for speed only when someone keeps the copies correct.
- Many relations and strict rules between them? Then a relational database may fit better. Tell the user.

## Rules

- Add a `$jsonSchema` validator. Mongoose checks only what goes through Mongoose.
- A unique index protects against doubles. A check in code does not.
- Changing one document is always all or nothing. Several documents need a transaction and a replica set.
- Use `Decimal128` or whole smallest units for money.

## Queries

- Index order: equals, sort, range. Check with `explain("executionStats")`: read and returned documents should be close.
- Filter with `$match` at the start of a pipeline.
- `$lookup` for every row of a large list is slow.
- Mongoose: `lean()` for reading only. Turn `autoIndex` off on live systems.

## Safety

User input can contain operators such as `{"$gt": ""}`. Check that a value is text before using it in a filter. Never use `$where` with input. Turn on login and network limits. Several databases leaked because they were open.

## Changing old documents

Add a `schemaVersion` field. New code reads both forms, old documents are changed in groups, then the old form is removed.

## Always

Check the exact installed version first and read the official guide for **that** version. The project's own style wins over this page. Changing a version or adding a library is the user's decision.
