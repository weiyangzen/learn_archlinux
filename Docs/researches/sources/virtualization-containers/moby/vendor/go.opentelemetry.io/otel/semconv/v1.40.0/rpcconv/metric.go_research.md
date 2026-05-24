# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/semconv/v1.40.0/rpcconv/metric.go

Source group: `group-034207-a0de4b09efb3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/semconv/v1.40.0/rpcconv/metric.go`

**Purpose**
- Generated OpenTelemetry semantic-convention helper for RPC metrics (`v1.40.0`), focused on histogram instruments for client/server RPC call duration.
- Wraps raw OTel metric APIs with fixed semantic names, units, descriptions, and attribute helpers to reduce instrumentation drift.

**Important symbols / configuration**
- Attribute enums/types:
  - `ErrorTypeAttr` with fallback `ErrorTypeOther = "_OTHER"`.
  - `SystemNameAttr` with known values: `grpc`, `dubbo`, `connectrpc`, `jsonrpc`.
- Instruments:
  - `ClientCallDuration` for `rpc.client.call.duration` (unit: seconds, `s`).
  - `ServerCallDuration` for `rpc.server.call.duration` (unit: seconds, `s`).
- Constructors:
  - `NewClientCallDuration`, `NewServerCallDuration` create `Float64Histogram`s and append default options (`WithDescription`, `WithUnit`).
  - If `metric.Meter` is `nil`, constructors return noop histograms (non-failing fallback).
- Recording APIs:
  - `Record(ctx, val, systemName, attrs...)` always injects required `rpc.system.name`.
  - `RecordSet(ctx, val, attribute.Set)` records using pre-built attribute sets.
- Optional semantic attribute builders:
  - `error.type`, `rpc.method`, `rpc.response.status_code`, `server.address`, `server.port`.

**Dependencies**
- Standard library: `context`, `sync`.
- OTel packages:
  - `go.opentelemetry.io/otel/attribute`
  - `go.opentelemetry.io/otel/metric`
  - `go.opentelemetry.io/otel/metric/noop`

**Integration role**
- Lives under vendored OTel semconv path; intended as a stable adapter used by RPC instrumentation code in Moby/vendor consumers.
- Ensures emitted metric names and key attributes match OTel semantic conventions and encourages span/metric duration alignment via comments.

**Risks / caveats**
- Generated file: direct edits will be lost on regeneration/vendor updates.
- `RecordSet` does not enforce `rpc.system.name`; callers must include it in `attribute.Set` themselves if required by convention.
- Constructor option handling appends defaults even when caller passes options; depending on OTel option precedence, duplicate `unit/description` options may be ambiguous.
- Uses `sync.Pool` for option slices; correct reset is present, but pool reuse assumes no retention of option slice references downstream.
- Nil meter silently degrades to noop, which prevents crashes but can hide instrumentation misconfiguration.

**Study notes**
- Compare with adjacent semconv versions to spot API/attribute evolution (especially required attrs and instrument names).
- Verify how downstream RPC instrumentation chooses between `Record` vs `RecordSet` to ensure `rpc.system.name` consistency.
- If auditing telemetry quality, check emitted attributes for cardinality risk (`server.address`, `rpc.method`, `error.type` values).

