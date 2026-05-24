# Research: sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/resource.go

Source group: `group-027887-e146de57c3df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/attr.go`
- **Purpose:** Defines `Attr` (`key` + typed `Value`) and constructor helpers for OTLP-style attributes.
- **Important symbols/config:** `Attr`, constructors (`String`, `Int64`, `Int`, `Float64`, `Bool`, `Bytes`, `Slice`, `Map`), `Attr.Equal`.
- **Dependencies:** Relies on `Value` constructors/equality from `value.go`.
- **Integration role:** Core building block used by `Resource`, `Scope`, `Span`, `SpanEvent`, `SpanLink`.
- **Risks:** `Bytes`/`Slice`/`Map` keep caller-provided backing storage by contract (“must not be changed”), so mutation after construction can corrupt telemetry data or equality behavior.
- **Study notes:** Helper API is intentionally allocation-light and thin; semantics mostly come from `Value`.

### `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/doc.go`
- **Purpose:** Package-level statement: lightweight OTLP-JSON-compatible internal telemetry representation.
- **Important symbols/config:** No code symbols; clarifies package intent and wire-compatibility target.
- **Dependencies:** None directly.
- **Integration role:** Sets expectation for all adjacent files: compatibility-first model types and JSON codecs.
- **Risks:** None in code; only documentation drift risk if implementation diverges.
- **Study notes:** Use this as the package contract when evaluating strictness/fidelity tradeoffs elsewhere.

### `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/id.go`
- **Purpose:** Implements fixed-size `TraceID` (16 bytes) and `SpanID` (8 bytes) with string/JSON codecs.
- **Important symbols/config:** `TraceID`, `SpanID`, `IsEmpty`, `MarshalJSON`, `UnmarshalJSON`, shared `marshalJSON`/`unmarshalJSON`.
- **Dependencies:** `encoding/hex`, standard errors/formatting.
- **Integration role:** Used transitively by spans and links; enforces OTLP hex ID wire format.
- **Risks:** Accepts quoted or unquoted hex input (permissive parser); empty JSON string becomes zero ID (semantically invalid for required IDs but structurally accepted).
- **Study notes:** Length checks are strict (`invalid length for ID`), which is the key validation gate.

### `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/number.go`
- **Purpose:** Handles OTLP/protobuf JSON numeric ambiguity (integers encoded as number or string).
- **Important symbols/config:** `protoInt64`, `protoUint64`, custom `UnmarshalJSON`, accessors `Int64()`/`Uint64()`.
- **Dependencies:** `encoding/json`, `strconv`.
- **Integration role:** Consumed in span/event time parsing and int value parsing.
- **Risks:** Assumes non-empty `data` (`data[0]`); malformed decoder input could panic (normally decoder supplies valid token bytes).
- **Study notes:** This is compatibility glue for protobuf-JSON conventions, not a general numeric type.

### `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/resource.go`
- **Purpose:** Resource model (`attributes`, dropped count) plus custom OTLP JSON decode.
- **Important symbols/config:** `Resource`, `Attrs`, `DroppedAttrs`, `UnmarshalJSON` with camelCase/snake_case count aliases.
- **Dependencies:** `Attr`, streaming `json.Decoder`.
- **Integration role:** Resource metadata layer inside `ResourceSpans`.
- **Risks:** “Skip unknown” comments are misleading; unknown key values are not explicitly consumed, which can desynchronize token parsing and error on subsequent loop iterations.
- **Study notes:** Supports both `droppedAttributesCount` and `dropped_attributes_count`, useful for mixed producers.

### `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/scope.go`
- **Purpose:** Instrumentation scope identity model + JSON decoder.
- **Important symbols/config:** `Scope` (`Name`, `Version`, `Attrs`, `DroppedAttrs`), `UnmarshalJSON`.
- **Dependencies:** `Attr`, streaming `json.Decoder`.
- **Integration role:** Attached to `ScopeSpans` to identify instrumentation library scope.
- **Risks:** Same unknown-field handling issue as `resource.go` (default branch does not consume value).
- **Study notes:** Field aliases maintain compatibility across naming styles.

