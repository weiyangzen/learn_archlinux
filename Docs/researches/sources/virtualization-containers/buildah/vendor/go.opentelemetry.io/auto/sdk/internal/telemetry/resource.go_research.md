# Research: sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/resource.go

Source group: `group-027865-0a62c31ce800`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/attr.go`
- **Purpose**: Defines `Attr` (key + `Value`) and typed constructors for OTEL attributes.
- **Important symbols/config**: `Attr`, constructors `String/Int64/Int/Float64/Bool/Bytes/Slice/Map`, `Attr.Equal`.
- **Dependencies**: Relies on `Value` constructors and `Value.Equal` from `value.go`.
- **Integration role**: Core attribute primitive reused by `Resource`, `Scope`, `Span`, `SpanEvent`, `SpanLink`, and map-like `Value` payloads.
- **Risks**: `Bytes/Slice/Map` constructors document immutability expectations but do not copy data; later mutation can silently corrupt telemetry values.
- **Study notes**: `Int` normalizes to `int64`; equality is deep through `Value.Equal`.

### `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/doc.go`
- **Purpose**: Package-level contract: lightweight OTEL telemetry model compatible with OTLP JSON protobuf encoding.
- **Important symbols/config**: No runtime symbols; documentation only.
- **Dependencies**: Conceptual dependency on OTLP JSON encoding expectations.
- **Integration role**: Sets expectations for all custom marshal/unmarshal behavior in this package.
- **Risks**: None in code; risk is drift between docs and implementation if formats evolve.
- **Study notes**: Treat this package as an internal wire-format model, not a full SDK surface.

### `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/id.go`
- **Purpose**: Implements `TraceID` and `SpanID` storage plus hex JSON encode/decode behavior.
- **Important symbols/config**: `traceIDSize=16`, `spanIDSize=8`, `IsEmpty`, `MarshalJSON`, `UnmarshalJSON`, helpers `marshalJSON/unmarshalJSON`.
- **Dependencies**: `encoding/hex`, `errors`, `fmt`.
- **Integration role**: Canonical ID handling for span/link fields across telemetry model.
- **Risks**: `UnmarshalJSON` accepts unquoted input too; invalid lengths error out; empty string maps to zero ID which may represent “unset” and needs semantic validation elsewhere.
- **Study notes**: Marshal emits `""` for empty IDs (not `null`), matching OTLP JSON conventions used in this package.

### `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/number.go`
- **Purpose**: Provides proto-compatible numeric decoders that accept either JSON number or string.
- **Important symbols/config**: `protoInt64`, `protoUint64`, `UnmarshalJSON`, accessors `Int64()/Uint64()`.
- **Dependencies**: `encoding/json`, `strconv`.
- **Integration role**: Used where OTLP JSON permits integer fields to arrive as strings (notably nanosecond timestamps and integer value fields).
- **Risks**: Assumes `data[0]` exists; malformed empty token input would panic before JSON error handling.
- **Study notes**: This abstraction centralizes dual-format decoding and reduces repetitive parsing logic in model structs.

### `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/resource.go`
- **Purpose**: Models OTEL `Resource` and custom JSON unmarshal for tolerant field parsing.
- **Important symbols/config**: `Resource{Attrs,DroppedAttrs}`, `UnmarshalJSON` accepts `droppedAttributesCount` and `dropped_attributes_count`.
- **Dependencies**: `encoding/json` streaming decoder (`Token`/`Decode`), `bytes`, `io`, `errors`, `fmt`.
- **Integration role**: Resource metadata container used by `ResourceSpans`.
- **Risks**: Unknown keys are skipped by doing nothing in `default`; if token values are not consumed, decoder behavior depends on subsequent loop progress (pattern is repeated package-wide).
- **Study notes**: Uses manual token loop mainly to support both camelCase and snake_case field aliases.

### `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/scope.go`
- **Purpose**: Represents instrumentation scope metadata and decodes OTLP JSON variants.
- **Important symbols/config**: `Scope{Name,Version,Attrs,DroppedAttrs}`, custom `UnmarshalJSON`.
- **Dependencies**: Same streaming JSON stack as `resource.go`.
- **Integration role**: Referenced by `ScopeSpans` to attribute spans to instrumentation library/scope.
- **Risks**: Same unknown-field token-consumption caveat as other custom unmarshallers.
- **Study notes**: Field aliasing (`droppedAttributesCount` vs snake_case) indicates explicit compatibility with mixed producers.

### `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/span.go`
- **Purpose**: Defines primary trace entities: `Span`, `SpanEvent`, `SpanLink`, enums (`SpanKind`, `SpanFlags`), and OTLP JSON marshal/unmarshal behavior.
- **Important symbols/config**: 
  - `Span.MarshalJSON` rewrites `StartTime/EndTime` to uint64 nanos, clamps negatives/zero.
  - `Span.UnmarshalJSON` supports camelCase + snake_case, uses `protoUint64` and clamps with `min(..., math.MaxInt64)`.
  - `ParentSpanID` marshaled specially to honor `omitempty`.
  - `SpanFlags*` bit masks and `Status` pointer semantics.
- **Dependencies**: `time`, `math`, `encoding/json`, `encoding/hex`, shared types `TraceID/SpanID/Attr/Status`.
- **Integration role**: Central event model consumed within `ScopeSpans` and eventually `Traces`.
- **Risks**: 
  - Timestamp overflow is truncated to `MaxInt64` rather than hard error.
  - Zero/invalid required semantic fields (`TraceID`, `SpanID`, `Name`) are not enforced at unmarshal layer.
  - Unknown-field handling uses same skip pattern as other files.
- **Study notes**: This file carries most protocol semantics; key area for compatibility and validation hardening.

### `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/status.go`
- **Purpose**: Declares span status model and status code enum.
- **Important symbols/config**: `StatusCode{Unset,OK,Error}`, `statusCodeStrings`, `Status{Message,Code}`, `StatusCode.String()`.
- **Dependencies**: No external packages.
- **Integration role**: Optional terminal status for spans (`Span.Status`).
- **Risks**: Unknown numeric codes stringify to placeholder, but no validation guard.
- **Study notes**: Lightweight mapping; behavior depends on upstream producers respecting OTEL status semantics.

### `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/traces.go`
- **Purpose**: Top-level OTLP-traces container types and custom decoders for nested hierarchy.
- **Important symbols/config**: `Traces`, `ResourceSpans`, `ScopeSpans`, each with `UnmarshalJSON`; schema URL fields support camel/snake aliases.
- **Dependencies**: Streaming JSON decoder packages and core model types (`Resource`, `Scope`, `Span`).
- **Integration role**: Entry-point structure for ingesting/exporting batches of trace telemetry.
- **Risks**: 
  - Semantic requirements (e.g., non-nil `scope`, valid IDs in spans) are not enforced during decode.
  - Unknown-field skip pattern repeats.
- **Study notes**: Hierarchy mirrors OTLP structure: `Traces -> ResourceSpans -> ScopeSpans -> Spans`.

### `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/value.go`
- **Purpose**: Implements compact, tagged-union-like `Value` for OTEL attribute values plus JSON encoding/decoding.
- **Important symbols/config**:
  - `Value` stores payload via `num` + `any` typed tag/pointer.
  - Kinds: `Empty/Bool/Float64/Int64/String/Bytes/Slice/Map`.
  - Constructors (`StringValue`, `Int64Value`, etc.) and accessors (`As*`, internal `as*`).
  - `Equal` deeply compares slice/map (map comparison sorts by key).
  - OTLP JSON mapping: `stringValue`, `intValue` (as string), `doubleValue`, `boolValue`, `bytesValue` (base64), `arrayValue.values`, `kvlistValue.values`.
- **Dependencies**: `unsafe`, `slices`, `cmp`, `encoding/json`, `encoding/base64`, `math`, `strconv`, `bytes`, `io`.
- **Integration role**: Fundamental typed value representation used by `Attr` and all attribute-bearing telemetry objects.
- **Risks**:
  - Heavy `unsafe` pointer/length storage means caller must preserve backing memory and avoid mutation for slices/maps/bytes.
  - `MarshalJSON` on `ValueKindEmpty` returns `nil, nil` (can produce surprising JSON behavior depending on caller).
  - `UnmarshalJSON` returns after first recognized field and ignores additional fields.
- **Study notes**: Performance/memory-oriented design trades safety for speed; immutability and lifetime guarantees are critical when constructing values.

