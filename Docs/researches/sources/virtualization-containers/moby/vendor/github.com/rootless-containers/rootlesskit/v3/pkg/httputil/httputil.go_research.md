# Research: sources/virtualization-containers/moby/vendor/github.com/rootless-containers/rootlesskit/v3/pkg/httputil/httputil.go

Source group: `group-033911-2d0f80087d7f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/rootless-containers/rootlesskit/v3/pkg/httputil/httputil.go`

**Purpose**
- Small HTTP helper layer for RootlessKit-style local APIs over Unix sockets.
- Standardizes non-2xx handling (`HTTPStatusError`) and JSON error response writing (`WriteError`).

**Important symbols / configuration**
- `ErrorJSON{Message}`: shared JSON error payload shape.
- `HTTPStatusErrorBodyMaxLength = 64 * 1024`: cap for stored error body text.
- `readAtMost(r, maxBytes)`: reads bounded body and flags over-limit.
- `Successful(resp)`: validates `2xx`; otherwise returns `*HTTPStatusError`.
- `NewHTTPClient(socketPath)`: builds `http.Client` that dials a Unix domain socket.
- `WriteError(w, r, err, ec)`: emits JSON error with status code.

**Dependencies**
- Pure Go stdlib: `net/http`, `net`, `context`, `encoding/json`, `io`, `os`, etc.
- No external package coupling inside this file.

**Integration role**
- Used by client-side code calling daemon-like endpoints via Unix socket (`NewHTTPClient` + `Successful`).
- Used by server-side handlers to return a consistent JSON error contract (`WriteError`).

**Risks / edge cases**
- `WriteError` sets `Content-Type` **after** `WriteHeader`; header may not be applied reliably.
- `readAtMost` cannot distinguish “exactly max bytes” vs “more than max”; exact-limit bodies are treated as overflow.
- `Successful` ignores `readAtMost` error, so truncation/overflow signal is dropped.
- `HTTPStatusError.Error()` only attempts JSON parse when `len(Body) < max` (strict `<`), skipping parse at exact limit.
- `WriteError` returns raw `err.Error()`; can leak sensitive details if upstream errors are not sanitized.
- `NewHTTPClient` has no explicit timeout configuration; callers must manage request context/timeouts.

**Study notes**
- This utility defines the implicit API error protocol: JSON `{"message":"..."}` for non-2xx.
- Client/server symmetry exists, but only best-effort: client parsing is tolerant and falls back to generic status/body text.
- Worth checking callers for:
  - explicit `resp.Body.Close()` ownership,
  - timeout/context usage,
  - whether sensitive errors are wrapped before `WriteError`.

