# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/resource.go

Source group: `group-034210-d4dd69253a88`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/attr.go`
- **Purpose:** Defines `Attr` (key/value attribute) and typed constructors used across telemetry entities (`Span`, `Resource`, `Scope`, etc.).
- **Important symbols/config:** `Attr{Key, Value}`; builders `String`, `Int64`, `Int`, `Float64`, `Bool`, `Bytes`, `Slice`, `Map`; `Attr.Equal`.
- **Dependencies:** Tight coupling to `Value` and its constructors/equality.
- **Integration role:** Canonical attribute representation for OTLP-compatible JSON payloads in this internal package.
- **Risks:** `Bytes`/`Slice`/`Map` rely on caller immutability after pass-in (shared backing memory expectations).
- **Study notes:** `Int` is normalized to `Int64`; map equality behavior is delegated to `Value.Equal` (which sorts by key).

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/doc.go`
- **Purpose:** Package-level contract: lightweight OpenTelemetry telemetry model aligned with OTLP JSON protobuf encoding.
- **Important symbols/config:** Documentation only; no runtime symbols.
- **Dependencies:** Conceptual dependency on OTLP JSON encoding semantics.
- **Integration role:** Sets scope/intent for all types in `internal/telemetry`.
- **Risks:** None in code; main risk is consumers assuming full OTLP surface/validation when this is a lightweight internal model.
- **Study notes:** Internal import path indicates not intended as external stable API.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/id.go`
- **Purpose:** Implements trace/span ID types with hex string and JSON conversion.
- **Important symbols/config:** `TraceID [16]byte`, `SpanID [8]byte`, `IsEmpty`, `String`, `MarshalJSON`, `UnmarshalJSON`, shared `marshalJSON`/`unmarshalJSON`.
- **Dependencies:** `encoding/hex`, `errors`, `fmt`.
- **Integration role:** Used by `Span`/`SpanLink` for OTLP `traceId`/`spanId` wire format.
- **Risks:** Empty JSON string unmarshals as zero ID (accepted syntactically, may be semantically invalid); strict decoded length enforcement rejects malformed IDs.
- **Study notes:** Unmarshal accepts both quoted and unquoted hex payloads; marshal always emits quoted lowercase hex.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/number.go`
- **Purpose:** Handles protobuf-JSON integer duality (64-bit ints encoded as string or number).
- **Important symbols/config:** `protoInt64`, `protoUint64`, custom `UnmarshalJSON`, accessors `Int64()`/`Uint64()`.
- **Dependencies:** `encoding/json`, `strconv`.
- **Integration role:** Used by span/value decoding paths for `*_unix_nano` and `intValue`.
- **Risks:** Uses `data[0]` without explicit empty-length guard (depends on JSON decoder not passing empty token bytes).
- **Study notes:** Decoding is permissive for both OTLP styles, improving interoperability.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/resource.go`
- **Purpose:** Models OTLP `Resource` and custom JSON decode.
- **Important symbols/config:** `Resource{Attrs, DroppedAttrs}`; supports both `droppedAttributesCount` and `dropped_attributes_count`.
- **Dependencies:** `encoding/json` streaming decoder over `bytes.Reader`; `errors`, `fmt`, `io`.
- **Integration role:** Attached to `ResourceSpans` as resource-level metadata for traces.
- **Risks:** “Skip unknown” branches do not consume unknown values; decoder can desynchronize on unexpected fields.
- **Study notes:** No explicit uniqueness enforcement for attribute keys despite spec comment.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/scope.go`
- **Purpose:** Models instrumentation scope metadata and custom JSON decode.
- **Important symbols/config:** `Scope{Name, Version, Attrs, DroppedAttrs}`; camelCase + snake_case support for dropped count.
- **Dependencies:** Same streaming decode stack as `resource.go`.
- **Integration role:** Referenced by `ScopeSpans.Scope` to attribute spans to instrumentation library/scope.
- **Risks:** Same unknown-field consumption issue in decoder default branch.
- **Study notes:** Scope is optional upstream (`*Scope` in `ScopeSpans`), enabling unknown/empty scope representation.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/span.go`
- **Purpose:** Core trace data model (`Span`, `SpanEvent`, `SpanLink`) plus OTLP JSON marshal/unmarshal logic and enums.
- **Important symbols/config:**  
  - Types: `Span`, `SpanEvent`, `SpanLink`, `SpanKind`, `SpanFlags`, flag masks, dropped-count fields, `Status`.  
  - Marshal behavior: time fields serialized as unix nanos (`uint64`), negative/zero times clamped to `0`; `ParentSpanID` manually omitted when empty.  
  - Unmarshal behavior: accepts camelCase and snake_case keys; parses nanos via `protoUint64`; clamps >`math.MaxInt64`.
- **Dependencies:** `encoding/json`, `encoding/hex`, `time`, `math`, decoder utilities and local ID/number/value/resource types.
- **Integration role:** Main wire-compatible span payload used under `Traces -> ResourceSpans -> ScopeSpans -> Spans`.
- **Risks:** No semantic validation for required fields (IDs/name/time ordering); unknown-field default paths do not consume values; clamping large timestamps can hide overflow-origin data issues.
- **Study notes:** Enum values start at OTLP-compatible numeric values (`SpanKindInternal=1` etc.); flags model matches W3C trace-context bit interpretation.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/status.go`
- **Purpose:** Span status model and status code enum/stringification.
- **Important symbols/config:** `StatusCode` (`Unset=0`, `OK=1`, `Error=2`), `Status{Message, Code}`, `StatusCode.String()`.
- **Dependencies:** None beyond language runtime.
- **Integration role:** Optional terminal status attached to `Span.Status`.
- **Risks:** Unknown code values stringify to placeholder only; no validation/conversion layer.
- **Study notes:** Mirrors OpenTelemetry trace API status semantics.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/traces.go`
- **Purpose:** Top-level trace container types and OTLP JSON decode (`Traces`, `ResourceSpans`, `ScopeSpans`).
- **Important symbols/config:**  
  - `Traces{ResourceSpans}`  
  - `ResourceSpans{Resource, ScopeSpans, SchemaURL}`  
  - `ScopeSpans{Scope *Scope, Spans, SchemaURL}`  
  - camelCase/snake_case aliases for selected fields.
- **Dependencies:** Streaming JSON decode stack; local `Resource`, `Scope`, `Span`.
- **Integration role:** Entry/root object for reading OTLP-like trace export payloads.
- **Risks:** Same unknown-field skip desynchronization pattern; partial decode may fail on forward-added fields despite comments implying tolerance.
- **Study notes:** Schema URL fields preserve schema evolution metadata per OTEL conventions.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/value.go`
- **Purpose:** Implements dynamically typed telemetry values with compact internal representation and OTLP JSON encode/decode.
- **Important symbols/config:**  
  - `Value{num, any}` with `ValueKind` enum (`Empty/Bool/Float64/Int64/String/Bytes/Slice/Map`).  
  - Constructors: `StringValue`, `Int64Value`, `Float64Value`, `BoolValue`, `BytesValue`, `SliceValue`, `MapValue`.  
  - Accessors `As*`, internal `as*`, `Kind`, `Equal`, `String`, JSON marshal/unmarshal.
- **Dependencies:** `unsafe`, `slices`, `cmp`, `math`, `encoding/json`, `encoding/base64`, `strconv`, `bytes`, `io`, `fmt`.
- **Integration role:** Shared value substrate for attributes in spans/resources/scopes/events/links/status-adjacent metadata.
- **Risks:**  
  - Heavy `unsafe` pointer/slice/string data usage requires strict immutability/lifetime discipline from callers.  
  - `As*` wrong-kind calls silently return zero values (TODOs indicate missing error signaling).  
  - `MarshalJSON` for `ValueKindEmpty` returns `nil, nil` (can be problematic if marshaled standalone).  
  - Unknown JSON key path does not consume value before loop continue, risking decode failure.
- **Study notes:** Map equality is order-insensitive via key sort copy; bytes JSON decode expects base64 text (OTLP-compatible).

