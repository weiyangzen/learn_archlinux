# Research: sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/resource.go

Source group: `group-029042-f95f3e89ee44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `attr.go`
**Purpose**
- Defines `Attr` (key/value pair) used across telemetry objects (`Resource`, `Scope`, `Span`, events, links).

**Important symbols/config**
- `type Attr { Key string; Value Value }` with JSON tags `key` and `value`.
- Constructors: `String`, `Int64`, `Int`, `Float64`, `Bool`, `Bytes`, `Slice`, `Map`.
- `Equal` compares both key and value via `Value.Equal`.

**Dependencies**
- Depends on `Value` constructors and `Value.Equal` from `value.go`.

**Integration role**
- Core attribute carrier for OTLP-compatible structures in this package.

**Risks**
- `Bytes`, `Slice`, `Map` document immutability expectations; mutating passed slices after construction can produce aliasing bugs due to pointer-based storage in `Value`.

**Study notes**
- Constructors are thin wrappers; behavior correctness mostly inherits from `Value` internals.

---

## `doc.go`
**Purpose**
- Package doc: lightweight OpenTelemetry telemetry representation compatible with OTLP JSON protobuf encoding.

**Important symbols/config**
- No runtime symbols; only package-level comment.

**Dependencies**
- None.

**Integration role**
- Declares the package intent and compatibility target (OTLP JSON).

**Risks**
- None in code; only potential mismatch if implementation diverges from stated compatibility.

**Study notes**
- Good anchor for interpreting custom marshal/unmarshal implementations across files.

---

## `id.go`
**Purpose**
- Implements trace/span ID types and OTLP JSON encoding/decoding helpers.

**Important symbols/config**
- Constants: `traceIDSize=16`, `spanIDSize=8`.
- Types: `TraceID [16]byte`, `SpanID [8]byte`.
- Methods: `String`, `IsEmpty`, `MarshalJSON`, `UnmarshalJSON`.
- Shared helpers: `marshalJSON`, `unmarshalJSON`.

**Dependencies**
- `encoding/hex`, `errors`, `fmt`.

**Integration role**
- Canonical ID representation used by `Span` and `SpanLink`, with strict length validation on decode.

**Risks**
- Error text says “invalid length for ID” without field context.
- Empty string unmarshals to zero ID (accepted by code though semantically invalid for required IDs at higher layers).

**Study notes**
- Unmarshal accepts quoted or unquoted hex; OTLP emitters with minor formatting differences are tolerated.

---

## `number.go`
**Purpose**
- Handles protobuf JSON number dual-format decoding (string or numeric literal).

**Important symbols/config**
- `protoInt64`, `protoUint64` internal types.
- `UnmarshalJSON` supports both `"123"` and `123`.
- Accessors: `Int64()`, `Uint64()`.

**Dependencies**
- `encoding/json`, `strconv`.

**Integration role**
- Used in `Span`/`SpanEvent` time parsing and `Value` integer parsing to match protobuf JSON rules.

**Risks**
- Direct `data[0]` indexing assumes non-empty JSON token; malformed empty input can panic before returning error.
- No range normalization for signed parse beyond `strconv` limits.

**Study notes**
- This shim avoids repeated dual-format parsing logic across multiple structs.

---

## `resource.go`
**Purpose**
- Models OTLP Resource and custom JSON decoding.

**Important symbols/config**
- `Resource` fields: `Attrs []Attr`, `DroppedAttrs uint32`.
- `UnmarshalJSON` token-walks object and accepts both camelCase and snake_case for dropped count.

**Dependencies**
- `bytes`, `encoding/json`, `errors`, `fmt`, `io`.

**Integration role**
- Embedded in `ResourceSpans` as resource-level metadata for trace batches.

**Risks**
- Unknown fields are silently skipped (forward-compatible but may hide producer mistakes).
- Manual decoder ignores duplicate keys policy (last decoded occurrence behavior is decoder-driven).

**Study notes**
- Pattern matches other files: strict outer object check + tolerant key aliases.

---

## `scope.go`
**Purpose**
- Models instrumentation scope metadata and OTLP JSON decoding.

**Important symbols/config**
- `Scope` fields: `Name`, `Version`, `Attrs`, `DroppedAttrs`.
- `UnmarshalJSON` accepts `droppedAttributesCount` and `dropped_attributes_count`.

**Dependencies**
- `bytes`, `encoding/json`, `errors`, `fmt`, `io`.

**Integration role**
- Referenced from `ScopeSpans.Scope`; binds spans to instrumentation library/scope identity.

**Risks**
- Unknown keys are ignored; missing required semantic fields are not validated here.

**Study notes**
- Mirrors `Resource` decoding style, simplifying maintenance consistency.

---

## `span.go`
**Purpose**
- Defines main trace data model (`Span`, `SpanEvent`, `SpanLink`) plus OTLP JSON marshal/unmarshal logic.

**Important symbols/config**
- `Span` includes IDs, timing, attributes, events, links, status, flags.
- `MarshalJSON` normalizes zero/negative times to `0`, encodes times as `uint64` nanos, and custom-handles `ParentSpanID` omitempty behavior.
- `UnmarshalJSON` supports snake_case and camelCase keys; parses times via `protoUint64` and clamps to `math.MaxInt64` before `time.Unix`.
- Enums/constants: `SpanFlags` masks, `SpanKind` values.
- `SpanEvent.MarshalJSON/UnmarshalJSON` and `SpanLink.UnmarshalJSON` follow same conventions.

**Dependencies**
- `bytes`, `encoding/hex`, `encoding/json`, `errors`, `fmt`, `io`, `math`, `time`.
- Internal: `TraceID`, `SpanID`, `Attr`, `Status`, `protoUint64`.

**Integration role**
- Central telemetry payload type consumed via `ScopeSpans.Spans`; maps between in-memory Go types and OTLP JSON wire shape.

**Risks**
- Semantic requirements in comments (non-empty name, valid non-zero IDs, end>=start) are not enforced programmatically.
- Negative times are silently serialized as `0`; potential data loss masking clock/path bugs.
- Unknown fields are skipped, reducing strict validation.

**Study notes**
- Manual token decoding is repetitive but gives key-alias compatibility and forward-tolerant parsing.

---

## `status.go`
**Purpose**
- Defines span status model and status code enum.

**Important symbols/config**
- `StatusCode` constants: `Unset(0)`, `OK(1)`, `Error(2)`.
- `StatusCode.String()` maps known values; unknown returns placeholder string.
- `Status` struct: `Message`, `Code`.

**Dependencies**
- None beyond language runtime.

**Integration role**
- Optional field on `Span` for final operation outcome semantics.

**Risks**
- No validation on `Code`; out-of-range values can flow through until display.

**Study notes**
- Lightweight type; behavior mostly determined by producer/consumer conventions.

---

## `traces.go`
**Purpose**
- Top-level trace container hierarchy for OTLP-like payloads: `Traces` -> `ResourceSpans` -> `ScopeSpans` -> `Span`.

**Important symbols/config**
- `Traces.ResourceSpans []*ResourceSpans`.
- `ResourceSpans`: `Resource`, `ScopeSpans`, `SchemaURL`.
- `ScopeSpans`: `Scope`, `Spans`, `SchemaURL`.
- Custom unmarshalers accept snake_case and camelCase aliases for key fields.

**Dependencies**
- `bytes`, `encoding/json`, `errors`, `fmt`, `io`.
- Internal types: `Resource`, `Scope`, `Span`.

**Integration role**
- Entry point for decoding/holding batched trace data from persistent storage or non-OTLP transport wrappers.

**Risks**
- Unknown keys skipped silently.
- Required/semantic relationships are documented but not validated (e.g., missing scope/resource details).

**Study notes**
- Decoder style is consistent with other structs, optimizing compatibility over strict schema enforcement.

---

## `value.go`
**Purpose**
- Implements polymorphic attribute value type with compact internal representation and OTLP JSON conversion.

**Important symbols/config**
- `Value` stores payload via `num uint64` + `any` discriminator/pointer; includes `noCmp` to prevent accidental comparability.
- `ValueKind` enum: `Empty`, `Bool`, `Float64`, `Int64`, `String`, `Bytes`, `Slice`, `Map`.
- Constructors: `StringValue`, `IntValue`, `Int64Value`, `Float64Value`, `BoolValue`, `BytesValue`, `SliceValue`, `MapValue`.
- Accessors/converters: `As*`, internal `as*`, `Kind`, `Empty`, `Equal`, `String`.
- JSON: marshal to OTLP oneof-style keys (`stringValue`, `intValue`, `doubleValue`, `boolValue`, `bytesValue`, `arrayValue.values`, `kvlistValue.values`); unmarshal accepts snake_case aliases and first recognized field wins.

**Dependencies**
- `bytes`, `cmp`, `encoding/base64`, `encoding/json`, `errors`, `fmt`, `io`, `math`, `slices`, `strconv`, `unsafe`.
- Internal: `Attr`, `protoInt64`.

**Integration role**
- Fundamental value engine behind all attributes across traces/resources/scopes/events/links.

**Risks**
- Heavy `unsafe` pointer/length representation requires source data immutability and careful lifetime handling.
- `As*` wrong-kind access generally returns zero/nil (or panic in `as*`), potentially hiding misuse.
- `MarshalJSON` for empty value returns `nil, nil`, which can be surprising.
- `UnmarshalJSON` ignores additional recognized fields after first; ambiguous input is silently truncated.
- Map equality sorts by key only; duplicate keys (spec-disallowed) can produce subtle compare behavior.

**Study notes**
- Design prioritizes low allocation and wire compatibility; correctness depends on callers respecting immutability contracts and kind discipline.

