# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/internal/tracetransform/instrumentation.go

Source group: `group-034157-488ca77ef701`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/internal/tracetransform/attribute.go`

- **Purpose**: Converts OpenTelemetry SDK attributes (`attribute.KeyValue`, `attribute.Value`, resource attrs) into OTLP protobuf `common/v1` key/value and `AnyValue` structures.
- **Important symbols**
  - `KeyValues`, `Iterator`: bulk conversion helpers with `nil` return on empty input.
  - `ResourceAttributes`: adapts `resource.Resource` iterator into OTLP attrs.
  - `KeyValue`, `Value`: core scalar/array type mapping.
  - `boolSliceValues` / `int64SliceValues` / `float64SliceValues` / `stringSliceValues`: typed array element boxing into `[]*AnyValue`.
- **Dependencies**
  - OTLP proto: `go.opentelemetry.io/proto/otlp/common/v1`.
  - OTel SDK/API: `attribute`, `sdk/resource`.
- **Integration role**: Shared low-level transform used by span/resource/instrumentation converters; this is the main attribute bridge for OTLP trace export payloads.
- **Risks / edge behavior**
  - `attribute.EMPTY` produces an `AnyValue` with no oneof set (intentionally empty).
  - Unknown `attribute.Value` types are serialized as string `"INVALID"` (lossy sentinel).
  - `ResourceAttributes` assumes non-nil resource pointer.
- **Study notes**
  - Empty slices return `nil` rather than `[]`, which affects wire shape/memory.
  - Type mapping is explicit and exhaustive for current OTel primitive + slice types.

## FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/internal/tracetransform/instrumentation.go`

- **Purpose**: Converts `instrumentation.Scope` into OTLP `InstrumentationScope`.
- **Important symbols**
  - `InstrumentationScope(il instrumentation.Scope) *commonpb.InstrumentationScope`.
  - Zero-value scope check: returns `nil` when scope is fully empty.
  - Maps `Name`, `Version`, and scope attributes (`Iterator(il.Attributes.Iter())`).
- **Dependencies**
  - OTLP common proto `InstrumentationScope`.
  - OTel `sdk/instrumentation`.
- **Integration role**: Used when building `ScopeSpans` so spans are grouped and annotated by emitting instrumentation library/scope metadata.
- **Risks / edge behavior**
  - Schema URL is not set here; caller (`span.go`) sets `ScopeSpans.SchemaUrl` separately.
  - Zero-value scope is dropped, which can remove empty-but-intentional scope nodes.
- **Study notes**
  - Separation of scope object vs schema URL mirrors OTLP `ScopeSpans` model.

## FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/internal/tracetransform/resource.go`

- **Purpose**: Converts OTel `*resource.Resource` to OTLP `resource/v1.Resource`.
- **Important symbols**
  - `Resource(r *resource.Resource) *resourcepb.Resource`: nil-safe wrapper, maps only attributes.
- **Dependencies**
  - OTLP resource proto.
  - OTel `sdk/resource`.
- **Integration role**: Attached to each `ResourceSpans` in span export assembly.
- **Risks / edge behavior**
  - Only attributes are encoded here; resource schema URL is handled by caller (`ResourceSpans.SchemaUrl` in `span.go`).
- **Study notes**
  - Minimal adapter by design; all grouping/lifecycle logic lives in `Spans`.

## FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/internal/tracetransform/span.go`

- **Purpose**: Main trace export transform from SDK `ReadOnlySpan` objects to OTLP `ResourceSpans` tree (`ResourceSpans -> ScopeSpans -> Span`).
- **Important symbols**
  - `Spans(sdl []tracesdk.ReadOnlySpan) []*tracepb.ResourceSpans`:
    - Groups by resource identity (`attribute.Distinct`) and instrumentation scope.
    - Builds maps `rsm` (resource) and `ssm` (resource+scope).
  - `span(sd tracesdk.ReadOnlySpan) *tracepb.Span`: field-level mapping (IDs, timestamps, attrs, events, links, status, counts, parent, flags).
  - `clampUint32`: guards dropped-count conversions.
  - `status`, `spanKind`: enum translations.
  - `links`, `spanEvents`: nested object conversion.
  - `buildSpanFlagsWith`: encodes W3C trace flags + OTLP remote-parent bits.
- **Dependencies**
  - OTLP trace proto.
  - OTel APIs: `attribute`, `codes`, `trace`.
  - OTel SDK: `sdk/trace`, `sdk/instrumentation`.
  - `math` for `MaxUint32`.
- **Integration role**: Central serializer used by OTLP trace exporter before gRPC/HTTP transmission; this file defines payload structure correctness.
- **Risks / edge behavior**
  - Output order of `ResourceSpans` is map-iteration dependent (non-deterministic).
  - Nil spans in input are skipped silently.
  - Negative timestamps are clamped to 0 via `max(0, unixNano)`.
  - Count overflow/underflow is clamped, preventing bad wire values but hiding upstream anomalies.
  - Flag construction depends on correct parent context passed to `buildSpanFlagsWith`.
- **Study notes**
  - Comments in `links` highlight Go loop-variable aliasing concerns; IDs are re-bound each iteration to avoid slice reuse issues.
  - Schema URLs are carried at both resource and scope levels from source SDK objects.

