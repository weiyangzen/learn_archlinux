# Research: sources/virtualization-containers/podman/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/resource.go

Source group: `group-035532-44c028498f08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/attr.go`
- **Purpose:** Defines `Attr` (attribute key/value pair) and convenience constructors for OTLP attribute values.
- **Key symbols/config:** `Attr{Key, Value}`, constructors `String/Int64/Int/Float64/Bool/Bytes/Slice/Map`, and `Attr.Equal`.
- **Dependencies:** Tight coupling to `Value` constructors and `Value.Equal` from `value.go`.
- **Integration role:** Primary API for building resource/scope/span attributes across the package.
- **Risks:** `Bytes`, `Slice`, and `Map` rely on caller immutability after passing data (documented but not enforced); violating this can mutate stored telemetry unexpectedly.
- **Study notes:** `Int` normalizes to `Int64`; map/slice attributes are represented via `Value` kinds, not native Go map types.

### `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/doc.go`
- **Purpose:** Package-level contract: lightweight OpenTelemetry representation compatible with OTLP JSON protobuf encoding.
- **Key symbols/config:** Package comment only.
- **Dependencies:** N/A directly; sets expectations for all types in package.
- **Integration role:** Clarifies this is an internal transport/encoding model, not full SDK surface.
- **Risks:** “Lightweight” implies selective behavior; consumers should not assume full spec/runtime semantics.
- **Study notes:** Useful anchor when interpreting manual JSON handling in other files.

### `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/id.go`
- **Purpose:** Implements trace/span ID types and JSON (de)serialization as hex strings.
- **Key symbols/config:** `TraceID [16]byte`, `SpanID [8]byte`, `IsEmpty`, `String`, `MarshalJSON`, `UnmarshalJSON`, shared `marshalJSON`/`unmarshalJSON`.
- **Dependencies:** `encoding/hex`, error wrapping with `fmt`.
- **Integration role:** Used by span/link structs for OTLP-compatible IDs.
- **Risks:** Empty JSON string decodes to zero ID (accepted); invalid hex length/errors return decode failures.
- **Study notes:** JSON decoding accepts quoted or unquoted raw hex bytes input; strict length check via `hex.DecodedLen`.

### `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/number.go`
- **Purpose:** Handles protobuf-JSON integer dual encoding (number or quoted string).
- **Key symbols/config:** `protoInt64`, `protoUint64`, custom `UnmarshalJSON`, accessors `Int64()`/`Uint64()`.
- **Dependencies:** `encoding/json`, `strconv`.
- **Integration role:** Used by span/event timestamp decoding and int-valued `Value` decoding to tolerate both wire encodings.
- **Risks:** `UnmarshalJSON` indexes `data[0]` without explicit empty check; malformed/empty input may panic before error path.
- **Study notes:** Decode logic is permissive for representation form, strict for numeric parse validity.

### `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/resource.go`
- **Purpose:** Defines resource metadata and custom OTLP JSON decoding.
- **Key symbols/config:** `Resource{Attrs, DroppedAttrs}`, `UnmarshalJSON` with token stream and dual key support (`droppedAttributesCount` / snake_case).
- **Dependencies:** `encoding/json.Decoder` token-based parsing, `Attr`.
- **Integration role:** Embedded in `ResourceSpans` as process/service identity context for spans.
- **Risks:** Unknown fields are skipped silently; no validation for duplicate attribute keys despite spec note.
- **Study notes:** Manual decoder favors forward compatibility and mixed key-style interop.

### `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/scope.go`
- **Purpose:** Models instrumentation scope and decodes OTLP JSON.
- **Key symbols/config:** `Scope{Name, Version, Attrs, DroppedAttrs}`, custom `UnmarshalJSON`.
- **Dependencies:** Same token-stream pattern as `resource.go`; uses `Attr`.
- **Integration role:** Attached to `ScopeSpans` to identify instrumentation library/source.
- **Risks:** Silent ignore of unknown fields; no semantic validation (e.g., empty name/version accepted).
- **Study notes:** Accepts camelCase and snake_case dropped-attribute field names for compatibility.

