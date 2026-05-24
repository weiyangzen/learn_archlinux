# Research: sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/semconv/v1.40.0/rpcconv/metric.go

Source group: `group-029093-a6cf1f8e4746`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/semconv/v1.40.0/rpcconv/metric.go`

**Purpose**
- Generated OpenTelemetry semantic-convention helper for RPC metrics (`v1.40.0`).
- Wraps `metric.Float64Histogram` instruments for standardized RPC client/server call duration recording with required/optional semantic attributes.

**Important symbols / configuration**
- Attribute enums/types:
  - `ErrorTypeAttr` with fallback `ErrorTypeOther = "_OTHER"`.
  - `SystemNameAttr` with known values: `grpc`, `dubbo`, `connectrpc`, `jsonrpc`.
- Instrument wrappers:
  - `ClientCallDuration` for metric name `rpc.client.call.duration`.
  - `ServerCallDuration` for metric name `rpc.server.call.duration`.
- Default instrument options:
  - `WithDescription(...)`, `WithUnit("s")` via `newClientCallDurationOpts` / `newServerCallDurationOpts`.
- Constructors:
  - `NewClientCallDuration`, `NewServerCallDuration`.
  - Nil meter handling returns noop histogram (`noop.Float64Histogram`) instead of failing.
- Recording APIs:
  - `Record(ctx, val, systemName, attrs...)` auto-injects `rpc.system.name`.
  - `RecordSet(ctx, val, attribute.Set)` for prebuilt attribute sets.
- Optional attribute helpers:
  - `AttrErrorType`, `AttrMethod`, `AttrResponseStatusCode`, `AttrServerAddress`, `AttrServerPort`.
- Allocation tuning:
  - `recOptPool` (`sync.Pool`) reused for `[]metric.RecordOption`.
  - `addOptPool` exists but is unused in this file.

**Dependencies**
- Standard library: `context`, `sync`.
- OTel packages:
  - `go.opentelemetry.io/otel/attribute`
  - `go.opentelemetry.io/otel/metric`
  - `go.opentelemetry.io/otel/metric/noop`

**Integration role**
- Lives in vendored `containerd` dependency tree; likely consumed by RPC instrumentation code to emit semconv-compliant histograms without repeating metric names/keys.
- Bridges runtime measurements to stable OTel schema and encourages span/metric duration alignment via comments.

**Risks / caveats**
- Generated vendored file: local edits are fragile and likely overwritten on dependency regen/update.
- `Record` always appends `rpc.system.name`; callers using `RecordSet` must ensure required attrs are present themselves.
- Attribute duplication risk if caller already passes `rpc.system.name` in `attrs`.
- Nil meter silently degrades to noop; missing telemetry can go unnoticed.
- `addOptPool` appears dead in this file, indicating possible generator residue.

**Study notes**
- Good example of semconv wrapper pattern: typed constants + constructor defaults + helper attr methods.
- Slice expression `attrs[:len(attrs):len(attrs)]` intentionally forces append to allocate, avoiding mutation of caller-provided backing array.
- Compare this style with other semconv namespaces in vendor tree to understand consistent instrumentation ergonomics.

