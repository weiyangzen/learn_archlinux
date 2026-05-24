# Research: sources/virtualization-containers/podman/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/internal/request/resp_writer_wrapper.go

Source group: `group-035534-105b8e33c360`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/internal/request/body_wrapper.go`

**Purpose**
- Provides `BodyWrapper`, an `io.ReadCloser` decorator for HTTP request bodies that tracks read byte count and last read error while forwarding all reads/closes.

**Important symbols / behavior**
- `type BodyWrapper struct`:
  - Embeds `io.ReadCloser` (delegation target).
  - `OnRead func(n int64)` callback (comment says must not be `nil`).
  - Internal state: `read int64`, `err error`, guarded by `sync.Mutex`.
- `NewBodyWrapper(body, onRead)` constructs wrapper.
- `Read(b []byte)`:
  - Calls underlying `Read`.
  - Updates internal counters via `updateReadData`.
  - Invokes `OnRead(n)` for each read.
- `BytesRead()` and `Error()` expose tracked state safely.
- `Close()` directly delegates to wrapped body.

**Dependencies**
- Standard library only: `io`, `sync`.

**Integration role**
- Internal telemetry utility in `otelhttp/internal/request`; likely used by instrumentation to attribute request payload size and capture terminal read errors during handler execution.

**Risks / caveats**
- `OnRead` is assumed non-nil; nil callback would panic.
- `Error()` stores the last non-nil read error, which will include EOF if surfaced by underlying reader.
- Locking occurs on every read; usually fine, but adds contention overhead in highly concurrent or unusual multi-reader usage.

**Study notes**
- Generated file (`gotmpl`); edits should be made at template source.
- Thread safety is explicit via mutex around mutable counters/error.

---

### `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/internal/request/gen.go`

**Purpose**
- Declares code generation commands for the `request` package using `go generate`.

**Important symbols / configuration**
- `//go:generate gotmpl ... --out=...` directives generate:
  - `body_wrapper.go`
  - `body_wrapper_test.go`
  - `resp_writer_wrapper.go`
  - `resp_writer_wrapper_test.go`
- Template inputs come from shared paths under `internal/shared/request/*.tmpl`.

**Dependencies**
- Build-time dependency: `gotmpl` tool.
- Relative template paths assume repo/vendor layout consistency.

**Integration role**
- Enforces that request/response wrapper code in this vendored package is template-driven and synchronized with upstream shared templates.

**Risks / caveats**
- Regeneration depends on correct relative paths; path drift can break `go generate`.
- Direct edits to generated outputs are non-persistent and will be overwritten.

**Study notes**
- This file is the maintenance anchor for generated wrappers/tests; useful when auditing divergence from upstream.

---

### `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/internal/request/resp_writer_wrapper.go`

**Purpose**
- Provides `RespWriterWrapper`, an `http.ResponseWriter` decorator to track bytes written, status code persistence semantics, and last write error for telemetry attribution.

**Important symbols / behavior**
- `type RespWriterWrapper struct`:
  - Embeds `http.ResponseWriter`.
  - `OnWrite func(n int64)` callback (must not be nil).
  - State: `written`, `statusCode`, `err`, `wroteHeader`, guarded by `sync.RWMutex`.
- `NewRespWriterWrapper` sets default `statusCode` to `200 OK`.
- `Write(p)`:
  - Ensures header state (`writeHeader(200)` if not set).
  - Delegates write, calls `OnWrite`, updates byte/error state.
- `WriteHeader(statusCode)`:
  - Persists first non-informational status for attribution.
  - Still propagates *all* `WriteHeader` calls downstream (keeps net/http warning behavior intact).
- `writeHeader(statusCode)` internal logic:
  - Informational `1xx` (except `101 Switching Protocols`) do not mark final status.
- `Flush()`:
  - Forces implicit `200` header if needed.
  - Delegates only when underlying writer implements `http.Flusher`.
- Accessors: `BytesWritten()`, `StatusCode()`, `Error()` via read lock.

**Dependencies**
- Standard library: `net/http`, `sync`.
- Optional runtime dependency on wrapped writer implementing `http.Flusher`.

**Integration role**
- Internal HTTP server instrumentation helper for span attributes: response size, status code, and write errors in `otelhttp`.

**Risks / caveats**
- Known limitation (documented TODO): wrapper does not expose optional interfaces (`Hijacker`, `Pusher`, `CloseNotifier`, etc.), which can alter behavior in advanced handlers/middleware chains.
- Nil `OnWrite` will panic.
- Coarse write-time locking may add minor overhead.

**Study notes**
- Generated source; modify template, not this file.
- Status handling intentionally mirrors Go server behavior for repeated `WriteHeader` calls while preserving first final status for telemetry.

