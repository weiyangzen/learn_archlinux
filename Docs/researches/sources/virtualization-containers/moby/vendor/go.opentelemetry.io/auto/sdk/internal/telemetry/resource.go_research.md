# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/resource.go

Source group: `group-034124-570da3a68b77`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/attr.go`
- Purpose: Defines `Attr` (key + typed `Value`) and helper constructors for OTEL attribute creation.
- Important symbols/configuration: `Attr`, constructors `String/Int64/Int/Float64/Bool/Bytes/Slice/Map`, `Attr.Equal`.
- Dependencies: Internal `Value` type and constructors from `value.go`.
- Integration role: Core attribute unit reused by `Resource`, `Scope`, `Span`, `SpanEvent`, `SpanLink`, and map-like value encoding.
- Risks: `Bytes`, `Slice`, `Map` explicitly rely on caller not mutating passed data afterward; violating this can cause aliasing/data corruption because `Value` stores pointers.
- Study notes: `Int` is normalized via `Int64`; equality is delegated to deep `Value.Equal` semantics.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/doc.go`
- Purpose: Package-level contract: lightweight telemetry representations compatible with OTLP JSON protobuf encoding.
- Important symbols/configuration: `package telemetry` doc comment.
- Dependencies: None (documentation-only).
- Integration role: Clarifies design target for all files in this package (transport-compatible, minimal model layer).
- Risks: None in code; risk is interpretation drift if future structs stop matching OTLP JSON expectations.
- Study notes: Treat this file as scope statement for all custom marshal/unmarshal behavior.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/id.go`
- Purpose: Implements trace/span ID types and JSON hex encoding/decoding helpers.
- Important symbols/configuration: `TraceID` (`[16]byte`), `SpanID` (`[8]byte`), `IsEmpty`, `MarshalJSON`, `UnmarshalJSON`, shared `marshalJSON`/`unmarshalJSON`.
- Dependencies: `encoding/hex`, `errors`, `fmt`.
- Integration role: Used by span/link structs for OTLP `traceId`/`spanId` fields and empty-ID handling (`""`).
- Risks: `unmarshalJSON` allows unquoted input and empty input; empty decodes to zero ID (may represent invalid IDs semantically but accepted structurally).
- Study notes: Length checks are strict via `hex.DecodedLen`; parse errors include source string context.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/number.go`
- Purpose: Handles protobuf JSON numeric dual-format (string or number) for 64-bit ints.
- Important symbols/configuration: `protoInt64`, `protoUint64`, `UnmarshalJSON`, accessors `Int64()`/`Uint64()`.
- Dependencies: `encoding/json`, `strconv`.
- Integration role: Used by unmarshallers (`Span`, `SpanEvent`, `Value`) where OTLP JSON may encode integer-like fields as strings.
- Risks: `UnmarshalJSON` directly reads `data[0]`; invalid/empty token input could panic if called with zero-length bytes.
- Study notes: This type is decoding-focused; no custom `MarshalJSON`, so outbound formatting is controlled elsewhere.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/resource.go`
- Purpose: Models OTEL resource and custom OTLP JSON decoding with flexible field naming.
- Important symbols/configuration: `Resource{Attrs, DroppedAttrs}`, `UnmarshalJSON` handling `attributes`, `droppedAttributesCount` and snake_case alias.
- Dependencies: `bytes`, `encoding/json`, `errors`, `fmt`, `io`.
- Integration role: Embedded in `ResourceSpans` (traces envelope).
- Risks: Unknown fields are ignored; malformed structures can silently lose data not explicitly handled.
- Study notes: Decoder-token loop pattern recurs across package for resilient partial decoding.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/scope.go`
- Purpose: Models instrumentation scope metadata and decodes OTLP JSON.
- Important symbols/configuration: `Scope{Name, Version, Attrs, DroppedAttrs}`, `UnmarshalJSON` supports camelCase + snake_case dropped-count key.
- Dependencies: `bytes`, `encoding/json`, `errors`, `fmt`, `io`.
- Integration role: Referenced by `ScopeSpans.Scope` to identify producing library/instrumentation.
- Risks: Same permissive unknown-field skipping; partial/unknown keys won’t error.
- Study notes: `Scope` and `Resource` unmarshallers are structurally parallel, simplifying reasoning and maintenance.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/span.go`
- Purpose: Main trace payload model (`Span`, events, links, kinds/flags) plus OTLP JSON marshal/unmarshal logic.
- Important symbols/configuration: `Span`, `SpanEvent`, `SpanLink`, enums `SpanFlags`, `SpanKind`; custom `MarshalJSON` for nanosecond timestamps and parent span ID omission behavior; custom decoders accept camelCase/snake_case.
- Dependencies: `bytes`, `encoding/hex`, `encoding/json`, `errors`, `fmt`, `io`, `math`, `time`; plus local `TraceID`, `SpanID`, `Attr`, `Status`, `protoUint64`.
- Integration role: Central data model consumed under `ScopeSpans.Spans`; ties together IDs, attributes, status, events, links.
- Risks: Timestamp decode clamps `uint64` to `math.MaxInt64` and converts to `time.Unix`; very large values lose precision/range silently. Unknown fields skipped. Negative/zero time handling on marshal normalizes to `0`.
- Study notes: Explicit parent-span custom handling avoids non-empty default marshal behavior from fixed-size `SpanID` + `omitempty`.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/status.go`
- Purpose: Span status model and status-code enum/stringer.
- Important symbols/configuration: `StatusCode` constants (`Unset`, `OK`, `Error`), `Status{Message, Code}`, `StatusCode.String()`.
- Dependencies: None external.
- Integration role: Optional terminal outcome embedded in `Span.Status`.
- Risks: Unknown enum values stringify to placeholder; no validation at decode time.
- Study notes: Keeps status representation minimal, aligned with OTEL trace API semantics.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/traces.go`
- Purpose: Top-level traces envelope (`Traces -> ResourceSpans -> ScopeSpans -> Span`) and OTLP JSON decoding.
- Important symbols/configuration: `Traces`, `ResourceSpans`, `ScopeSpans`, each with custom `UnmarshalJSON`; schema URL fields with camelCase/snake_case support.
- Dependencies: `bytes`, `encoding/json`, `errors`, `fmt`, `io`; plus local `Resource`, `Scope`, `Span`.
- Integration role: Entry point for ingesting batched trace data independent of full collector protocol control metadata.
- Risks: Decoder ignores unknown keys; if upstream schema evolves, new fields are dropped unless code updates.
- Study notes: Comments explicitly call out coupling to OTLP request schema evolution.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/value.go`
- Purpose: Implements compact tagged-union `Value` for OTEL attribute values with custom equality and OTLP JSON translation.
- Important symbols/configuration: `Value{num, any}`, pointer-tag helper types (`stringptr`, `bytesptr`, `sliceptr`, `mapptr`), `ValueKind`, constructors (`StringValue`, `Int64Value`, etc.), accessors (`As*`/`as*`), `Equal`, `String`, `MarshalJSON`, `UnmarshalJSON`.
- Dependencies: `bytes`, `cmp`, `encoding/base64`, `encoding/json`, `errors`, `fmt`, `io`, `math`, `slices`, `strconv`, `unsafe`.
- Integration role: Foundational typed payload for every `Attr`; enables primitive/scalar/array/map OTLP value shapes.
- Risks: Heavy `unsafe` pointer/length storage means lifetime and immutability assumptions are critical; mutating source slices/maps after construction can corrupt behavior. Some `As*` return zero values on type mismatch (TODO error handling), potentially masking bugs. `MarshalJSON` for empty returns `nil,nil`, which can be surprising in generic JSON workflows.
- Study notes: Map equality is key-order-insensitive via sort; unmarshal accepts first recognized value key and ignores additional ones.

