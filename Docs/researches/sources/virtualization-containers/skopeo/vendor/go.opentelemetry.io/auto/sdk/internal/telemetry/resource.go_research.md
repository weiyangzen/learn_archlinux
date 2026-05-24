# Research: sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/resource.go

Source group: `group-037436-c04e34c6c630`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/attr.go`
- **Purpose:** Defines `Attr` (key/value attribute) plus typed constructors for OTEL attribute creation.
- **Important symbols/config:** `Attr{Key, Value}`, helpers `String/Int64/Int/Float64/Bool/Bytes/Slice/Map`, `Equal`.
- **Dependencies:** Tight coupling to `Value` APIs in `value.go`.
- **Integration role:** Canonical attribute entry type used across `Resource`, `Scope`, `Span`, `SpanEvent`, `SpanLink`.
- **Risks:** `Bytes/Slice/Map` rely on caller immutability after pass-in; mutating backing memory can corrupt telemetry state.
- **Study notes:** `Int` normalizes to `Int64`; equality delegates deep comparison to `Value.Equal`.

### `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/doc.go`
- **Purpose:** Package-level intent: lightweight OTEL telemetry model compatible with OTLP JSON protobuf encoding.
- **Important symbols/config:** No runtime symbols; this is package contract/documentation.
- **Dependencies:** N/A directly.
- **Integration role:** Frames why this vendored package reimplements data types/JSON handling instead of importing heavier OTEL SDK internals.
- **Risks:** Documentation-only; no executable risk.
- **Study notes:** “Lightweight + OTLP JSON compatible” explains manual `UnmarshalJSON` implementations in other files.

### `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/id.go`
- **Purpose:** Encodes/decodes OTEL `TraceID` (16-byte) and `SpanID` (8-byte), including JSON hex wire format.
- **Important symbols/config:** `TraceID`, `SpanID`, `MarshalJSON`, `UnmarshalJSON`, shared `marshalJSON/unmarshalJSON`, size constants.
- **Dependencies:** `encoding/hex`, `errors`, `fmt`.
- **Integration role:** Core identity fields consumed by `Span` and `SpanLink` parsing/serialization.
- **Risks:** Empty string unmarshals to zero ID (accepted); callers must validate required IDs at higher layers.
- **Study notes:** Supports quoted/unquoted hex input; strict length check guards malformed IDs.

### `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/number.go`
- **Purpose:** Handles protobuf JSON quirk where integer fields may be numeric or string-encoded.
- **Important symbols/config:** `protoInt64`, `protoUint64`, custom `UnmarshalJSON`, accessor methods.
- **Dependencies:** `encoding/json`, `strconv`.
- **Integration role:** Used by span/event time fields and integer-like JSON values to accept both encodings.
- **Risks:** Assumes non-empty `data` (`data[0]` indexing); malformed empty input would panic before JSON error handling.
- **Study notes:** Keeps decoding permissive while normalizing downstream code to native integer types.

### `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/resource.go`
- **Purpose:** Defines resource metadata (`attributes`, dropped-count) with custom OTLP JSON decoding.
- **Important symbols/config:** `Resource{Attrs, DroppedAttrs}`, supports both `droppedAttributesCount` and `dropped_attributes_count`.
- **Dependencies:** `bytes`, `encoding/json`, `errors`, `fmt`, `io`.
- **Integration role:** Embedded in `ResourceSpans` as resource-level context for all associated spans.
- **Risks:** “Skip unknown” branch does not consume unknown value tokens; unknown fields can desynchronize decoder.
- **Study notes:** Uses token-stream decoder for field alias handling rather than struct tags alone.

### `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/scope.go`
- **Purpose:** Models instrumentation scope (`name`, `version`, attrs, dropped count) and decodes OTLP JSON.
- **Important symbols/config:** `Scope`, dual field-name support for dropped count.
- **Dependencies:** Same streaming JSON stack as `resource.go`.
- **Integration role:** Referenced from `ScopeSpans` to annotate producer library/version for grouped spans.
- **Risks:** Same unknown-field token consumption issue as other manual decoders.
- **Study notes:** Scope-level attrs are separate from span attrs; both may coexist in payload interpretation.

### `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/span.go`
- **Purpose:** Main tracing model: `Span`, `SpanEvent`, `SpanLink`, enums/flags, and OTLP JSON marshal/unmarshal logic.
- **Important symbols/config:** `SpanKind`, `SpanFlags*` masks, time fields serialized as unix nanos, support for camelCase + snake_case keys, `Status`.
- **Dependencies:** `encoding/json`, `encoding/hex`, `math`, `time`, plus local `TraceID/SpanID/Attr/Status/protoUint64`.
- **Integration role:** Central payload object under `ScopeSpans.Spans`; bridges in-memory representation with OTLP JSON transport.
- **Risks:** Unknown-field “skip” does not decode value; required-field semantics (`TraceID`, `SpanID`, `Name`) are documented but not enforced in unmarshal.
- **Study notes:** `MarshalJSON` zeroes negative/zero times and customizes parent span serialization; time decode clamps `uint64` to `MaxInt64`.

### `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/status.go`
- **Purpose:** Defines span status model and status-code enum/stringification.
- **Important symbols/config:** `StatusCode` (`Unset/OK/Error`), `Status{Message, Code}`, `String()`.
- **Dependencies:** None beyond language runtime.
- **Integration role:** Optional `Span.Status` endpoint classification for success/error semantics.
- **Risks:** Unknown numeric codes stringify to placeholder; no validation prevents unsupported values.
- **Study notes:** Enum values align with OTEL trace status semantics.

### `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/traces.go`
- **Purpose:** Top-level container hierarchy for OTLP traces: `Traces -> ResourceSpans -> ScopeSpans -> Spans`.
- **Important symbols/config:** Schema URL fields at resource/scope layers; pointer-heavy collections for optionality.
- **Dependencies:** Streaming JSON decode stack; local `Resource`, `Scope`, `Span`.
- **Integration role:** Entry point for whole trace payload ingestion/export in this package.
- **Risks:** Same unknown-field handling gap in manual decoders; may fail or misparse forward-compatible fields.
- **Study notes:** Explicitly distinguishes this data container from collector protocol control/metadata.

### `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/value.go`
- **Purpose:** Implements compact tagged-union `Value` for OTEL attribute types, with JSON OTLP encoding/decoding and equality/stringification.
- **Important symbols/config:** `Value{num, any}`, `ValueKind` enum, constructors (`StringValue`, `Int64Value`, etc.), `As*` accessors, `MarshalJSON/UnmarshalJSON`, map/slice handling.
- **Dependencies:** `unsafe`, `encoding/json`, `encoding/base64`, `math`, `slices`, `cmp`, `strconv`, `bytes`, `fmt`, `io`.
- **Integration role:** Core value engine behind every `Attr`; supports primitives, bytes, arrays, kv-lists required by OTLP.
- **Risks:** Uses `unsafe` pointers and aliasing; caller-mutated backing data can violate immutability assumptions; unknown-field handling in decoder has the same token-consumption flaw; many typed `As*` methods silently return zero/nil on kind mismatch.
- **Study notes:** `Map` equality is order-insensitive via key sort; `MarshalJSON` emits OTLP “oneof”-style keys (`stringValue`, `intValue`, etc.); empty value marshals to `nil` bytes (not `{}`).

