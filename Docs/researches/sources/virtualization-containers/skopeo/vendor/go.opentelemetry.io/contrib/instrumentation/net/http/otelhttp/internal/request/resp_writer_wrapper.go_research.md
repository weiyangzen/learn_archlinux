# Research: sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/internal/request/resp_writer_wrapper.go

Source group: `group-037438-34f4e1711953`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/internal/request/body_wrapper.go`

**Purpose**
- Wraps an `io.ReadCloser` (HTTP request body) to observe read volume and terminal read errors for telemetry attribution.

**Important symbols / configuration**
- `type BodyWrapper struct`:
  - Embedded `io.ReadCloser` delegate.
  - `OnRead func(n int64)` callback (comment says must be non-nil).
  - Internal state: `read`, `err`, guarded by `sync.Mutex`.
- `NewBodyWrapper(body, onRead)` constructs wrapper.
- `Read(b)`:
  - Delegates to underlying body.
  - Tracks bytes+error via `updateReadData`.
  - Calls `OnRead` per read.
- `BytesRead()` and `Error()` expose tracked state.

**Dependencies**
- Standard library only: `io`, `sync`.

**Integration role**
- Internal helper for `otelhttp` instrumentation to measure request payload consumption while preserving normal body behavior.

**Risks / caveats**
- `OnRead` nil causes panic on first `Read`.
- Callback runs after state update; callback panic could interrupt caller flow.
- `err` stores only the last non-nil error (typically `io.EOF` eventually), so intermediate error history is lost by design.

**Study notes**
- `var _ io.ReadCloser = &BodyWrapper{}` is compile-time interface conformance.
- Locking around counters/errors makes wrapper safe for concurrent reads/state queries, though request-body concurrent reads are unusual.

---

### FILE: `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/internal/request/gen.go`

**Purpose**
- Declares `go generate` pipeline for this internal `request` package’s generated wrappers/tests.

**Important symbols / configuration**
- Four `//go:generate gotmpl ...` directives generate:
  - `body_wrapper.go`
  - `body_wrapper_test.go`
  - `resp_writer_wrapper.go`
  - `resp_writer_wrapper_test.go`
- Template source roots point to shared internal templates under `internal/shared/request/*.tmpl`.

**Dependencies**
- Requires `gotmpl` tool in developer environment.
- Depends on shared template files at relative paths.

**Integration role**
- Enforces DRY/shared instrumentation logic across packages by codegen rather than hand-maintained duplicates.

**Risks / caveats**
- Manual edits to generated files will be overwritten.
- Build/reproducibility depends on `gotmpl` availability and template path stability.

**Study notes**
- This file is the authoritative regeneration entrypoint when wrapper behavior changes are needed.

---

### FILE: `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/internal/request/resp_writer_wrapper.go`

**Purpose**
- Wraps `http.ResponseWriter` to track written bytes, first effective status code, and last write error for span/metric attribution.

**Important symbols / configuration**
- `type RespWriterWrapper struct`:
  - Embedded `http.ResponseWriter`.
  - `OnWrite func(n int64)` callback (must be non-nil).
  - State under `sync.RWMutex`: `written`, `statusCode`, `err`, `wroteHeader`.
- `NewRespWriterWrapper` initializes default `statusCode` to `200 OK`.
- `Write(p)`:
  - Ensures header considered written (`StatusOK`) if absent.
  - Delegates write, records bytes/error, fires `OnWrite`.
- `WriteHeader(code)` and internal `writeHeader(code)`:
  - Persist first non-informational status for attribution.
  - Still forward all `WriteHeader` calls to underlying writer.
  - Special-case 1xx (except `101 Switching Protocols`) to avoid freezing final status.
- `Flush()` implements `http.Flusher` pass-through with implicit header write.
- Accessors: `BytesWritten()`, `StatusCode()`, `Error()`.

**Dependencies**
- Standard library: `net/http`, `sync`.

**Integration role**
- Core HTTP server-side telemetry adapter in `otelhttp`: captures response metadata with minimal behavior change to handler code.

**Risks / caveats**
- TODO explicitly notes optional interfaces are not fully wrapped (`Hijacker`, `Pusher`, `CloseNotifier`, etc.); can break advanced middleware/server features expecting those interfaces.
- Nil `OnWrite` panics on first write.
- `Error()` reflects last write error only.
- Wrapper serializes `Write`/`WriteHeader`/`Flush` via lock; safe but may slightly affect high-contention paths.

**Study notes**
- Choice to forward repeated `WriteHeader` mirrors `net/http` behavior/logging expectations rather than suppressing later calls.
- Informational-status handling aligns with Go server semantics for final status attribution.