### `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/span.go`
- **Purpose:** Core trace model: spans, span events, links, enums, and OTLP JSON (de)serialization.
- **Key symbols/config:** `Span`, `SpanEvent`, `SpanLink`, `SpanKind`, `SpanFlags`, `MarshalJSON`/`UnmarshalJSON` methods, timestamp handling (`time.Time` <-> unix nanos), ID fields, dropped-count fields, `Status`.
- **Dependencies:** `TraceID/SpanID`, `Attr`, `Status`, `protoUint64`; stdlib `json`, `time`, `math`, `hex`.
- **Integration role:** Central data carrier beneath `Traces -> ResourceSpans -> ScopeSpans -> Span`.
- **Risks:**  
  - Zero/negative times marshaled as omitted/0 (lossy normalization).  
  - Timestamp decode clamps to `math.MaxInt64` nanoseconds (overflow-safe but lossy for huge values).  
  - Unknown JSON fields ignored; required semantic fields are not enforced at decode time.  
  - Parent span ID marshal has custom override to preserve `omitempty` behavior.
- **Study notes:** Uses manual token decoding for mixed key naming (`camelCase` + `snake_case`) and compatibility with evolving OTLP payloads.

### `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/status.go`
- **Purpose:** Defines span status model and human-readable status-code strings.
- **Key symbols/config:** `StatusCode` enum (`Unset/OK/Error`), `Status{Message, Code}`, `StatusCode.String()`.
- **Dependencies:** No external package deps.
- **Integration role:** Optional terminal status attached to `Span`.
- **Risks:** Unknown numeric codes stringify to placeholder; no validation on assignment.
- **Study notes:** Mirrors OTEL trace status semantics while keeping representation minimal.

### `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/traces.go`
- **Purpose:** Top-level container hierarchy for trace export payloads and custom decode logic.
- **Key symbols/config:** `Traces`, `ResourceSpans`, `ScopeSpans` and their `UnmarshalJSON` methods; `SchemaURL` fields; mixed key aliases (`resourceSpans` / `resource_spans`, etc.).
- **Dependencies:** `Resource`, `Scope`, `Span`; token-based JSON decoding.
- **Integration role:** Entry point for ingesting OTLP-like traces data independent of collector protocol envelope.
- **Risks:** Unknown fields ignored; pointer fields (`Scope *Scope`) may remain nil; no structural/semantic validation beyond JSON shape.
- **Study notes:** Explicitly documents divergence from collector request wrapper (data-focused payload only).

### `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/auto/sdk/internal/telemetry/value.go`
- **Purpose:** Implements compact tagged-union `Value` type for OTLP attribute values with custom equality/string/JSON behavior.
- **Key symbols/config:**  
  - `Value{num, any}` internal representation with `ValueKind`.  
  - Constructors: `StringValue`, `Int64Value`, `Float64Value`, `BoolValue`, `BytesValue`, `SliceValue`, `MapValue`.  
  - Accessors `As*` and internal `as*`.  
  - `Equal`, `String`, `MarshalJSON`, `UnmarshalJSON`.
- **Dependencies:** `unsafe` for zero-copy storage/reconstruction, `slices`/`cmp` for deterministic map-equality, base64/json/strconv/math.
- **Integration role:** Foundation for all attributes (`Attr.Value`) across resources, scopes, spans, events, links.
- **Risks:**  
  - Heavy `unsafe` use + pointer/length storage means caller must preserve backing memory lifetime/immutability (especially bytes/slices/maps).  
  - `As*` on wrong kind returns zero/nil silently (TODO error handling).  
  - `MarshalJSON` on empty returns `nil, nil` (can be surprising for generic JSON callers).  
  - `UnmarshalJSON` accepts first recognized field and ignores additional ones.
- **Study notes:** `Equal` normalizes map order by sorting `Attr.Key`; bytes decode expects base64 OTLP JSON form; representation is optimized for low overhead over safety.

