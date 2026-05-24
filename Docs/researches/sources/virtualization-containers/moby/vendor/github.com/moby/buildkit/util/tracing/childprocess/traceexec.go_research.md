# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/tracing/childprocess/traceexec.go

Source group: `group-033702-abb2063e7905`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/tracing/childprocess/common.go`

- **Purpose**
  - Implements a minimal carrier (`textMap`) for OpenTelemetry W3C trace context fields so tracing data can be injected/extracted without HTTP headers.
- **Important symbols/config**
  - `traceparentHeader`, `tracestateHeader`: local string constants for W3C keys (`"traceparent"`, `"tracestate"`), used because upstream propagation package does not export them.
  - `textMap{parent, state}`: stores trace context values.
  - `Get`, `Set`, `Keys`: satisfy OTel text-map carrier expectations.
- **Dependencies**
  - No imports; designed to interoperate with `go.opentelemetry.io/otel/propagation` interfaces used in sibling files.
- **Integration role**
  - Shared internal adapter used by both extraction (`traceenv.go`) and injection (`traceexec.go`).
- **Risks**
  - Hardcoded key strings could drift if spec/library behavior changes.
  - Only handles two keys; ignores any additional propagation keys.
- **Study notes**
  - This is a narrow portability shim: intentionally tiny surface area to bridge env vars and OTel propagator APIs.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/tracing/childprocess/traceenv.go`

- **Purpose**
  - Initializes process context from tracing environment variables so a process can join an existing distributed trace.
- **Important symbols/config**
  - `init()` registers `initContext` via `appcontext.Register`.
  - `initContext(ctx)` extraction order:
    1. Preferred current vars: `TRACEPARENT`, `TRACESTATE` (per OTel spec issue #740).
    2. Fallback deprecated vars: `OTEL_TRACE_PARENT`, `OTEL_TRACE_STATE` (legacy compatibility).
  - Uses `propagation.TraceContext{}.Extract(ctx, &textMap{...})`.
- **Dependencies**
  - `github.com/moby/buildkit/util/appcontext` (global context initialization hook).
  - `go.opentelemetry.io/otel/propagation` (W3C trace context parsing/extraction).
  - `os` for env lookup.
- **Integration role**
  - Hook point that wires tracing bootstrap into BuildKit app context lifecycle.
- **Risks**
  - Global `init` registration can make behavior implicit and harder to trace in tests.
  - Env-based propagation trusts process environment; malformed values rely on OTel parser behavior.
  - Legacy var support may prolong dual-format complexity.
- **Study notes**
  - Priority favors modern `TRACE*` vars; deprecated `OTEL_*` path is explicit compatibility logic and can be removed once ecosystem is aligned.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/tracing/childprocess/traceexec.go`

- **Purpose**
  - Produces env vars for child processes so trace context propagates across `exec` boundaries.
- **Important symbols/config**
  - `Environ(ctx context.Context) []string`:
    - Injects context into `textMap` via `propagation.TraceContext{}.Inject`.
    - Emits both legacy (`OTEL_TRACE_PARENT`, `OTEL_TRACE_STATE`) and preferred (`TRACEPARENT`, `TRACESTATE`) env vars when values exist.
- **Dependencies**
  - `go.opentelemetry.io/otel/propagation` for context injection.
  - Internal `textMap` carrier from `common.go`.
- **Integration role**
  - Outbound counterpart to `traceenv.go`: parent injects env, child extracts env, enabling end-to-end cross-process trace continuity.
- **Risks**
  - Duplicating modern + deprecated vars increases env size and ambiguity if consumers read different keys first.
  - If parent context has no active span context, output is empty (caller must tolerate no tracing env).
- **Study notes**
  - This file and `traceenv.go` form a symmetric propagation pair; backward compatibility is intentionally preserved in both directions.

