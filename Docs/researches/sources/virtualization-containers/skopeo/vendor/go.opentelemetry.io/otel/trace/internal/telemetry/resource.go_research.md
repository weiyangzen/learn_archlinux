# Research: sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/resource.go

Source group: `group-037458-fbeb648a0e80`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [attr.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/attr.go)
- **Purpose:** Defines `Attr` (key/value pair) and convenience constructors for OTLP-style attribute creation.
- **Important symbols/config:** `Attr{Key, Value}`, constructors `String/Int64/Int/Float64/Bool/Bytes/Slice/Map`, and `Attr.Equal`.
- **Dependencies:** Strongly coupled to `Value` APIs (`StringValue`, `MapValue`, etc.) in `value.go`.
- **Integration role:** Core attribute primitive reused by `Resource`, `Scope`, `Span`, `SpanEvent`, and `SpanLink`.
- **Risks:** `Bytes/Slice/Map` constructors retain caller-backed memory (explicitly documented); mutation after passing can corrupt serialized/equality behavior.
- **Study notes:** Equality is deep via `Value.Equal`; map comparison semantics are delegated there (including key-based sort logic).

## [doc.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/doc.go)
- **Purpose:** Package-level statement: lightweight telemetry model compatible with OTLP JSON protobuf encoding.
- **Important symbols/config:** No code symbols; establishes package contract and scope.
- **Dependencies:** None directly.
- **Integration role:** Documents why this package exists instead of using full generated OTLP protobuf structs.
- **Risks:** “Lightweight” implies intentional feature subset; behavior may diverge from full upstream proto/runtime features.
- **Study notes:** Treat this package as an internal JSON-interop layer, not a general OTEL SDK surface.

## [id.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/id.go)
- **Purpose:** Implements fixed-size `TraceID` (16 bytes) and `SpanID` (8 bytes), plus JSON hex encoding/decoding helpers.
- **Important symbols/config:** `traceIDSize`, `spanIDSize`, `TraceID/SpanID.String`, `IsEmpty`, `MarshalJSON`, `UnmarshalJSON`, shared `marshalJSON/unmarshalJSON`.
- **Dependencies:** `encoding/hex`, `errors`, `fmt`; used by span/link structs.
- **Integration role:** Ensures OTLP JSON ID format (hex string) and empty-id behavior (`""` maps to zero-value ID).
- **Risks:** Empty JSON string silently accepted as zero ID; semantic validity (non-zero required for many fields) is not enforced here.
- **Study notes:** `unmarshalJSON` accepts quoted and unquoted hex; validates decoded length exactly.

## [number.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/number.go)
- **Purpose:** Supports OTLP JSON numeric dual-format fields (number or quoted number) via `protoInt64`/`protoUint64`.
- **Important symbols/config:** `UnmarshalJSON` on both proto wrappers; accessors `Int64()` and `Uint64()`.
- **Dependencies:** `encoding/json`, `strconv`.
- **Integration role:** Used by timestamp and integer decoding paths (notably in `span.go` and `value.go`).
- **Risks:** `data[0]` is read without length guard; malformed direct calls with empty input could panic.
- **Study notes:** These types normalize heterogeneous wire formats before assigning to strong Go types.

## [resource.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/resource.go)
- **Purpose:** Models OTEL `Resource` and custom JSON decoding.
- **Important symbols/config:** `Resource{Attrs, DroppedAttrs}`; accepts both `droppedAttributesCount` and `dropped_attributes_count`.
- **Dependencies:** `encoding/json` streaming decoder plus `Attr`.
- **Integration role:** Root metadata block for `ResourceSpans` in `traces.go`.
- **Risks:** `UnmarshalJSON` default case says “skip unknown” but does not consume unknown field values; unknown keys can break decoding.
- **Study notes:** Decoder is token-driven for field alias handling and loose schema compatibility (camelCase + snake_case).

## [scope.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/scope.go)
- **Purpose:** Represents instrumentation scope metadata and decodes OTLP JSON variants.
- **Important symbols/config:** `Scope{Name, Version, Attrs, DroppedAttrs}`; dual field-name support for dropped attrs.
- **Dependencies:** `Attr`, `encoding/json` token decoder.
- **Integration role:** Embedded in `ScopeSpans` to attribute spans to instrumentation library/scope.
- **Risks:** Same unknown-field handling issue as `resource.go` (unknown values are not actually consumed).
- **Study notes:** Mirrors Resource decoder style, indicating a package-wide manual-unmarshal pattern.

