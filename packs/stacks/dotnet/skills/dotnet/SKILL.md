---
name: dotnet
description: Traps and good habits for C#, ASP.NET Core and Entity Framework Core: async, lifetimes, queries and security. Use for .NET projects on version 6 or newer.
---

# C# and ASP.NET Core

Fits .NET 6 or newer. Official: https://learn.microsoft.com/aspnet/core

## Habits

- Async all the way. `.Result` and `.Wait()` can lock up or use all threads. Pass the `CancellationToken` on.
- Lifetimes: a singleton must never hold a scoped service such as `DbContext`. In background services make a scope.
- `HttpClient` comes from `IHttpClientFactory`.
- Turn nullable reference types on in new projects and listen to the warnings.
- Settings through `IOptions<T>`, checked at start. Secrets in user-secrets or a vault, not in `appsettings.json`.
- Follow the project: controllers or minimal APIs, not both without a reason.
- Middleware order matters: errors, HTTPS, routing, CORS, authentication, authorization, endpoints.

## Entity Framework Core

- `DbContext` is not safe for parallel use. One per request.
- `AsNoTracking()` for reading. Select only needed fields into a result type.
- Watch for one query per row. Use `Include`, or `AsSplitQuery` when several lists are loaded.
- Do not call `ToList()` before filtering.
- Use a row version for changes made at the same time.
- Make and read migrations. Run a reviewed script on live systems, not `Migrate()` at start with several servers.
- Raw SQL only with parameters: `FromSql` with an interpolated string, never a joined one.

## Security

Set a fallback policy that requires login. Use resource-based checks for "is this theirs". Do not bind input straight to entities. Return `ProblemDetails` without internal details.

## Check

`dotnet build -warnaserror` when the project is clean, `dotnet test`, `dotnet list package --vulnerable`. Use `WebApplicationFactory` with a real database for the main paths.

## Always

Check the exact installed version first and read the official guide for **that** version. The project's own style wins over this page. Changing a version or adding a library is the user's decision.
