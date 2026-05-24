# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/tracing/transform/instrumentation.go

Source group: `group-033705-18cf45be154b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/tracing/transform/attribute.go`

- **Purpose:** Converts OTLP `commonpb.KeyValue` / `AnyValue` structures into OpenTelemetry Go SDK `attribute.KeyValue` / `attribute.Value` types.
- **Important symbols/config:**
  - `Attributes(attrs []*commonpb.KeyValue)`: main entrypoint; skips `nil` items; returns `nil` for empty input.
  - `toValue(v *commonpb.AnyValue)`: scalar/array type switch; unknown type becomes `"INVALID"` string attribute.
  - `arrayValues(...)`: infers array type from first element only; routes to `boolArray`, `intArray`, `doubleArray`, `stringArray`.
- **Dependencies:** `go.opentelemetry.io/otel/attribute` and OTLP protobuf `common/v1`.
- **Integration role:** Foundational converter used by span/resource/link/event transforms to normalize OTLP attributes into SDK-native attributes.
- **Risks/edge cases:**
  - `toValue` dereferences `v.Value` without guarding `v == nil`; malformed OTLP with nil `AnyValue` can panic.
  - Array typing by first element can mis-handle mixed-type arrays or first-element `nil`.
  - Unsupported OTLP value kinds (e.g., bytes, kvlist) collapse to `"INVALID"`/empty string slice, losing fidelity.
- **Study notes:** This file defines the attribute-loss/fallback semantics for the whole transform package; if trace data appears flattened or missing types, start here.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/tracing/transform/instrumentation.go`

- **Purpose:** Maps OTLP `InstrumentationScope` into OTel SDK `instrumentation.Scope`.
- **Important symbols/config:**
  - `instrumentationScope(is *commonpb.InstrumentationScope)`: nil-safe; maps only `Name` and `Version`.
- **Dependencies:** OTLP `common/v1` and `go.opentelemetry.io/otel/sdk/instrumentation`.
- **Integration role:** Used by span wrappers to expose producer library identity on `ReadOnlySpan`.
- **Risks/edge cases:**
  - Scope fields beyond name/version (if present in proto) are ignored.
  - Nil scope silently yields zero-value scope, which may reduce observability provenance.
- **Study notes:** Small but important compatibility shim; check this if instrumentation metadata seems incomplete.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/tracing/transform/span.go`

- **Purpose:** Adapts OTLP trace payloads (`ResourceSpans`/`ScopeSpans`/`Span`) into SDK `tracesdk.ReadOnlySpan` objects via `readOnlySpan` wrapper.
- **Important symbols/config:**
  - `Spans(...)`: iterates OTLP hierarchy, skips nil nodes, creates `readOnlySpan` entries.
  - `readOnlySpan` methods implement `ReadOnlySpan`: context IDs, parent, kind, timestamps, attrs, links, events, status, resource, dropped counts.
  - `maxMessageEventsPerSpan = 128`: hard cap in `spanEvents`.
  - `statusCode(...)`: maps only `ERROR` to `codes.Error`; all other non-nil statuses become `codes.Ok`; nil => `codes.Unset`.
  - `spanKind(...)`: OTLP span kind to OTel span kind mapping.
- **Dependencies:** OTel SDK (`trace`, `resource`, `instrumentation`, `codes`, `attribute`) and OTLP protos (`trace/v1`, `resource/v1`, `common/v1`).
- **Integration role:** Core bridge from wire-format OTLP traces to in-process SDK span representation for downstream exporters/processors in BuildKit tracing flow.
- **Risks/edge cases:**
  - No explicit validation of trace/span ID lengths; short/invalid byte slices become partially zero-padded IDs.
  - `Status` method assumes `s.pb.Status` non-nil when reading message (`s.pb.Status.GetMessage()` is safe via getter, but semantic mapping still coarse).
  - Event cap truncates beyond 128; dropped-event accounting relies on incoming OTLP counters.
  - `ChildSpanCount()` always `0`, so parent-child count analytics are unavailable.
  - Resource reconstruction allocates new resource objects on each call.
- **Study notes:** This file is the behavioral center of OTLP ingestion semantics (status normalization, event truncation, ID handling). For debugging trace discrepancies, compare incoming OTLP payload vs values produced here.

