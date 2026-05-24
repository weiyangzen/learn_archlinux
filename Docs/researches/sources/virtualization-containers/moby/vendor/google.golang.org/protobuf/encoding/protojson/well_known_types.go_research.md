# Research: sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/encoding/protojson/well_known_types.go

Source group: `group-034480-ae7ab9d264ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/encoding/protojson/decode.go`

- **Purpose:** Core JSON→protobuf decoder for `protojson`, including generic message traversal plus scalar/list/map parsing and option-driven behavior.
- **Important symbols/configuration:**
  - `Unmarshal`, `UnmarshalOptions.Unmarshal`, `unmarshal`: entry points; always `proto.Reset` before decode.
  - `UnmarshalOptions`: `AllowPartial`, `DiscardUnknown`, `Resolver`, `RecursionLimit`.
  - `decoder.unmarshalMessage`: main object-field loop, unknown-field handling, duplicate-field detection, oneof exclusivity checks, extension lookup (`[full.name]` form).
  - Scalar helpers: `unmarshalScalar`, `unmarshalInt/Uint/Float/Bytes/Enum`, plus `get*` conversions.
  - Collection helpers: `unmarshalList`, `unmarshalMap`, `unmarshalMapKey`.
  - Special null handling via `isKnownValue` / `isNullValue`.
- **Dependencies:**
  - Internal JSON tokenizer: `internal/encoding/json`.
  - Reflection/runtime: `protoreflect`, `proto`, `protoregistry`.
  - Proto internals: `protowire` recursion default, `messageset`, `flags`, `set`, `genid`, `errors`.
  - Stdlib parsing/base64/math/strconv/strings.
- **Integration role:** Forms the decode backbone used by all unmarshaling paths, and dispatches well-known-type overrides via `wellKnownTypeUnmarshaler` (implemented in `well_known_types.go`).
- **Risks and edge cases:**
  - Strict duplicate rejection for normal fields and map keys; can break permissive JSON producers.
  - String-encoded numbers must be trim-stable (no surrounding spaces).
  - Unknown enum names may silently drop when `DiscardUnknown=true` (returns invalid value but no error).
  - Recursion protection relies on decrement in message descent and `skipJSONValue` nesting checks.
  - MessageSet unsupported unless legacy flag path is active.
- **Study notes:** Good file to understand protojson compliance details and differences from `encoding/json`, especially oneof semantics, extension resolution, and numeric parsing rules.

## FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/encoding/protojson/doc.go`

- **Purpose:** Package-level contract: `protojson` implements protobuf JSON mapping per protobuf spec, not Go stdlib JSON behavior.
- **Important symbols/configuration:** No code symbols; documentation-only file anchoring package behavior and external spec link.
- **Dependencies:** Conceptual dependency on protobuf JSON mapping guide.
- **Integration role:** Sets expectations for consumers that `encoding/json` is not protobuf-correct.
- **Risks and edge cases:** Minimal runtime impact; primary risk is misuse if callers ignore this distinction.
- **Study notes:** Treat as authoritative package intent statement; useful when debugging behavior mismatches with standard JSON tools.

## FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/encoding/protojson/encode.go`

- **Purpose:** Core protobuf→JSON encoder with configurable output style, field naming, default/unpopulated emission, enum representation, and Any-type resolver support.
- **Important symbols/configuration:**
  - Entry points: `Format`, `Marshal`, `MarshalAppend`, `MarshalOptions.marshal`.
  - `MarshalOptions`: `Multiline`, `Indent`, `AllowPartial`, `UseProtoNames`, `UseEnumNumbers`, `EmitUnpopulated`, `EmitDefaultValues`, `Resolver`.
  - `marshalMessage`: object emission, MessageSet guard, well-known-type dispatch, deterministic field ordering via `order.RangeFields`.
  - Field ranger wrappers:
    - `unpopulatedFieldRanger` injects absent fields (null or default style).
    - `typeURLFieldRanger` injects synthetic `@type` for Any expansion.
  - Value serializers: `marshalSingular`, `marshalList`, `marshalMap`.
- **Dependencies:**
  - Internal JSON encoder (`internal/encoding/json`) and field/map ordering helpers (`internal/order`).
  - Reflection/runtime: `protoreflect`, `proto`, `protoregistry`.
  - Internal metadata/support: `filedesc` (synthetic field descriptor), `messageset`, `flags`, `genid`, `errors`.
- **Integration role:** Central encode path used across marshaling APIs; delegates special protobuf WKTs to `wellKnownTypeMarshaler`.
- **Risks and edge cases:**
  - Output intentionally unstable across builds; unsafe for byte-stable snapshots unless externally normalized.
  - `EmitUnpopulated` overrides `EmitDefaultValues` (strict superset semantics).
  - 64-bit ints emitted as JSON strings per protobuf JSON mapping.
  - UTF-8 validation failure for strings returns `InvalidUTF8`.
  - `nil` message marshals as `{}`.
- **Study notes:** Key file for understanding option semantics and ordering guarantees; inspect alongside WKT logic for full output behavior.

## FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/encoding/protojson/well_known_types.go`

- **Purpose:** Custom JSON mapping for protobuf well-known types (Any, Timestamp, Duration, wrappers, Struct/ListValue/Value, FieldMask, Empty) for both encode and decode.
- **Important symbols/configuration:**
  - Dispatchers: `wellKnownTypeMarshaler` / `wellKnownTypeUnmarshaler`.
  - Any handling: `marshalAny`, `unmarshalAny`, `findTypeURL`, `unmarshalAnyValue`, `skipJSONValue`.
  - Temporal parsing/validation: `marshal/unmarshalDuration`, `parseDuration`; `marshal/unmarshalTimestamp`.
  - Dynamic JSON types: `marshal/unmarshalKnownValue` for `google.protobuf.Value`.
  - Structural adapters: `marshal/unmarshalStruct`, `marshal/unmarshalListValue`, wrapper and empty handlers.
  - FieldMask conversion and reversibility checks: camelCase/snake_case round-trip enforcement.
- **Dependencies:**
  - `internal/genid` for canonical WKT field/message identifiers.
  - `internal/encoding/json`, `internal/errors`, `internal/strs`.
  - `proto`, `protoreflect`, plus stdlib `time`, `math`, `strconv`, `strings`, `bytes`.
- **Integration role:** Plug-in layer called from generic encode/decode paths to enforce protobuf JSON spec deviations from ordinary message encoding.
- **Risks and edge cases:**
  - Any decode requires resolvable `@type`; behavior changes with `DiscardUnknown`.
  - Duplicate `@type`/`value` and missing required Any fields are hard errors.
  - `Value` cannot perfectly round-trip some numeric-string encodings (`"NaN"` etc. may map to `string_value` on decode).
  - Strict range/sign checks for Duration and Timestamp.
  - FieldMask rejects irreversible or underscore-containing input segments.
- **Study notes:** This file carries most spec-specific complexity and interoperability pitfalls; high priority for compatibility debugging across runtimes.

