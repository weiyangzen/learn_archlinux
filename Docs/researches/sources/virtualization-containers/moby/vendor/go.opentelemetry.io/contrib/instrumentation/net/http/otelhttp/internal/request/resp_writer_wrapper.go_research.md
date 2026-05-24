# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/internal/request/resp_writer_wrapper.go

Source group: `group-034130-fb3483423d05`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/internal/request/body_wrapper.go`

- **Purpose**
  - Wraps an `io.ReadCloser` (HTTP request body) to track cumulative bytes read and last read error for telemetry.
- **Important symbols/config**
  - `type BodyWrapper struct` embeds `io.ReadCloser`, has callback `OnRead func(int64)` (comment says must be non-nil), and guarded state: `read`, `err`.
  - `NewBodyWrapper(body, onRead)` constructor.
  - `Read([]byte)` delegates to wrapped body, records metrics via `updateReadData`, invokes `OnRead`.
  - `BytesRead()` and `Error()` expose tracked state.
- **Dependencies**
  - Standard library only: `io`, `sync`.
- **Integration role**
  - Internal helper for `otelhttp` request instrumentation; provides per-read byte accounting and error capture usable for span attributes/metrics.
- **Risks / edge cases**
  - `OnRead` nil will panic (no guard despite “must not be nil”).
  - `OnRead` is called on every read, including zero-byte reads.
  - Last error is persisted only when non-nil; `io.EOF` becomes stored final error.
- **Study notes**
  - File is generated (`gotmpl`), so changes should be made in template source, not this vendored file.

---

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/internal/request/gen.go`

- **Purpose**
  - Declares `go:generate` commands for producing request wrapper sources/tests from shared templates.
- **Important symbols/config**
  - Four `//go:generate gotmpl ...` directives generate:
    - `body_wrapper.go`
    - `body_wrapper_test.go`
    - `resp_writer_wrapper.go`
    - `resp_writer_wrapper_test.go`
  - Template source path points to `internal/shared/request/*.tmpl`.
- **Dependencies**
  - Build-time dependency on `gotmpl` tool; no runtime logic.
- **Integration role**
  - Ensures instrumentation wrappers stay synchronized with shared template definitions across contrib packages.
- **Risks / edge cases**
  - Missing `gotmpl` in contributor environment breaks regeneration workflow.
  - Manual edits to generated files will be lost on regeneration.
- **Study notes**
  - This file is the authoritative regeneration entrypoint for the package; review template files for real source-of-truth behavior.

---

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/internal/request/resp_writer_wrapper.go`

- **Purpose**
  - Wraps `http.ResponseWriter` to track bytes written, first non-informational status code, and last write error for telemetry.
- **Important symbols/config**
  - `type RespWriterWrapper struct` embeds `http.ResponseWriter`, callback `OnWrite func(int64)` (must be non-nil), state: `written`, `statusCode`, `err`, `wroteHeader`, protected by `sync.RWMutex`.
  - `NewRespWriterWrapper` initializes default `statusCode` to `200`.
  - `Write` auto-writes header `200` if absent, propagates write, records metrics.
  - `WriteHeader`/`writeHeader` preserves first non-1xx status for attribution but still forwards all calls to underlying writer.
  - `Flush` ensures header written before flushing when underlying writer supports `http.Flusher`.
  - Accessors: `BytesWritten`, `StatusCode`, `Error`.
- **Dependencies**
  - Standard library: `net/http`, `sync`.
- **Integration role**
  - Core response-side instrumentation point in `otelhttp` for span status/size attribution.
- **Risks / edge cases**
  - TODO notes missing passthrough for optional interfaces (`Hijacker`, `Pusher`, etc.); can break behavior in advanced handlers/middleware stacks.
  - `OnWrite` nil will panic.
  - `OnWrite` executes while lock is held; slow/reentrant callbacks can increase contention or deadlock risk.
  - Error field stores only last write error.
- **Study notes**
  - Informational status handling mirrors Go server behavior (1xx not final except `101` handling path).
  - Generated file; behavioral edits should target the shared template.