## [span.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/span.go)
- **Purpose:** Defines primary tracing entities (`Span`, `SpanEvent`, `SpanLink`), enums/flags, and OTLP JSON marshal/unmarshal behavior.
- **Important symbols/config:** `Span`, `SpanKind`, `SpanFlags*` masks, `SpanEvent`, `SpanLink`; custom marshal for nanos timestamps and parent span ID omission.
- **Dependencies:** Internal `TraceID/SpanID`, `Attr`, `Status`, `protoUint64`; stdlib `json`, `time`, `math`, `hex`.
- **Integration role:** Core payload model under `ScopeSpans.Spans`; bridges in-memory Go types with OTLP JSON wire shape.
- **Risks:**  
  - Unknown-field “skip” comments are misleading; default branches do not consume values, so unknown keys may fail decode.  
  - Negative/zero times are coerced to `0` on marshal; semantic distinction between unset/invalid can be lost.  
  - Required semantic constraints (non-empty name, valid non-zero IDs, end>=start) are documented but not enforced.
- **Study notes:** Timestamp decode clamps uint64 nanos to `math.MaxInt64` before `time.Unix(0, v)` to prevent overflow.

## [status.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/status.go)
- **Purpose:** Span status model and status-code enum/stringifier.
- **Important symbols/config:** `StatusCode{Unset,OK,Error}`, `statusCodeStrings`, `Status{Message, Code}`.
- **Dependencies:** None beyond core language.
- **Integration role:** Optional terminal status attached to `Span.Status`.
- **Risks:** Unknown numeric status code is possible and stringifies to placeholder; no validation during decode.
- **Study notes:** Enum values align with OTEL trace status semantics.

## [traces.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/traces.go)
- **Purpose:** Defines top-level OTLP traces container hierarchy: `Traces -> ResourceSpans -> ScopeSpans -> Spans`.
- **Important symbols/config:** `Traces.ResourceSpans`, `ResourceSpans{Resource, ScopeSpans, SchemaURL}`, `ScopeSpans{Scope, Spans, SchemaURL}`; supports camelCase/snake_case keys.
- **Dependencies:** `Resource`, `Scope`, `Span`, plus `encoding/json` token decoder pattern.
- **Integration role:** Entry point for ingest/export of trace batches in this package’s lightweight model.
- **Risks:** Same manual-decoder unknown-field consumption bug pattern across all three `UnmarshalJSON` implementations.
- **Study notes:** Comments clarify this is data model parity with OTLP payload content, excluding OTLP transport control metadata.

## [value.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/value.go)
- **Purpose:** Implements a compact tagged-union `Value` type for OTEL attribute values (scalar, bytes, array, kvlist) with custom JSON codec.
- **Important symbols/config:**  
  - Kind system: `ValueKind*` + `Kind()/Empty()/Equal()/String()`.  
  - Constructors: `StringValue`, `Int64Value`, `Float64Value`, `BoolValue`, `BytesValue`, `SliceValue`, `MapValue`.  
  - Unsafe-backed storage using pointer aliases (`stringptr`, `bytesptr`, `sliceptr`, `mapptr`) and `num` length/value field.
- **Dependencies:** `unsafe`, `slices`, `cmp`, `math`, `encoding/json`, `encoding/base64`, `protoInt64`.
- **Integration role:** Fundamental value carrier for all telemetry attributes; serialization format matches OTLP `AnyValue`-style fields.
- **Risks:**  
  - Heavy `unsafe` usage assumes backing memory lifetime/immutability; caller mutation or short-lived buffers can create subtle bugs.  
  - Unknown-field branch in `UnmarshalJSON` uses `continue` without consuming value token, so decode may fail on unknown keys.  
  - `MarshalJSON` returns `nil, nil` for empty value, which may produce surprising caller behavior.
- **Study notes:** Map equality normalizes order by sorting keys first; duplicate keys are not deduplicated, so equal-key collisions can still be ambiguous semantically.

