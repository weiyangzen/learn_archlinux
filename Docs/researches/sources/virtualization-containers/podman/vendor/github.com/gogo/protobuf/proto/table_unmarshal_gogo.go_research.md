# Research: sources/virtualization-containers/podman/vendor/github.com/gogo/protobuf/proto/table_unmarshal_gogo.go

Source group: `group-035261-1efc8ade89be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/github.com/gogo/protobuf/proto/table_merge.go`
- **Purpose:** Reflection-driven merge engine for protobuf messages (`InternalMessageInfo.Merge`), including nested messages, oneof, maps, extensions, and unknown fields.
- **Important symbols/config:** `mergeInfo` cache (`mergeInfoMap`), lazy init via `initialized` + `computeMergeInfo`, per-field closures in `mergeFieldInfo.merge`, proto3-aware bytes behavior (`isProto3`), `XXX_unrecognized` handling.
- **Dependencies:** `reflect`, `sync/atomic`, internal pointer helpers (`pointer`, `field`, `toField`, `getPointer` etc.), `GetProperties`, `extendable`, `mergeExtension`, `Clone`.
- **Integration role:** Core merge path used by generated code and recursive merges for submessages; complements unmarshal/marshal table logic.
- **Risks:** Heavy reflection/closure setup, panics if generated struct shape/tags are unexpected, unsafe fast-path assumptions (`unsafeAllowed`) can be brittle across runtime/layout changes.
- **Study notes:** Read together with pointer helper files and `GetProperties`; map merge semantics are type-sensitive (deep copy for proto message pointers / bytes, shallow assignment for scalars).

## `sources/virtualization-containers/podman/vendor/github.com/gogo/protobuf/proto/table_unmarshal.go`
- **Purpose:** Main binary unmarshal table machinery (`InternalMessageInfo.Unmarshal`), tag dispatch, wire decoding, required-field tracking, unknown/extension retention.
- **Important symbols/config:** `unmarshalInfo` (`dense`/`sparse` tag lookup), `computeUnmarshalInfo`, `typeUnmarshaler`, `fieldUnmarshaler`, `setTag`, `skipField`, `decodeVarint`, `findEndGroup`; required-mask logic (`reqMask`) limited to 64 bits.
- **Dependencies:** reflection metadata (`GetProperties`, struct tags), oneof interfaces (`XXX_OneofFuncs` / `XXX_OneofWrappers`), extension APIs, gogo-specific unmarshaler factories referenced by `typeUnmarshaler`.
- **Integration role:** Central decode path for generated `.pb.go`; recursively calls itself for submessages/groups and routes to per-type primitive decoders.
- **Risks:** Panics on malformed generated tags/types, potential high alloc/CPU from reflection and map/oneof handling, deferred UTF-8/required errors can mask first failure cause, extension/unknown paths are complex.
- **Study notes:** Start from `unmarshal()` loop (tag/wire decode -> field lookup -> fallback unknown); then inspect `typeUnmarshaler` branching for `customtype`, `stdtime`, `stdduration`, `wktptr`, proto3 UTF-8 enforcement.

## `sources/virtualization-containers/podman/vendor/github.com/gogo/protobuf/proto/table_unmarshal_gogo.go`
- **Purpose:** gogo-specific unmarshaler constructors for message/custom/time/duration fields.
- **Important symbols/config:** `makeUnmarshalMessage`, `makeUnmarshalMessageSlice`, `makeUnmarshalCustom*`, `makeUnmarshalTime*`, `makeUnmarshalDuration*`; notable gogo changes (`appendRef`, direct `v := f`).
- **Dependencies:** `decodeVarint`, `Unmarshal`, `timestamp`/`duration` helper conversions, reflection pointer/slice helpers.
- **Integration role:** Plug-in factories invoked from `typeUnmarshaler` in `table_unmarshal.go` for gogo extensions and stdlib type mappings.
- **Risks:** Subtle pointer/reference semantics differ from upstream (`appendRef` vs pointer append), so behavior may diverge in aliasing or nil-handling edge cases.
- **Study notes:** Compare against non-gogo equivalents to understand exactly what gogo “gadgets” changed.

## `sources/virtualization-containers/podman/vendor/github.com/gogo/protobuf/proto/text.go`
- **Purpose:** Text-format marshaling implementation (pretty and compact modes), including maps, oneof, unknown fields, extensions, and optional Any expansion.
- **Important symbols/config:** `textWriter`, `TextMarshaler{Compact, ExpandAny}`, `writeStruct`, `writeAny`, `writeProto3Any`, `writeExtensions`, `writeUnknownStruct`, `writeString`.
- **Dependencies:** reflection properties (`GetProperties`), extension registry/helpers, Any resolution via `MessageType` + binary `Unmarshal`, custom marshaler interfaces, time/duration conversion helpers.
- **Integration role:** Human-readable serialization path used by debugging, tests, and text config workflows.
- **Risks:** Reflection-heavy and slower than binary; Any expansion is best-effort (silently non-expanded if type not linked); malformed/nil repeated message entries are tolerated and may hide data issues.
- **Study notes:** The proto3 zero-value suppression and oneof rewrite path in `writeStruct` are key for output parity with other implementations.

