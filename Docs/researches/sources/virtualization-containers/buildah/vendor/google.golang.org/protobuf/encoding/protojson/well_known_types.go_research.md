# Research: sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/encoding/protojson/well_known_types.go

Source group: `group-028216-4b6cd34cbdba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/encoding/protojson/decode.go`

- **Purpose**: Core JSON→protobuf decoder for generic messages, including strict token/type validation, field lookup, and recursion/unknown handling.
- **Important symbols/config**:
  - `Unmarshal`, `UnmarshalOptions.Unmarshal`, internal hot path `unmarshal`.
  - `UnmarshalOptions`: `AllowPartial`, `DiscardUnknown`, `Resolver`, `RecursionLimit`.
  - `decoder.unmarshalMessage`, `unmarshalSingular`, `unmarshalScalar`, `unmarshalList`, `unmarshalMap`, `unmarshalMapKey`.
  - Type helpers: `isKnownValue`, `isNullValue`, scalar parsers (`unmarshalInt/Uint/Float/Bytes/Enum`).
- **Dependencies**:
  - Internal JSON tokenizer: `internal/encoding/json`.
  - Reflection APIs: `protoreflect`, `proto`.
  - Type lookup: `protoregistry` resolver interfaces.
  - Guardrails: `protowire.DefaultRecursionLimit`, `set.Ints`, `messageset`, `flags`.
- **Integration role**:
  - Called by package-level `protojson.Unmarshal`; resets target message, parses object graph, then enforces initialization (`proto.CheckInitialized`) unless `AllowPartial`.
  - Delegates well-known types via `wellKnownTypeUnmarshaler` hook.
- **Risks/edge cases**:
  - Duplicate JSON fields and duplicate oneof members are hard errors.
  - Unknown fields error unless `DiscardUnknown`; same for unknown enum names.
  - JSON `null` is mostly skipped except `google.protobuf.Value`/`NullValue`.
  - Strict map key parsing (bool/int/uint/string only) and strict numeric string whitespace handling.
  - Recursion depth exceeded returns explicit error.
- **Study notes**:
  - Good entrypoints for behavior differences vs standard JSON: `unmarshalScalar` and `unmarshalMessage` field-resolution logic.
  - `skipTypeURL` is critical for embedded `Any` payload decoding.

## FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/encoding/protojson/doc.go`

- **Purpose**: Package contract/documentation.
- **Important symbols/config**: Declares package `protojson`; states conformance target (`protobuf.dev` proto3 JSON guide).
- **Dependencies**: None in code; conceptually contrasts with Go `encoding/json`.
- **Integration role**: Sets expectations that this package is protobuf-aware and intentionally differs from standard JSON marshaling.
- **Risks/edge cases**: Misusing `encoding/json` on protobuf messages can produce incorrect behavior; this doc explicitly warns about that.
- **Study notes**: Use as authoritative intent statement when evaluating behavior in `encode.go`/`decode.go`.

## FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/encoding/protojson/encode.go`

- **Purpose**: Core protobuf→JSON encoder with configurable output shape, naming, and default/unpopulated emission behavior.
- **Important symbols/config**:
  - `Marshal`, `MarshalAppend`, `Format`, internal hot path `marshal`.
  - `MarshalOptions`: `Multiline`, `Indent`, `AllowPartial`, `UseProtoNames`, `UseEnumNumbers`, `EmitUnpopulated`, `EmitDefaultValues`, `Resolver`.
  - `encoder.marshalMessage`, `marshalValue`, `marshalSingular`, `marshalList`, `marshalMap`.
  - Synthetic field support for `Any`: `typeFieldDesc`, `typeURLFieldRanger`.
  - Unpopulated/default emission wrapper: `unpopulatedFieldRanger`.
- **Dependencies**:
  - Internal JSON encoder and ordering helpers: `internal/encoding/json`, `internal/order`.
  - Reflection and registry: `protoreflect`, `protoregistry`.
  - WKT hook dispatch: `wellKnownTypeMarshaler`.
  - Legacy/message-set gating via `flags` and `messageset`.
- **Integration role**:
  - Primary output path for `protojson.Marshal`; used by debug-oriented `Format`.
  - Ensures deterministic field iteration order (`order.IndexNameFieldOrder`) and map key ordering (`order.GenericKeyOrder`).
- **Risks/edge cases**:
  - Output stability is explicitly not guaranteed across builds.
  - 64-bit integers are emitted as JSON strings (interop-sensitive).
  - `EmitUnpopulated` supersedes `EmitDefaultValues`; presence/null semantics differ.
  - Invalid UTF-8 in string fields returns `errors.InvalidUTF8`.
- **Study notes**:
  - Compare `UseProtoNames` vs default JSON names for API compatibility checks.
  - Review `unpopulatedFieldRanger` to understand when `null` vs omission is emitted.

## FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/encoding/protojson/well_known_types.go`

- **Purpose**: Specialized marshal/unmarshal logic for protobuf well-known types (WKT) whose JSON form differs from normal field-by-field encoding.
- **Important symbols/config**:
  - Dispatchers: `wellKnownTypeMarshaler`, `wellKnownTypeUnmarshaler`.
  - `Any`: `marshalAny`, `unmarshalAny`, `findTypeURL`, `unmarshalAnyValue`, `skipJSONValue`.
  - Wrappers/structural WKTs: wrapper types, `Struct`, `ListValue`, `Value`, `Empty`.
  - Temporal WKTs: `marshal/unmarshalDuration`, `parseDuration`; `marshal/unmarshalTimestamp`.
  - `FieldMask`: camelCase/snake_case conversion and reversibility checks.
- **Dependencies**:
  - `genid` constants for canonical WKT field/message names and numbers.
  - `proto` marshal/unmarshal for embedded `Any.value`.
  - `strs` for field-mask case conversion; `time`, `math`, `strconv`, `bytes`, `strings`.
- **Integration role**:
  - Hooked from generic encode/decode paths to enforce protobuf JSON spec behavior for WKTs.
  - Handles resolver-driven dynamic type expansion for `Any`.
- **Risks/edge cases**:
  - `Any` requires resolvable `@type`; missing/duplicate/invalid `@type` errors unless unknowns are discarded.
  - `Value` cannot round-trip some numeric special strings back to `number_value` due to JSON ambiguity.
  - Strict range/sign constraints for `Duration` and `Timestamp`.
  - `FieldMask` rejects irreversible or invalid paths.
- **Study notes**:
  - `Any` flow is the most integration-sensitive path (resolver correctness, unknown policy, recursion).
  - Temporal parsing/formatting code is a key compliance area for cross-language interoperability.

