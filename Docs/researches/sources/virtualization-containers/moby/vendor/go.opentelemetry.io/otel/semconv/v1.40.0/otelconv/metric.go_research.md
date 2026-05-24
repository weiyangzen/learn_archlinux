# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/semconv/v1.40.0/otelconv/metric.go

Source group: `group-034206-e6a297a62ea4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/semconv/v1.40.0/otelconv/metric.go`

### Purpose
Generated helper layer for OpenTelemetry semantic-convention metrics in the `otel` namespace.  
It wraps raw `metric` instruments with strongly named types, default metadata (`description`, `unit`), and attribute helpers so SDK internals can emit standardized telemetry.

### Important symbols / configuration
- Shared internals:
  - `addOptPool`, `recOptPool` (`sync.Pool`) reuse `[]metric.AddOption` / `[]metric.RecordOption` to reduce allocs in hot paths.
  - Nil meter guard in every `New...` constructor returns matching `noop` instrument.
- Semantic attribute enums:
  - `ErrorTypeAttr` (`ErrorTypeOther` fallback).
  - `ComponentTypeAttr` (batch/simple processors, OTLP/Zipkin exporters, Prometheus exporter, metric reader, etc.).
  - `SpanParentOriginAttr` (`none|local|remote`).
  - `SpanSamplingResultAttr` (`DROP|RECORD_ONLY|RECORD_AND_SAMPLE`).
- Instrument wrapper pattern (repeated):
  - `NewXxx(...)`, `Inst()`, `Name()`, `Unit()`, `Description()`
  - write method: `Add`/`AddSet` or `Record`/`RecordSet`
  - attribute helper methods `Attr...(...)`
- Metric families covered here:
  - Exporter: `...log.exported/inflight`, `...metric_data_point.exported/inflight`, `...span.exported/inflight`, `...operation.duration`.
  - SDK creation/lifecycle: `otel.sdk.log.created`, `otel.sdk.span.started`, `otel.sdk.span.live`.
  - Reader: `otel.sdk.metric_reader.collection.duration`.
  - Processor: `...log.processed/queue.capacity/queue.size`, `...span.processed/queue.capacity/queue.size`.

### Dependencies
- `go.opentelemetry.io/otel/metric` for instrument APIs/options.
- `go.opentelemetry.io/otel/attribute` for key-value attributes and sets.
- `go.opentelemetry.io/otel/metric/noop` for safe no-op fallback behavior.
- `context` for emission calls; `sync` for pool reuse.

### Integration role
Sits between SDK/exporter/processor internals and the OTel metrics API:
- enforces canonical metric names and units,
- centralizes semantic-attribute keys,
- codifies success/failure semantics in doc comments (especially `error.type` rules),
- makes instrumentation callsites simpler/consistent.

### Risks / caveats
- `opt = append(opt, defaultOpts...)` appends defaults after caller options; depending on option precedence semantics, defaults may override caller custom `description/unit`.
- Attribute cardinality risk at runtime (`server.address`, `otel.component.name`) if callers use high-cardinality values.
- Correctness depends on callers honoring documented rules (`error.type` set/unset behavior, partial-success accounting).
- Generated file in `vendor`; local edits are ephemeral and can be replaced by dependency updates/regeneration.

### Study notes
- This is mostly boilerplate-by-convention; learn one wrapper, you can read all others quickly.
- Focus review effort on:
  - constructor option ordering,
  - pooling correctness assumptions,
  - semantic alignment of callsites that use these wrappers (outside this file).