### `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/span.go`
- **Purpose:** Main trace payload types: `Span`, `SpanEvent`, `SpanLink`, enums (`SpanKind`, `SpanFlags`), plus OTLP JSON marshal/unmarshal.
- **Important symbols/config:**  
  - `Span.MarshalJSON`: normalizes zero/negative times to `0`, custom parent span ID omission behavior.  
  - `Span.UnmarshalJSON`: accepts camelCase/snake_case fields; parses nanos via `protoUint64`, clamps to `math.MaxInt64`.  
  - `SpanFlags*` bit masks, `SpanKind*` enum constants.
- **Dependencies:** `TraceID`/`SpanID`, `Attr`, `Status`, `protoUint64`, `time`, `math`, `encoding/json`.
- **Integration role:** Central telemetry record used inside `ScopeSpans`; events and links are embedded substructures.
- **Risks:**  
  - Unknown-field “skip” path likely broken (value not consumed).  
  - Time conversion clamps oversized uint64 to `MaxInt64`, silently saturating extreme values.  
  - Negative times cannot round-trip (marshaling forces to zero).
- **Study notes:** Strong backward-compat parsing (snake/camel aliases) suggests interoperability priority over strict validation.

### `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/status.go`
- **Purpose:** Span status model and status code enum/stringification.
- **Important symbols/config:** `StatusCode` (`Unset`, `OK`, `Error`), `Status`, `StatusCode.String`.
- **Dependencies:** None beyond package-local types.
- **Integration role:** Optional final state in `Span.Status`.
- **Risks:** Unknown numeric codes stringify to placeholder; no decode-time validation here.
- **Study notes:** Thin type wrapper around OTEL spec semantics.

### `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/traces.go`
- **Purpose:** Top-level trace container hierarchy: `Traces` -> `ResourceSpans` -> `ScopeSpans` -> `Span`.
- **Important symbols/config:** Structs and custom `UnmarshalJSON` for each level; supports `resourceSpans/resource_spans`, `scopeSpans/scope_spans`, `schemaUrl/schema_url`.
- **Dependencies:** `Resource`, `Scope`, `Span`, streaming `json.Decoder`.
- **Integration role:** Entry point for ingesting/exporting OTLP JSON traces payloads.
- **Risks:** Same decoder default-path issue (unknown key values not consumed despite “Skip unknown” comments).
- **Study notes:** Schema URL fields are explicit at resource and scope layers, matching OTEL schema propagation design.

### `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/value.go`
- **Purpose:** Compact, typed attribute value representation with custom equality/string/OTLP JSON codecs.
- **Important symbols/config:**  
  - `Value` internal layout (`num` + `any` + `noCmp`).  
  - Kinds: `ValueKindEmpty/Bool/Float64/Int64/String/Bytes/Slice/Map`.  
  - Constructors (`StringValue`, `Int64Value`, `BytesValue`, `SliceValue`, `MapValue`).  
  - Accessors (`As*`, `as*`), `Kind`, `Equal`, `MarshalJSON`, `UnmarshalJSON`.
- **Dependencies:** `unsafe`, `slices`, `cmp`, `encoding/json`, `encoding/base64`, numeric/string libs.
- **Integration role:** Fundamental value codec for all attribute-bearing telemetry entities.
- **Risks:**  
  - Heavy `unsafe` pointer usage and non-copying constructors require strict immutability/lifetime discipline from callers.  
  - `As*` mismatch paths return zero values instead of errors, which can hide bugs.  
  - `MarshalJSON` on `ValueKindEmpty` returns `nil, nil` (can be problematic if marshaled directly).  
  - Map equality sorts keys only; duplicate keys are not explicitly rejected, so semantic ambiguity can persist.
  - Unknown-key branch in `UnmarshalJSON` continues without consuming value token.
- **Study notes:** Performance-oriented design trades safety/ergonomics for low allocations and OTLP wire compatibility.

