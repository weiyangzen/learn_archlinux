# Research: sources/virtualization-containers/containerd/vendor/google.golang.org/protobuf/encoding/protojson/well_known_types.go

Source group: `group-029264-a93f143c3e79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/google.golang.org/protobuf/encoding/protojson/decode.go`

- **Purpose**
  - Implements JSON → protobuf decoding for generic messages, including field lookup, scalar/list/map parsing, and validation gates.
- **Important symbols/config**
  - `Unmarshal`, `UnmarshalOptions.Unmarshal`, internal hot path `unmarshal`.
  - `UnmarshalOptions`: `AllowPartial`, `DiscardUnknown`, `Resolver`, `RecursionLimit`.
  - `decoder.unmarshalMessage` handles object traversal, duplicate field/oneof detection, extension resolution (`[ext.name]`), null-skipping semantics.
  - Scalar helpers: `unmarshalInt/Uint/Float/Bytes/Enum`, plus strict string-number parsing.
  - `unmarshalMapKey` enforces map-key type conversions.
- **Dependencies**
  - Internal JSON tokenizer (`internal/encoding/json`), reflection APIs (`protoreflect`), type registries (`protoregistry`), recursion defaults (`protowire`), and protobuf init checks (`proto.CheckInitialized`).
- **Integration role**
  - Core inbound path for protojson decoding; delegates well-known types via `wellKnownTypeUnmarshaler`.
  - Uses resolver for `Any` and extensions, making registry wiring critical for dynamic types.
- **Risks**
  - Unknown fields fail unless `DiscardUnknown=true`.
  - Duplicate fields/oneof entries are hard errors.
  - Recursion depth is enforced; deeply nested JSON can fail.
  - Enum strings silently drop when unknown only if `DiscardUnknown=true` (returns invalid value and skips set).
  - Numeric-in-string parsing is strict about whitespace/content.
- **Study notes**
  - Null handling is selective: null is ignored for most fields, but preserved for `google.protobuf.Value`/`NullValue`.
  - Bytes decoding accepts standard and URL-safe base64, with/without padding.

---

### `sources/virtualization-containers/containerd/vendor/google.golang.org/protobuf/encoding/protojson/doc.go`

- **Purpose**
  - Package-level contract: protojson follows protobuf JSON mapping rules, not Go `encoding/json` behavior.
- **Important symbols/config**
  - No executable symbols; documentation-only package statement.
- **Dependencies**
  - Conceptual dependency on protobuf JSON spec.
- **Integration role**
  - Sets user expectations for semantic differences from standard JSON marshaling.
- **Risks**
  - Misuse risk if callers assume `encoding/json` equivalence.
- **Study notes**
  - This file is the canonical warning that protobuf JSON mapping is specialized and runtime-specific.

---

### `sources/virtualization-containers/containerd/vendor/google.golang.org/protobuf/encoding/protojson/encode.go`

- **Purpose**
  - Implements protobuf → JSON serialization with configurable naming, formatting, enum style, and presence/default emission behavior.
- **Important symbols/config**
  - `Marshal`, `MarshalAppend`, `Format`, and internal hot path `marshal`.
  - `MarshalOptions`: `Multiline`, `Indent`, `AllowPartial`, `UseProtoNames`, `UseEnumNumbers`, `EmitUnpopulated`, `EmitDefaultValues`, `Resolver`.
  - `unpopulatedFieldRanger` injects absent fields; `EmitUnpopulated` supersedes `EmitDefaultValues`.
  - `typeURLFieldRanger` injects synthetic `@type` for `Any` expansion.
  - `marshalSingular` enforces protobuf JSON encoding rules (notably 64-bit integers as JSON strings).
- **Dependencies**
  - Internal JSON encoder, reflection descriptors, field ordering helpers, registries, and protobuf initialization checks.
- **Integration role**
  - Core outbound path; delegates well-known-type custom encoding via `wellKnownTypeMarshaler`.
  - Produces ordered field output using internal ordering utilities.
- **Risks**
  - Output explicitly not stability-guaranteed across builds.
  - Invalid UTF-8 in string fields errors.
  - `AllowPartial=false` can fail late on required-field checks after encoding work.
  - Nil message pointer marshals as `{}` by design.
- **Study notes**
  - Emission flags materially affect API payload contracts; presence-sensitive consumers need careful `Emit*` selection.

---

### `sources/virtualization-containers/containerd/vendor/google.golang.org/protobuf/encoding/protojson/well_known_types.go`

- **Purpose**
  - Special-case JSON mapping logic for protobuf well-known types (WKT): `Any`, `Timestamp`, `Duration`, wrappers, `Struct`, `ListValue`, `Value`, `FieldMask`, `Empty`.
- **Important symbols/config**
  - Dispatchers: `wellKnownTypeMarshaler` / `wellKnownTypeUnmarshaler`.
  - `Any`: `marshalAny`, `unmarshalAny`, `findTypeURL`, `unmarshalAnyValue`.
  - Utility: `skipJSONValue` for unknown/ignored subtree skipping with depth checks.
  - Temporal parsers/validators: `parseDuration`, timestamp range/subsecond validation.
  - `FieldMask` camelCase/snake_case reversible checks.
- **Dependencies**
  - Resolver-driven dynamic type lookup, proto binary marshal/unmarshal for embedded `Any.value`, genid constants, naming transforms (`internal/strs`), Go `time`.
- **Integration role**
  - Plug-in layer called by generic encode/decode paths before normal field iteration.
  - Ensures conformance to protobuf JSON spec where generic reflection logic is insufficient.
- **Risks**
  - `Any` requires resolvable type URLs; unresolved types are hard failures.
  - `Value` has known ambiguity: JSON strings like `"NaN"` map to `string_value`, not `number_value`.
  - Strict range/sign constraints for `Duration`/`Timestamp`.
  - `FieldMask` rejects irreversible or invalid paths.
- **Study notes**
  - `unmarshalAny` clones decoder state to locate `@type` without consuming the main stream.
  - Special compatibility behavior exists for omitted `"value"` in `Any` wrapping `google.protobuf.Empty`.