## `sources/virtualization-containers/podman/vendor/github.com/gogo/protobuf/proto/text_gogo.go`
- **Purpose:** gogo enum text rendering helper for `TextMarshaler`.
- **Important symbols/config:** `TextMarshaler.writeEnum`, `enumStringMaps`, fallback to `writeAny`.
- **Dependencies:** enum metadata map populated elsewhere; reflection for pointer/non-pointer enum values.
- **Integration role:** Used by `text.go` when `props.Enum` is set to print symbolic names.
- **Risks:** Fallback path does not early-return after `writeAny`; behavior is mostly benign but control flow is easy to misread and could invite subtle formatting regressions.
- **Study notes:** Verify enum map population/registration in generated code when enum names fail to appear.

## `sources/virtualization-containers/podman/vendor/github.com/gogo/protobuf/proto/text_parser.go`
- **Purpose:** Text-format parser/unmarshaler with tokenizer, struct-field mapping, extension parsing, Any unpacking, map/repeated handling, and scalar conversion.
- **Important symbols/config:** `textParser`, `ParseError`, `next/back`, `readStruct`, `readAny`, `consumeExtName`, `checkForColon`, `UnmarshalText`.
- **Dependencies:** reflection properties/oneof metadata (`GetProperties`), extension registry and set/get APIs, Any message lookup (`MessageType`), timestamp/duration/custom unmarshaler support.
- **Integration role:** Reverse path of `text.go`; converts text protobuf into live message structs and resets target message before parse.
- **Risks:** Reflection + recursive parsing can be fragile on malformed input; mixed optional separators/colons increase grammar complexity; strict duplicate checks on non-repeated fields may reject loosely formatted legacy text.
- **Study notes:** Read tokenizer rules first (`isIdentOrNumberChar`, quoted-string concat), then follow `readStruct` branches: normal field vs extension vs Any vs map.

## `sources/virtualization-containers/podman/vendor/github.com/gogo/protobuf/proto/timestamp.go`
- **Purpose:** Validation and conversion between internal timestamp proto struct and `time.Time`.
- **Important symbols/config:** valid second range constants (`minValidSeconds`, `maxValidSeconds`), `validateTimestamp`, `timestampFromProto`, `timestampProto`.
- **Dependencies:** Go `time` package and internal `timestamp` struct type.
- **Integration role:** Used by stdtime marshal/unmarshal helpers and text/binary conversion paths.
- **Risks:** Strict range/nanos validation can reject out-of-spec data; error-return still includes computed time for non-nil invalid inputs (caller must check error).
- **Study notes:** Semantics are intentionally aligned to protobuf Timestamp spec range `[0001-01-01, 10000-01-01)`.

## `sources/virtualization-containers/podman/vendor/github.com/gogo/protobuf/proto/timestamp_gogo.go`
- **Purpose:** Defines gogo-internal `timestamp` message type used by conversion/unmarshal helpers.
- **Important symbols/config:** `timestamp` struct fields/tags, `timeType` reflection handle, `RegisterType` in `init`.
- **Dependencies:** registration machinery and runtime type registry.
- **Integration role:** Provides concrete message used when decoding/encoding stdtime-backed fields without depending on external WKT package types.
- **Risks:** Type-registration name mismatch across binaries could break dynamic lookups.
- **Study notes:** Small but foundational bridge type for `stdtime` feature in table unmarshaling.

## `sources/virtualization-containers/podman/vendor/github.com/gogo/protobuf/proto/wrappers.go`
- **Purpose:** Factory set for marshaling/unmarshaling protobuf wrapper-like values (DoubleValue, Int32Value, StringValue, etc.) across scalar/pointer/slice forms.
- **Important symbols/config:** many `makeStd*ValueMarshaler` / `makeStd*ValueUnmarshaler` pairs; each wraps scalar into wrapper message, then uses normal `Marshal`/`Unmarshal`.
- **Dependencies:** wrapper message structs (`*_value` types from `wrappers_gogo.go`), reflection pointer/slice helpers, binary codec (`Marshal`, `Unmarshal`, `Size`, `appendVarint`).
- **Integration role:** Called from `typeUnmarshaler` / marshal table construction when `wktptr` option is enabled.
- **Risks:** High code duplication (maintenance drift risk), repeated reflection and wrapper allocations can be expensive, pointer nil handling differences may be easy to regress.
- **Study notes:** Pattern is uniform; understanding one type (e.g., `DoubleValue`) makes the rest predictable.

## `sources/virtualization-containers/podman/vendor/github.com/gogo/protobuf/proto/wrappers_gogo.go`
- **Purpose:** Defines internal wrapper message structs for scalar protobuf “Value” types and registers them.
- **Important symbols/config:** `float64Value`, `float32Value`, `int64Value`, `uint64Value`, `int32Value`, `uint32Value`, `boolValue`, `stringValue`, `bytesValue`; `Reset/ProtoMessage/String`; `RegisterType` calls.
- **Dependencies:** global type registry used by proto runtime.
- **Integration role:** Concrete payload types used by wrapper marshal/unmarshal factories in `wrappers.go`.
- **Risks:** String method outputs are placeholder-like; if external code relies on these string values, diagnostics may be confusing.
- **Study notes:** This file is mostly schema scaffolding; runtime behavior comes from table marshal/unmarshal logic that consumes these types.

