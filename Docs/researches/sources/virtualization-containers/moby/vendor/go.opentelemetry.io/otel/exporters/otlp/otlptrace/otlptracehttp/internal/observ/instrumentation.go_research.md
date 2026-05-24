# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp/internal/observ/instrumentation.go

Source group: `group-034170-365cb3f42cb5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp/internal/observ/instrumentation.go`

### Purpose
Implements experimental OpenTelemetry self-observability for the OTLP HTTP trace exporter. It tracks:
- in-flight spans during export calls,
- successfully/failed exported span counts,
- export operation duration with outcome attributes (HTTP status, error type).

### Important symbols and configuration
- `ScopeName`, `SchemaURL`, `Version`: instrumentation identity/versioning; `Version` mirrors exporter version.
- `NewInstrumentation(id, endpoint)`: constructor; returns `nil, nil` when `x.Observability.Enabled()` is false.
- `BaseAttrs(id, endpoint)`: builds stable metric attributes (`component.*`, optional `server.addr`, `server.port`).
- `parseEndpoint` / `parseIP`: endpoint normalization and host/port extraction.
- `Instrumentation` fields:
  - `inflightSpans` (`Int64UpDownCounter`)
  - `exportedSpans` (`Int64Counter`)
  - `opDuration` (`Float64Histogram`)
  - cached attribute options (`addOpt`, `recOpt`)
- `ExportSpans(ctx, nSpans) ExportOp`: marks start, increments in-flight.
- `ExportOp.End(err, status)`: decrements in-flight, records success/failure counts and duration.
- `successful` / `rejected`: compute exported vs rejected spans, including `internal.PartialSuccess`.
- Pools: `measureAttrsPool`, `addOptPool`, `recordOptPool`, `errPartialPool` reduce per-call allocations.

### Dependencies
- OTel APIs: `otel`, `metric`, `attribute`, semantic conventions (`semconv`, `otelconv`).
- Exporter internals: `internal.Version`, `internal.PartialSuccess`, `x.Observability`.
- Logging/debug path: `otel/internal/global.Debug` on endpoint parse failure.
- Stdlib: `context`, `net`, `netip`, `strconv`, `sync`, `time`, etc.

### Integration role
This is a private internal package for `otlptracehttp` exporter instrumentation. It wraps export lifecycle (`UploadTraces`-like operation) without changing exporter behavior, adding only telemetry side effects. Attribute schema aligns with OTel semconv metric conventions, so downstream backends can aggregate exporter health/performance consistently.

### Risks and edge cases
- Experimental gating: if observability disabled, callers must handle `nil` instrumentation safely.
- Endpoint parsing is intentionally conservative; malformed endpoints drop `server.*` attrs and only keep component attrs.
- `recordOption` defaults to status `200` in precomputed `recOpt`; non-200 or error rebuilds attributes each call.
- Partial success handling defensively clamps `RejectedItems` to `[0, n]`.
- Sync pools improve performance but rely on strict slice reset discipline; current code correctly resets before put.

### Study notes
- Good example of low-allocation metric instrumentation patterns in Go (`sync.Pool` + prebuilt `WithAttributeSet`).
- `attribute.NewSet` sort behavior drives careful slice-copy decisions (`append` into new slice before set creation).
- Outcome modeling separates:
  - successful exports (`exportedSpans` with base attrs),
  - failed portion (`exportedSpans` with `error.type`),
  - latency histogram tagged by status/error.


