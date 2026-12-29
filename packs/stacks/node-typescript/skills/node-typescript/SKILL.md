---
name: node-typescript
description: Traps and good habits for Node.js and TypeScript servers with Express, Fastify, NestJS and others. Use for server code in JavaScript or TypeScript.
---

# Node.js and TypeScript servers

Official: https://nodejs.org/docs and https://www.typescriptlang.org/docs

## TypeScript

- `strict` on for new projects. In an old one do not turn it on for everything at once.
- Types vanish at run time. Check outside data with a schema library and get the type from the schema.
- Use `unknown` for outside data, not `any`. Avoid `as` to silence an error.
- Know the module kind (`"type"` in package.json, `module` in tsconfig) before adding an import.

## Server

- **Express 4 does not catch errors from async handlers.** Pass them to `next` or use a wrapper. Express 5 and Fastify catch them.
- The error handler comes last in Express and has four parameters.
- Every promise is awaited or handled. An unhandled one can stop the program.
- Never block the one main thread: no large synchronous file work, hashing or huge JSON in a request. Use async versions, a worker or a queue.
- `Promise.all` stops at the first failure while the others keep running. Use `allSettled` when each result matters, and limit how many run together.
- Set limits: body size, request time, outside call time (`AbortSignal.timeout`), number of requests per user.
- Behind a proxy set "trust proxy" exactly, or addresses can be faked.
- Close cleanly on `SIGTERM`: stop taking requests, finish the open ones, close the database.
- NestJS: turn on the global `ValidationPipe` with `whitelist: true`. Request-scoped providers slow down everything that uses them.

## Safety

Never pass user text to `exec`. Use `execFile` with a list. Check that file paths stay inside the folder. Do not merge user objects blindly (prototype pollution). Install with the lock file: `npm ci`.

## Check

`tsc --noEmit`, lint, tests against a real test database, and one start of the built version.

## Always

Check the exact installed version first and read the official guide for **that** version. The project's own style wins over this page. Changing a version or adding a library is the user's decision.
