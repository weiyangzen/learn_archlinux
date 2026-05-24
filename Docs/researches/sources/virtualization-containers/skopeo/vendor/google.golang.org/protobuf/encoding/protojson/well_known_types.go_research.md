# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/encoding/protojson/well_known_types.go

Source group: `group-037745-daf2c40bdb12`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/encoding/protojson/decode.go`

- **Purpose**: Core JSON→protobuf decoder for generic message types, with option-driven behavior and strict token/type validation.
- **Important symbols/configuration**:
  - `Unmarshal`, `UnmarshalOptions.Unmarshal`, internal `unmarshal`: entrypoints; reset target message first (`proto.Reset`), then parse, then EOF-check, then `proto.CheckInitialized` unless `AllowPartial`.
  - `UnmarshalOptions` knobs:
    - `AllowPartial`: skip required-field initialization check.
    - `DiscardUnknown`: ignore unknown fields and unknown enum names.
    - `Resolver`: type/extension lookup (defaults to `protoregistry.GlobalTypes`).
    - `RecursionLimit`: depth guard (defaults to `protowire.DefaultRecursionLimit`).
  - `decoder.unmarshalMessage`: object parsing, field resolution (JSON name/proto text name/extension `[name]`), duplicate-field and duplicate-oneof detection.
  - Scalar decoders: `unmarshalInt/Uint/Float/Bytes/Enum`; support quoted numeric forms, special float strings (`NaN`, `Infinity`, `-Infinity`), and base64 variants for bytes.
  - Collection decoders: `unmarshalList`, `unmarshalMap`, `unmarshalMapKey`.
- **Dependencies**:
  - Internal JSON tokenizer/parser: `internal/encoding/json`.
  - Reflection/meta APIs: `protoreflect`, `protoregistry`.
  - Safety/compat: `protowire` recursion default, `messageset`, `flags`.
  - Shared well-known dispatch: `wellKnownTypeUnmarshaler(...)`.
- **Integration role**:
  - Main decode engine used by `protojson.Unmarshal`; delegates special protobuf WKTs to `well_known_types.go`.
  - Enforces protobuf JSON conformance and structural correctness before data enters caller message instances.
- **Risks / edge behavior**:
  - Duplicate JSON field names are hard errors (including map keys and oneof collisions).
  - `DiscardUnknown` can silently drop unknown data and unknown enum names.
  - Quoted numeric parsing is strict about whitespace; malformed strings fail.
  - MessageSet unsupported when non-legacy mode (`no support for proto1 MessageSets`).
  - Partial mutation is possible on error (documented behavior).
- **Study notes**:
  - Good file for understanding strictness boundaries: unknown handling, null handling exceptions (`google.protobuf.Value` / `NullValue`), and depth accounting.
  - Map keys are parsed from JSON object names, so key conversion logic is critical for interoperability.

---

### FILE: `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/encoding/protojson/doc.go`

- **Purpose**: Package-level contract for `protojson`.
- **Important symbols/configuration**:
  - Declares that this package implements protobuf JSON mapping per protobuf guide, and differs from standard `encoding/json`.
- **Dependencies**:
  - None in code; documentation references protobuf JSON spec URL.
- **Integration role**:
  - Sets expectations for users/vendor maintainers: this is protobuf-aware JSON handling, not generic Go struct JSON.
- **Risks / edge behavior**:
  - Misusing `encoding/json` on protobuf messages may produce incorrect behavior; this file explicitly warns against that.
- **Study notes**:
  - Keep as conceptual anchor when comparing behavior with default Go JSON marshaling.

---

### FILE: `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/encoding/protojson/encode.go`

- **Purpose**: Core protobuf→JSON encoder, including formatting options and default/proto-name emission policies.
- **Important symbols/configuration**:
  - `Marshal`, `MarshalAppend`, `Format`, and central `marshal`.
  - `MarshalOptions`:
    - Formatting: `Multiline`, `Indent`.
    - Validation: `AllowPartial`.
    - Naming: `UseProtoNames`.
    - Enum form: `UseEnumNumbers`.
    - Presence/default emission: `EmitUnpopulated`, `EmitDefaultValues` (`EmitUnpopulated` supersets/takes precedence).
    - Type resolution for `Any`: `Resolver` (default `protoregistry.GlobalTypes`).
  - `marshalMessage`: field iteration with deterministic field order via `order.RangeFields(order.IndexNameFieldOrder, ...)`.
  - Synthetic field helpers:
    - `typeFieldDesc`, `typeURLFieldRanger` inject `@type` for `Any` contexts.
    - `unpopulatedFieldRanger` emits absent fields according to option semantics.
  - `marshalSingular`: protobuf-kind-specific JSON encoding (notably int64/uint64 as JSON strings, enum `NullValue` as JSON null, base64 for bytes).
- **Dependencies**:
  - Internal JSON encoder, field-order utilities, reflection APIs, descriptor internals (`filedesc` for synthetic descriptor).
  - Well-known dispatch via `wellKnownTypeMarshaler(...)`.
- **Integration role**:
  - Main serialization path used by callers and by WKT handlers; ensures protobuf JSON mapping semantics and ordering.
- **Risks / edge behavior**:
  - Output explicitly unstable across builds; not suitable for stable text snapshots unless caller controls more layers.
  - `nil` message marshals to `{}` by design.
  - UTF-8 validation failures on string fields return explicit errors.
  - MessageSet unsupported in non-legacy mode.
  - Presence/default options can significantly alter payload shape and downstream compatibility.
- **Study notes**:
  - Focus on `unpopulatedFieldRanger` to understand subtle differences between “emit defaults” and “emit null-presence fields.”
  - Field ordering is centralized; useful when debugging diff noise.

---

### FILE: `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/encoding/protojson/well_known_types.go`

- **Purpose**: Specialized marshal/unmarshal logic for `google.protobuf` well-known types (WKT), overriding generic reflection behavior.
- **Important symbols/configuration**:
  - Dispatchers: `wellKnownTypeMarshaler` / `wellKnownTypeUnmarshaler`.
  - `Any` handling:
    - Requires/locates `@type`, resolves with `Resolver`, unmarshals embedded binary payload, supports custom WKT `"value"` representation.
    - Helpers: `findTypeURL`, `unmarshalAnyValue`, `skipJSONValue`.
  - Wrapper types (`*Value`) map to JSON primitives.
  - `Empty` maps to `{}`.
  - `Struct`, `ListValue`, `Value` map to dynamic JSON object/array/scalar forms.
  - `Duration`: strict parsing/formatting with `s` suffix, sign consistency, range checks.
  - `Timestamp`: RFC3339Nano parsing, UTC-normalized output, range and fractional-digit validation.
  - `FieldMask`: comma-separated lowerCamel paths with reversible snake↔camel checks.
- **Dependencies**:
  - `genid` constants for canonical field/type IDs.
  - `strs` for JSON snake/camel transformations.
  - Go `time`, `math`, `strconv`, `bytes`, `strings`.
  - `proto` for embedded `Any.value` binary marshal/unmarshal.
- **Integration role**:
  - Plug-in layer invoked from `encode.go`/`decode.go` before generic message traversal; ensures protobuf-spec-compliant JSON for WKTs.
- **Risks / edge behavior**:
  - `Any` without `@type` errors unless object is empty or unknowns are discarded.
  - `Value` cannot always round-trip field identity for JSON strings that could represent special numbers.
  - Duration/Timestamp/FieldMask have strict validation and may reject permissive external encodings.
  - `DiscardUnknown` materially changes `Any`/`Empty` behavior by skipping unknown fields.
- **Study notes**:
  - Highest-value file for interoperability debugging with non-Go protobuf runtimes.
  - `Any` and `Value` logic are common mismatch points in multi-language systems.

