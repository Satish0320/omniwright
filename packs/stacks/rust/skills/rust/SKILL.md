---
name: rust
description: Traps and good habits for Rust services and tools: errors, ownership, async, safety and builds. Use for Rust projects.
---

# Rust

Official: https://doc.rust-lang.org/book. Look at `edition` and `rust-version` in `Cargo.toml` and at the async runtime (mostly Tokio).

## Errors

- `Result` with `?`. No `unwrap()` or `expect()` on input, network or files. Allowed in tests, and where it truly can not fail, with the reason written down.
- Libraries: own error types (`thiserror`). Programs: `anyhow` with `.context("reading config")`.
- Indexing with `[i]` and dividing by zero stop the program. Use `get`. Numbers: `checked_` or `saturating_` for foreign values, because overflow wraps silently in release builds.

## Ownership

- Take `&str` and `&[T]`, give back owned values. A clone in a place that is not hot is fine. Fighting with lifetimes often means the data should be owned or shaped differently.
- `Arc<Mutex<T>>` spread everywhere is a sign to use a channel or one owner.

## Async

- **Never block:** no `std::thread::sleep`, heavy work or normal file access in async tasks. Use `spawn_blocking`.
- Do not keep a `std::sync::Mutex` guard over `.await`. Short lock in a block, or Tokio's mutex when really needed.
- A future can be dropped at each `.await` (in `select!` or by a time limit). Half-done work must be safe.
- Time limits on every call. Channels with a limit. Keep the handle of spawned tasks, or errors vanish.
- Stop cleanly: signal, finish running requests.

## Web

Axum or Actix with `serde` (`deny_unknown_fields` where wanted, size limits). `sqlx` checks queries at build. Never `format!` for SQL. `tracing` for logs, secrets in a type that does not print.

## unsafe

Avoid it. If needed: smallest possible, a `// SAFETY:` comment with the reason, tests with Miri, second review.

## Check

```
cargo fmt --check
cargo clippy --all-targets -- -D warnings
cargo test
cargo audit
```

Turning off a warning needs a reason beside it. Release build for speed measurements. `--locked` in the pipeline.
