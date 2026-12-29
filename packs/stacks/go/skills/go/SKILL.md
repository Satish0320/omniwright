---
name: go
description: Traps and good habits for Go: errors, goroutines, context, HTTP servers and database use. Use for Go projects.
---

# Go

Official: https://go.dev/doc

## Habits

- Handle every error once: add context with `fmt.Errorf("load order %d: %w", id, err)` and return, or log. Not both. Compare with `errors.Is` and `errors.As`.
- `context.Context` is the first parameter and goes to every slow call. Always call `cancel`.
- Every goroutine has a clear end and someone who waits for it. Use `errgroup` and limit how many run.
- The sender closes a channel. Shared maps need a lock.
- Before Go 1.22 a loop variable is shared by all rounds. Copy it before using it in a goroutine or closure. Check `go.mod`.
- An interface holding a nil pointer is not nil. Return a plain `nil`.
- `append` may change the array of another slice. Use `slices.Clone` when unsure.
- Small interfaces, defined where they are used. Return concrete types.
- `defer` in a loop runs only at the end of the function.

## HTTP and database

- Never use the default server or client without time limits. Set `ReadHeaderTimeout`, read, write and idle limits, and `Client.Timeout`.
- Close `resp.Body`. Limit the body with `http.MaxBytesReader`.
- After writing an error with `http.Error`, `return`.
- Stop with `server.Shutdown(ctx)`.
- `sql.DB` is a pool: make one. Close `rows` and check `rows.Err()`. Set limits for connections.
- Go 1.22 and newer have method and path patterns in the standard router.

## Check

`gofmt`, `go vet ./...`, `go test -race ./...`, `govulncheck ./...`, and the project's linter. Table tests with `t.Run`.

## Always

Check the exact installed version first and read the official guide for **that** version. The project's own style wins over this page. Changing a version or adding a library is the user's decision.
