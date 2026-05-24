# Research: sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/resource.go

Source group: `group-035554-3bfd4c3ee05d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/attr.go`
- Purpose: Defines `Attr` (key + typed `Value`) and convenience constructors for OTEL attribute creation.
- Important symbols/config: `Attr`, constructors `String/Int64/Int/Float64/Bool/Bytes/Slice/Map`, `Attr.Equal`.
- Dependencies: Internal `Value` API (`StringValue`, `MapValue`, etc.).
- Integration role: Shared low-level attribute primitive used by resource/scope/span/value structures.
- Risks: `Bytes/Slice/Map` constructors document no-mutation-after-pass; aliasing bugs possible if callers mutate backing data.
- Study notes: `Int` normalizes through `Int64`; map equality eventually depends on `Value.Equal` behavior.

## `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/doc.go`
- Purpose: Package-level docstring describing a lightweight OTLP-JSON-compatible telemetry representation.
- Important symbols/config: No runtime symbols; only package contract statement.
- Dependencies: None.
- Integration role: Clarifies this package is a transport/data model layer, not full SDK logic.
- Risks: None in code; risk is misunderstanding scope (internal representation vs full API).
- Study notes: Treat this package as serialization-focused model types for traces.

## `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/id.go`
- Purpose: Implements `TraceID` and `SpanID` fixed-size byte IDs with hex JSON encoding/decoding.
- Important symbols/config: `traceIDSize=16`, `spanIDSize=8`, `String`, `IsEmpty`, `MarshalJSON`, `UnmarshalJSON`, shared `marshalJSON`/`unmarshalJSON`.
- Dependencies: `encoding/hex`, `errors`, `fmt`.
- Integration role: Canonical ID codec used by `Span` and `SpanLink`.
- Risks: `UnmarshalJSON` accepts empty string as zero ID; semantic validity is left to higher layers. Length mismatch returns generic `"invalid length for ID"`.
- Study notes: JSON format is quoted lowercase hex; unmarshal tolerates quoted/unquoted input.

## `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/number.go`
- Purpose: Supports protobuf-JSON numeric compatibility where 64-bit ints may appear as strings or numbers.
- Important symbols/config: `protoInt64`, `protoUint64`, `UnmarshalJSON`, getters `Int64()/Uint64()`.
- Dependencies: `encoding/json`, `strconv`.
- Integration role: Used by span/value timestamp and int parsing paths to accept OTLP variants.
- Risks: Assumes non-empty JSON token (`data[0]`), so malformed empty input can panic before returning error.
- Study notes: This is decode-only glue; no custom marshal path here.

## `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/resource.go`
- Purpose: Models OTEL `Resource` attributes and dropped count with custom unmarshal.
- Important symbols/config: `Resource{Attrs, DroppedAttrs}`, field aliases `droppedAttributesCount` and `dropped_attributes_count`.
- Dependencies: `encoding/json` streaming decoder and stdlib error/io helpers.
- Integration role: Embedded in `ResourceSpans` as resource context for groups of spans.
- Risks: Unknown-field “skip” is comment-only; decoder token stream is not explicitly consumed for unknown values, which may be fragile.
- Study notes: Uses manual token loop for dual camelCase/snake_case compatibility.

## `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/scope.go`
- Purpose: Represents instrumentation scope metadata (name/version/attrs) with custom unmarshal.
- Important symbols/config: `Scope{Name, Version, Attrs, DroppedAttrs}`, dual-case dropped-count field support.
- Dependencies: Same streaming JSON pattern as `resource.go`.
- Integration role: Referenced by `ScopeSpans` to label span producer scope.
- Risks: Same unknown-field handling pattern as other manual unmarshal types.
- Study notes: OTLP compatibility handled by accepting both key naming styles.

## `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/span.go`
- Purpose: Core trace model: `Span`, `SpanEvent`, `SpanLink`, enums/constants, and OTLP JSON marshal/unmarshal behavior.
- Important symbols/config: `Span` fields, `SpanFlags*` masks, `SpanKind` constants, `MarshalJSON` time conversion, `UnmarshalJSON` key alias handling, `Status` pointer use.
- Dependencies: Internal `TraceID/SpanID`, `Attr`, `Status`, `protoUint64`; stdlib `time`, `math`, `encoding/json`, `encoding/hex`.
- Integration role: Main payload object under `ScopeSpans.Spans`; central to telemetry import/export.
- Risks: Manual unknown-field handling pattern; timestamp decode clamps to `math.MaxInt64` then `time.Unix`; semantic checks (required IDs/name, end>=start) are documented but not enforced here.
- Study notes: `ParentSpanID` marshal override prevents non-empty default JSON when parent is empty; supports both snake_case and camelCase OTLP keys.

## `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/status.go`
- Purpose: Defines span status model and status code enum/stringification.
- Important symbols/config: `StatusCode{Unset,OK,Error}`, `Status{Message,Code}`, `StatusCode.String`.
- Dependencies: None beyond language runtime.
- Integration role: Optional terminal status attached to spans.
- Risks: Unknown enum values stringify to placeholder only; no strict validation.
- Study notes: Simple mapping layer; semantics deferred to OTEL spec and producers.

## `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/traces.go`
- Purpose: Top-level OTLP traces container and hierarchy (`Traces -> ResourceSpans -> ScopeSpans -> Spans`).
- Important symbols/config: `Traces.ResourceSpans`, `ResourceSpans{Resource,ScopeSpans,SchemaURL}`, `ScopeSpans{Scope,Spans,SchemaURL}`, custom unmarshal with camel/snake aliases.
- Dependencies: `Resource`, `Scope`, `Span`; streaming JSON decoder helpers.
- Integration role: Entry point for persisted/transferred trace bundles in this package.
- Risks: Same manual decoder unknown-field pattern; pointer fields (`*Scope`, `[]*Span`) can carry nil elements if upstream decode allows.
- Study notes: Comments emphasize divergence from collector protocol metadata and schema URL scoping boundaries.

## `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/trace/internal/telemetry/value.go`
- Purpose: Implements compact tagged-union `Value` type for OTEL attribute values with custom equality and OTLP JSON codec.
- Important symbols/config: `Value{num,any}`, `ValueKind` enum, constructors (`StringValue`, `MapValue`, etc.), accessors (`As*`), `Kind`, `Equal`, `MarshalJSON`, `UnmarshalJSON`.
- Dependencies: `unsafe` memory access, `slices`/`cmp` for sorting+equality, `base64` for bytes, numeric helpers.
- Integration role: Fundamental typed payload for `Attr` across resources/scopes/spans/events/links.
- Risks: Heavy `unsafe` usage and “do not mutate after pass” contract can cause aliasing/lifetime bugs; several accessors silently return zero/nil on wrong kind; map equality sorts by key only (duplicate-key semantics ambiguous); `MarshalJSON` on empty returns `nil,nil` (caller behavior-dependent).
- Study notes: Decode accepts first recognized field and ignores remaining fields; supports both snake_case and camelCase OTLP keys; bytes decode expects base64 text.

