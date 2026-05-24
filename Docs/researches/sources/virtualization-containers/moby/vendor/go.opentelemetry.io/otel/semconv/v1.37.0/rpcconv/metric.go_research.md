# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/semconv/v1.37.0/rpcconv/metric.go

Source group: `group-034203-8f1b1882b907`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/semconv/v1.37.0/rpcconv/metric.go`

**Purpose**
- Generated OpenTelemetry semantic-convention wrapper code for RPC metrics (`semconv` v1.37.0).
- Provides typed constructors and recording helpers around OTel histogram instruments for client/server RPC telemetry.

**Important symbols / configuration**
- Pools:
  - `recOptPool`: reuses `[]metric.RecordOption` slices to reduce allocation churn in hot-path `Record`/`RecordSet`.
  - `addOptPool`: declared but unused in this file (likely template artifact/shared pattern).
- Instrument wrappers (each has `New*`, `Inst()`, `Name()`, `Unit()`, `Description()`, `Record()`, `RecordSet()`):
  - Client: `ClientDuration`, `ClientRequestSize`, `ClientRequestsPerRPC`, `ClientResponseSize`, `ClientResponsesPerRPC`
  - Server: `ServerDuration`, `ServerRequestSize`, `ServerRequestsPerRPC`, `ServerResponseSize`, `ServerResponsesPerRPC`
- Default options hardcoded per instrument via `new*Opts`:
  - Units: `"ms"`, `"By"`, `"{count}"`
  - Semantic metric names: `rpc.client.*` and `rpc.server.*`
- Nil meter behavior:
  - If `metric.Meter` is `nil`, constructors return corresponding `noop` instrument and `nil` error.

**Dependencies**
- Stdlib: `context`, `sync`.
- OTel packages:
  - `go.opentelemetry.io/otel/attribute`
  - `go.opentelemetry.io/otel/metric`
  - `go.opentelemetry.io/otel/metric/noop`

**Integration role**
- Sits at the semantic-convention boundary between application RPC instrumentation and OTel SDK exporters/readers.
- Enforces stable naming/units/descriptions so downstream backends receive standardized metric series.
- `RecordSet` path supports pre-built `attribute.Set` for potentially better caller-side attribute handling.

**Risks / caveats**
- Generated vendor file: local edits are fragile and may be overwritten on dependency regen/update.
- Constructor option merge appends defaults even when caller passes custom options; behavior depends on OTel option resolution order.
- Wrapper comments for request/response per-RPC metrics can be semantically confusing (wording around “sent/received” differs by client/server perspective); instrumentation teams should validate intended directionality.
- `addOptPool` being unused is harmless but can mislead readers about expected counter/add instruments.

**Study notes**
- Pattern repeats uniformly; understanding one wrapper explains all.
- `Record` fast path avoids option allocation when no attributes/set are provided.
- This file is strictly instrument definition glue; attribute keys and protocol-specific RPC dimensions are defined elsewhere in the `rpcconv` package.

