# Research: sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/resource.go

Source group: `group-029096-6863c7a8104a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/attr.go`
- **Purpose**: Defines `Attr` (key + typed `Value`) and helper constructors for common attribute types.
- **Important symbols/config**: `Attr`, constructors `String/Int64/Int/Float64/Bool/Bytes/Slice/Map`, `Attr.Equal`.
- **Dependencies**: Relies on `Value` constructors and `Value.Equal` from `value.go`.
- **Integration role**: Core attribute primitive reused by `Resource`, `Scope`, `Span`, `SpanEvent`, and `SpanLink`.
- **Risks**: `Bytes/Slice/Map` explicitly assume caller will not mutate passed backing data; violating this can cause subtle aliasing/data races.
- **Study notes**: `Int` normalizes to `Int64`; equality is structural (`Key` + `Value`).

### FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/doc.go`
- **Purpose**: Package-level contract: lightweight OTLP-JSON-compatible telemetry representation.
- **Important symbols/config**: No code symbols; documentation-only.
- **Dependencies**: N/A.
- **Integration role**: Explains why this internal package exists in vendored OTel trace path.
- **Risks**: None in code; risk is misunderstanding scope (it is wire-format oriented, not full SDK model).
- **Study notes**: Treat package as serialization/data-model layer for OTLP JSON.

### FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/id.go`
- **Purpose**: Defines trace/span ID types and JSON hex encoding/decoding behavior.
- **Important symbols/config**: `TraceID [16]byte`, `SpanID [8]byte`, `IsEmpty`, `String`, `MarshalJSON`, `UnmarshalJSON`, shared `marshalJSON/unmarshalJSON`.
- **Dependencies**: `encoding/hex`, `errors`, `fmt`.
- **Integration role**: Used by `Span` and `SpanLink` to carry OTLP IDs.
- **Risks**: Empty string unmarshals to zero ID (allowed technically but semantically invalid in required fields); callers must validate requiredness.
- **Study notes**: Decoder accepts quoted/unquoted hex and validates decoded length strictly.

### FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/number.go`
- **Purpose**: Handles OTLP/protobuf JSON number duality (integer fields can appear as strings or numbers).
- **Important symbols/config**: `protoInt64`, `protoUint64`, custom `UnmarshalJSON`, accessors `Int64()/Uint64()`.
- **Dependencies**: `encoding/json`, `strconv`.
- **Integration role**: Used by span/value unmarshal paths for tolerant decoding.
- **Risks**: `UnmarshalJSON` assumes non-empty `data` (`data[0]` indexing); malformed empty payload would panic if decoder ever passed it.
- **Study notes**: Important compatibility shim for protobuf JSON encoding quirks.

### FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/resource.go`
- **Purpose**: Resource-level metadata model plus tolerant OTLP JSON decoder.
- **Important symbols/config**: `Resource{Attrs, DroppedAttrs}`, `UnmarshalJSON` supporting camelCase and snake_case dropped-count key.
- **Dependencies**: Streaming decode via `json.Decoder`; uses `Attr`.
- **Integration role**: Embedded in `ResourceSpans` as top-level resource context for spans batch.
- **Risks**: Unknown fields are silently skipped; forward-compatible but can hide producer/consumer schema mismatch.
- **Study notes**: Decoder validates object token first and then token-walks fields manually.

### FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/scope.go`
- **Purpose**: Instrumentation scope metadata model plus tolerant decoder.
- **Important symbols/config**: `Scope{Name, Version, Attrs, DroppedAttrs}`, `UnmarshalJSON`.
- **Dependencies**: Same streaming decode pattern as `Resource`; uses `Attr`.
- **Integration role**: Referenced by `ScopeSpans.Scope`.
- **Risks**: Same silent unknown-field skip behavior; no explicit validation for semantic requiredness.
- **Study notes**: Accepts both `droppedAttributesCount` and `dropped_attributes_count`.

### FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/span.go`
- **Purpose**: Main tracing data model (`Span`, events, links, enums) and OTLP JSON marshal/unmarshal logic.
- **Important symbols/config**:
  - `Span` fields for IDs, times, attrs/events/links/status, `Flags`, `Kind`.
  - `Span.MarshalJSON` normalizes times (`0` for zero/negative), custom `parentSpanId` omission behavior.
  - `Span.UnmarshalJSON` accepts camelCase/snake_case keys and uses `protoUint64` for time fields.
  - Enums/constants: `SpanFlags*`, `SpanKind*`.
  - Nested types: `SpanEvent` (with marshal/unmarshal), `SpanLink` (unmarshal).
- **Dependencies**: `TraceID/SpanID`, `Attr`, `Status`, `protoUint64`; stdlib `json/time/math/hex`.
- **Integration role**: Central payload unit under `ScopeSpans.Spans`; bridges OTLP JSON wire format to in-memory model.
- **Risks**:
  - Time conversion clamps uint64 to `math.MaxInt64`; very large timestamps lose precision/range.
  - Unknown fields skipped silently.
  - Semantic constraints (required IDs/name, end>=start) are documented but not enforced in unmarshal.
- **Study notes**: Parent span ID output is explicitly suppressed for zero value even though `SpanID` has its own marshal behavior; this avoids emitting zero ID by default.

### FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/status.go`
- **Purpose**: Span status code enum and status payload model.
- **Important symbols/config**: `StatusCode` (`Unset`, `OK`, `Error`), `StatusCode.String()`, `Status{Message, Code}`.
- **Dependencies**: None beyond basic language features.
- **Integration role**: Optional `Span.Status` terminal outcome.
- **Risks**: Unknown numeric codes stringify to placeholder; no strict validation at decode boundary.
- **Study notes**: Mirrors OTel trace API semantics for final span status.

### FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/traces.go`
- **Purpose**: Batch/container types for trace export hierarchy plus tolerant decoders.
- **Important symbols/config**: `Traces -> ResourceSpans -> ScopeSpans -> Spans`; each type has `UnmarshalJSON`; supports camel/snake keys for several fields.
- **Dependencies**: Uses `Resource`, `Scope`, `Span`; stdlib streaming JSON decode.
- **Integration role**: Top-level transport object for OTLP-like trace payloads in this internal package.
- **Risks**: Unknown fields ignored; missing required semantic fields may pass decode and fail later.
- **Study notes**: Comments clarify this mirrors OTLP data model without collector-control metadata.

### FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/value.go`
- **Purpose**: Compact tagged-union value type for OTLP attribute values with custom equality and JSON codec.
- **Important symbols/config**:
  - `Value` layout: `num` + `any` discriminator/pointer carrier; non-comparable guard `noCmp`.
  - `ValueKind` enum (`Empty/Bool/Float64/Int64/String/Bytes/Slice/Map`).
  - Constructors: `StringValue`, `Int64Value`, `Float64Value`, `BoolValue`, `BytesValue`, `SliceValue`, `MapValue`.
  - Accessors `As*`/`as*`, `Kind`, `Empty`, `Equal`, `String`.
  - JSON codec maps to OTLP oneof-style keys (`stringValue`, `intValue`, `doubleValue`, `boolValue`, `bytesValue`, `arrayValue.values`, `kvlistValue.values`).
- **Dependencies**: `unsafe`, `slices`, `cmp`, `math`, `encoding/json`, `encoding/base64`, `strconv`, `bytes`.
- **Integration role**: Fundamental typed value used by `Attr`, then transitively by resource/scope/span models.
- **Risks**:
  - Heavy `unsafe` pointer/slice/string-data usage; caller mutation/lifetime mistakes can corrupt observed values.
  - `As*` mismatch paths return zero/nil silently (TODO markers), which can mask bugs.
  - Map equality sorts by key only; duplicate keys are not prevented here (spec says keys must be unique).
  - `MarshalJSON` on empty returns `nil,nil` (produces JSON `null` behavior via caller context or omission), which may surprise integrations.
- **Study notes**: `UnmarshalJSON` intentionally uses first recognized oneof field and ignores subsequent ones; favors robustness over strictness.

