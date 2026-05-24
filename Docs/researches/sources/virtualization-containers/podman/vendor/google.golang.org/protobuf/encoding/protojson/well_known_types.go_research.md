# Research: sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/encoding/protojson/well_known_types.go

Source group: `group-035994-24ea856314ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/encoding/protojson/decode.go`

- **Purpose**
  - Implements core JSON → protobuf decoding for `protojson.Unmarshal` and `UnmarshalOptions`.
  - Parses generic messages, scalar/list/map fields, oneofs, extensions, and unknown-field behavior.
- **Important symbols / configuration**
  - `UnmarshalOptions`: `AllowPartial`, `DiscardUnknown`, `Resolver`, `RecursionLimit`.
  - `unmarshal`: resets target message, applies defaults (`GlobalTypes`, `DefaultRecursionLimit`), enforces EOF and initialization checks.
  - `decoder.unmarshalMessage`: main object parser with duplicate field/oneof detection and extension resolution (`[ext.name]` syntax).
  - Scalar helpers: `unmarshalInt/Uint/Float/Bytes/Enum`, including quoted-number support and special float strings (`NaN`, `Infinity`).
  - Collection helpers: `unmarshalList`, `unmarshalMap`, `unmarshalMapKey`.
- **Dependencies**
  - Internal JSON tokenizer (`internal/encoding/json`), recursion defaults (`protowire`), reflection (`protoreflect`), registries (`protoregistry`), and well-known-type hook (`wellKnownTypeUnmarshaler`).
- **Integration role**
  - Central decode path for all package-level unmarshal flows; well-known types are dispatched before generic field walking.
- **Risks / edge cases**
  - `proto.Reset(m)` clears existing state before parsing; partial decode may leave partially populated message on error.
  - Strict duplicate handling for fields/map keys/oneofs can reject permissive JSON producers.
  - `DiscardUnknown` can silently drop unknown enum names/fields, hiding schema drift.
  - Recursion limit exhaustion on deeply nested data.
  - Map keys must parse from JSON object names; type mismatches fail hard.
- **Study notes**
  - This file is the “generic engine”; custom semantics are delegated to `well_known_types.go`.
  - Error reporting includes line/column from tokenizer, useful for debugging malformed JSON payloads.

---

## `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/encoding/protojson/doc.go`

- **Purpose**
  - Package-level contract: `protojson` provides protobuf JSON encoding/decoding per protobuf JSON mapping spec.
- **Important symbols / configuration**
  - No executable symbols; documentation-only file.
- **Dependencies**
  - Conceptually depends on protobuf JSON spec (`protobuf.dev` link in comment).
- **Integration role**
  - Declares package intent and warns that standard `encoding/json` is not protobuf-correct.
- **Risks / edge cases**
  - None in code; main risk is misuse by callers assuming `encoding/json` equivalence.
- **Study notes**
  - Use as authoritative high-level scope statement for this vendor package.

---

## `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/encoding/protojson/encode.go`

- **Purpose**
  - Implements protobuf → JSON encoding (`Marshal`, `MarshalAppend`, `Format`) with configurable output behavior.
- **Important symbols / configuration**
  - `MarshalOptions`: `Multiline`, `Indent`, `AllowPartial`, `UseProtoNames`, `UseEnumNumbers`, `EmitUnpopulated`, `EmitDefaultValues`, `Resolver`.
  - `marshal`: central path; default resolver to `GlobalTypes`, handles nil message as `{}`.
  - `encoder.marshalMessage`: generic field traversal and ordering (`order.RangeFields`), with message-set rejection.
  - Synthetic helpers:
    - `typeFieldDesc` and `typeURLFieldRanger` inject `"@type"` for `Any`.
    - `unpopulatedFieldRanger` controls emission of omitted/default/presence fields.
  - Value serializers: `marshalSingular`, `marshalList`, `marshalMap`.
- **Dependencies**
  - Internal JSON encoder, reflection, field ordering utilities, `genid`, registry resolver, and well-known-type hook (`wellKnownTypeMarshaler`).
- **Integration role**
  - Primary encode counterpart to `decode.go`; all top-level marshal APIs funnel through `marshal`.
- **Risks / edge cases**
  - Output stability explicitly not guaranteed across builds.
  - `EmitUnpopulated` vs `EmitDefaultValues` semantics can materially change API payload shape.
  - 64-bit integers intentionally serialized as JSON strings; downstream consumers expecting numeric JSON may break.
  - UTF-8 validation errors on invalid protobuf strings.
- **Study notes**
  - Field-order determinism comes from `order` utilities, not JSON map iteration.
  - Presence-sensitive behavior is handled via invalid `protoreflect.Value` → `null` encoding logic.

---

## `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/encoding/protojson/well_known_types.go`

- **Purpose**
  - Implements protobuf JSON special-case rules for Google well-known types (WKT), for both marshal and unmarshal.
- **Important symbols / configuration**
  - Dispatchers: `wellKnownTypeMarshaler`, `wellKnownTypeUnmarshaler`.
  - `Any`: `marshalAny`, `unmarshalAny`, `findTypeURL`, `unmarshalAnyValue`.
  - Wrapper types: marshal/unmarshal as primitive JSON values.
  - Structured WKTs: `Struct`, `ListValue`, `Value`, `Empty`.
  - Temporal/string WKTs: `Duration`, `Timestamp`, `FieldMask`, with strict format/range validation.
  - Utility parser: `parseDuration`.
- **Dependencies**
  - Uses core encoder/decoder from sibling files plus `proto` binary marshal/unmarshal, `genid`, `strs` casing helpers, and Go `time`.
- **Integration role**
  - Extends generic engine with spec-compliant WKT behavior before normal field traversal.
- **Risks / edge cases**
  - `Any` requires resolvable type URLs; resolver failures block parsing/serialization.
  - `Any` + `DiscardUnknown` may treat missing `@type` object as skippable unknown content.
  - `Value` cannot always round-trip numeric-special strings (`"NaN"`, etc.) to original oneof branch.
  - Strict Duration/Timestamp ranges and fractional precision checks reject many loosely formatted values.
  - FieldMask enforces reversible camelCase/snake_case conversion; irreversible paths fail.
- **Study notes**
  - This file encodes most protobuf-JSON interoperability quirks; high-value for debugging cross-language payload mismatches.
  - `skipJSONValue` recursion checks tie into `RecursionLimit`, protecting against deep/hostile JSON.

