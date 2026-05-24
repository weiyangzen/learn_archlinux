# Research: sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp/internal/observ/instrumentation.go

Source group: `group-029068-ede4b630f066`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp/internal/observ/instrumentation.go`

### Purpose
Implements experimental self-observability metrics for the OTLP/HTTP trace exporter. It wraps export operations so the exporter can emit metrics about in-flight spans, successfully exported spans, failed spans, and export operation duration.

### Important symbols and configuration
- `ScopeName`, `SchemaURL`, `Version`: instrumentation identity metadata; `Version` is tied to exporter version (`internal.Version`).
- `NewInstrumentation(id, endpoint)`: factory; returns `nil,nil` when `x.Observability.Enabled()` is false.
- `BaseAttrs(id, endpoint)`: builds stable attribute set:
  - `component.name` (`ComponentName(id)`)
  - `component.type` (OTLP HTTP span exporter)
  - optional `server.addr`, `server.port`
- `parseEndpoint` / `parseIP`: endpoint parsing logic for host/port/IP normalization.
- `Instrumentation` fields:
  - `inflightSpans` (`Int64UpDownCounter`)
  - `exportedSpans` (`Int64Counter`)
  - `opDuration` (`Float64Histogram`)
  - precomputed attribute options (`addOpt`, `recOpt`) for low-allocation fast path.
- `ExportSpans(ctx, nSpans) -> ExportOp`: increments in-flight and returns operation handle.
- `ExportOp.End(err, status)`: decrements in-flight, records success/failure counts, records duration with status/error attrs.
- `successful` / `rejected`: compute accepted vs rejected spans; handles `internal.PartialSuccess` defensively (bounds rejected count into `[0,n]`).
- Pools: `measureAttrsPool`, `addOptPool`, `recordOptPool`, `errPartialPool` to reduce per-call allocations.

### Dependencies
- OTel APIs: `otel`, `metric`, `attribute`, semantic conventions `semconv/v1.40.0`, metric builders from `otelconv`.
- Exporter internals: `internal.PartialSuccess`, `internal.Version`, feature flag `internal/x.Observability`.
- Stdlib: `context`, `net`, `netip`, `net/http`, `strconv`, `strings`, `sync`, `time`, `errors`, `fmt`.
- Uses `go.opentelemetry.io/otel/internal/global` for debug logging on endpoint parse failure.

### Integration role
This file is the observability boundary for `otlptracehttp` exporter operations:
- constructed once per exporter instance with exporter ID + endpoint.
- called at export start (`ExportSpans`) and completion (`End`).
- emits SDK exporter semantic metrics via OTel meter provider, attributed per component/endpoint/outcome.

### Risks and edge cases
- Observability is feature-flagged; callers must tolerate `nil` instrumentation from `NewInstrumentation`.
- Endpoint parsing is permissive but may drop `server.*` attrs on malformed endpoints; only debug-log emitted.
- `recordOption` defaults to HTTP 200 only; non-200 without error still recorded as non-default status.
- `rejected` relies on `errors.As(err, *PartialSuccess)` with pooled object reuse; correct today but subtle if `PartialSuccess` shape/semantics change.
- Performance-sensitive code uses mutable pooled slices/options; correctness depends on strict reset/append discipline (present here).

### Study notes
- Good example of low-allocation metric instrumentation patterns in Go (`sync.Pool` + prebuilt `WithAttributeSet`).
- Demonstrates semantic split between:
  - total succeeded spans (`exportedSpans` base attrs),
  - failed spans (`exportedSpans` + `error.type` attrs),
  - operation latency histogram with status/error dimensions.
- Defensive normalization around externally supplied partial-success counts is a notable robustness pattern.

