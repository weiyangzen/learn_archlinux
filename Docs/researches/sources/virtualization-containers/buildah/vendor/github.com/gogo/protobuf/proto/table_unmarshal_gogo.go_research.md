# Research: sources/virtualization-containers/buildah/vendor/github.com/gogo/protobuf/proto/table_unmarshal_gogo.go

Source group: `group-027701-7d40342713cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/virtualization-containers/buildah/vendor/github.com/gogo/protobuf/proto/table_merge.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/github.com/gogo/protobuf/proto/table_merge.go)
- **Purpose:** Reflection-driven deep merge engine for protobuf messages, used by generated `InternalMessageInfo.Merge`.
- **Important symbols/config:** `mergeInfo` cache (`mergeInfoMap`), lazy init via `initialized` + mutex, per-field `mergeFieldInfo.merge` closures, `unsafeAllowed` zero-check fast path, `XXX_unrecognized` and extension merging.
- **Dependencies:** `reflect`, `sync/atomic`, internal pointer helpers (`pointer`, `field`, `toPointer`, `valToPointer`), `GetProperties`, `extendable`, `mergeExtension`, `Clone`.
- **Integration role:** Core runtime behavior for “merge semantics” (append repeated, copy scalar if present/non-zero, recurse into submessages, clone map/message bytes where needed).
- **Risks:** Heavy reflection and closure setup cost on first use; many panic paths on malformed generated struct shapes; semantic edge cases around proto2/proto3 zero values and oneof/interface handling.
- **Study notes:** Key design is “compile per-type merger once, reuse many times”; inspect `computeMergeInfo()` switch for exact type-by-type semantics.

## FILE: [sources/virtualization-containers/buildah/vendor/github.com/gogo/protobuf/proto/table_unmarshal.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/github.com/gogo/protobuf/proto/table_unmarshal.go)
- **Purpose:** Main binary protobuf decoder pipeline (tag dispatch, field decoding, required-field tracking, unknown/extension retention).
- **Important symbols/config:** `unmarshalInfo` (dense/sparse tag tables), `setTag` heuristic (dense for small tags), `reqMask/reqFields`, `unrecognized/extensions/oldExtensions/bytesExtensions`, `isMessageSet`, `typeUnmarshaler`.
- **Dependencies:** Reflection metadata (`GetProperties`, struct tags), oneof discovery (`XXX_OneofFuncs` / `XXX_OneofWrappers`), wire helpers (`decodeVarint`, `skipField`, `findEndGroup`), extension APIs, custom/stdtime/stdduration/wktptr hooks.
- **Integration role:** Runtime decoding backend called by generated `InternalMessageInfo.Unmarshal`; recursively decodes nested messages/maps/oneofs and preserves unknown bytes/extensions.
- **Risks:** Reflection-heavy initialization; many panic checks for bad generated tags/types; wire-type mismatch behavior is nuanced (`errInternalBadWireType` may downgrade to unknown field); required-field bitmask supports only first 64 required fields.
- **Study notes:** `unmarshal()` loop is the central control flow; then `computeUnmarshalInfo()` defines decode plan; field functions are mostly wire-type guards + decode + assign/append.

## FILE: [sources/virtualization-containers/buildah/vendor/github.com/gogo/protobuf/proto/table_unmarshal_gogo.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/github.com/gogo/protobuf/proto/table_unmarshal_gogo.go)
- **Purpose:** gogo-specific overrides for message/custom/stdtime/stdduration unmarshal constructors used by `typeUnmarshaler`.
- **Important symbols/config:** `makeUnmarshalMessage`, `makeUnmarshalMessageSlice`, `makeUnmarshalCustom*`, `makeUnmarshalTime*`, `makeUnmarshalDuration*`; notable gogo deltas (`v := f`, `appendRef`).
- **Dependencies:** Core decoder helpers (`decodeVarint`, `Unmarshal`), reflection setters (`asPointerTo`, `getSlice`), timestamp/duration conversion helpers.
- **Integration role:** Extends base runtime to support gogoproto custom types and native Go time/duration mappings during binary decode.
- **Risks:** Behavior differs from upstream subtly (pointer handling and append semantics); conversion errors in timestamp/duration propagate as field decode failures.
- **Study notes:** Treat this file as “override layer” for specialized field kinds, not a standalone decoder.

## FILE: [sources/virtualization-containers/buildah/vendor/github.com/gogo/protobuf/proto/text.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/github.com/gogo/protobuf/proto/text.go)
- **Purpose:** Text-format protobuf marshaler with compact/non-compact modes, map/repeated/oneof/extension support, optional `Any` expansion.
- **Important symbols/config:** `TextMarshaler{Compact, ExpandAny}`, `textWriter` indentation/line-state machine, `writeStruct`, `writeAny`, `writeUnknownStruct`, `writeExtensions`.
- **Dependencies:** Reflection property metadata, extension registry APIs, `encoding.TextMarshaler`, timestamp/duration conversion helpers, enum handling via companion gogo file.
- **Integration role:** Human-readable serialization path (`MarshalText`, `CompactText*`) for debugging, logging, test fixtures, and interop tooling.
- **Risks:** Reflection and recursive formatting cost; output depends on registered types/extensions for richer rendering (`Any`, enums, extensions); malformed runtime values (nils inside repeated messages) are tolerated but can produce odd output.
- **Study notes:** `writeStruct` drives field inclusion rules (proto3 zero elision, oneof unwrapping); `writeAny` contains most type-specific formatting behavior.

## FILE: [sources/virtualization-containers/buildah/vendor/github.com/gogo/protobuf/proto/text_gogo.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/github.com/gogo/protobuf/proto/text_gogo.go)
- **Purpose:** gogo enum text rendering helper for `TextMarshaler`.
- **Important symbols/config:** `TextMarshaler.writeEnum`, `enumStringMaps`, pointer/non-pointer enum extraction.
- **Dependencies:** Shared text marshaler and enum registry maps.
- **Integration role:** Converts numeric enum values to symbolic names in text output when mapping exists; falls back to generic value rendering.
- **Risks:** Missing enum map silently degrades to numeric output; relies on consistent enum registration.
- **Study notes:** Small but critical for readable text output parity with proto conventions.

## FILE: [sources/virtualization-containers/buildah/vendor/github.com/gogo/protobuf/proto/text_parser.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/github.com/gogo/protobuf/proto/text_parser.go)
- **Purpose:** Text-format protobuf parser and loader into message structs (including oneof, maps, extensions, expanded `Any`).
- **Important symbols/config:** `textParser` tokenizer (`next/back/advance`), `ParseError` with line/offset, `readStruct`, `readAny`, `consumeExtName`, quoted-string `unquoteC/unescape`.
- **Dependencies:** Reflection metadata (`GetProperties`), extension registration/get/set APIs, message registry (`MessageType`), binary marshal/unmarshal for expanded `Any`, timestamp/duration conversion helpers.
- **Integration role:** Complements text marshaler; powers `UnmarshalText` for config/test/debug ingestion and round-tripping.
- **Risks:** Parser is permissive in places (optional separators, list notation), but has many runtime error branches; reflection-based assignment can fail with malformed input types; required-field tracking can delay errors.
- **Study notes:** Understand grammar via `readStruct` loop: field/extension/Any dispatch + colon rules + type-directed `readAny`.

## FILE: [sources/virtualization-containers/buildah/vendor/github.com/gogo/protobuf/proto/timestamp.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/github.com/gogo/protobuf/proto/timestamp.go)
- **Purpose:** Validation and conversion logic between internal protobuf `timestamp` message and `time.Time`.
- **Important symbols/config:** `minValidSeconds`, `maxValidSeconds`, `validateTimestamp`, `timestampFromProto`, `timestampProto`.
- **Dependencies:** Go `time` plus internal `timestamp` struct type.
- **Integration role:** Used by stdtime marshal/unmarshal adapters to enforce protobuf timestamp validity boundaries.
- **Risks:** Invalid timestamps return non-zero `time.Time` plus error (intentional but easy to misuse if caller ignores error).
- **Study notes:** Range is `[0001-01-01, 10000-01-01)` and nanos must be `[0,1e9)`; always check returned error.

## FILE: [sources/virtualization-containers/buildah/vendor/github.com/gogo/protobuf/proto/timestamp_gogo.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/github.com/gogo/protobuf/proto/timestamp_gogo.go)
- **Purpose:** Defines lightweight internal protobuf `timestamp` message type and registers it.
- **Important symbols/config:** `timeType` (`reflect.Type` for `time.Time`), `timestamp` struct with proto tags, `init()` `RegisterType`.
- **Dependencies:** Reflection and `time` type metadata; protobuf type registry.
- **Integration role:** Structural backing for conversion and stdtime adapters in marshal/unmarshal/text paths.
- **Risks:** Registration/type-name mismatch would break dynamic lookup paths; otherwise straightforward.
- **Study notes:** This is infrastructure glue enabling WKT-like behavior in gogo runtime without importing external generated WKTs.

## FILE: [sources/virtualization-containers/buildah/vendor/github.com/gogo/protobuf/proto/wrappers.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/github.com/gogo/protobuf/proto/wrappers.go)
- **Purpose:** Generates marshal/unmarshal/sizer closures for wrapper-style scalar fields (DoubleValue/Int32Value/etc.) including pointer/slice variants.
- **Important symbols/config:** Families like `makeStd*ValueMarshaler` and `makeStd*ValueUnmarshaler`; repeated pattern: wrap scalar into wrapper message, `Marshal/Unmarshal`, length-delimited wire handling.
- **Dependencies:** `marshalInfo`/`unmarshalInfo`, reflection pointer helpers, wrapper message structs (from `wrappers_gogo.go`), core `Marshal/Unmarshal`, varint helpers.
- **Integration role:** Implements `wktptr` behavior path selected by `typeUnmarshaler`, letting primitive Go fields map to protobuf wrapper wire encoding.
- **Risks:** Reflection and per-element wrapper allocation can be expensive for large slices; pointer nil semantics must match caller expectations; strict wire-type checks return internal bad-wire errors.
- **Study notes:** Code is highly templated by scalar type and container shape; compare one family to understand all.

## FILE: [sources/virtualization-containers/buildah/vendor/github.com/gogo/protobuf/proto/wrappers_gogo.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/github.com/gogo/protobuf/proto/wrappers_gogo.go)
- **Purpose:** Defines internal wrapper message structs (`float64Value`, `int32Value`, etc.) and registers them.
- **Important symbols/config:** Nine wrapper structs with protobuf field tags on `Value`; `Reset/ProtoMessage/String`; `init()` `RegisterType` calls.
- **Dependencies:** Protobuf runtime type registry and interfaces.
- **Integration role:** Data-model counterparts used by `wrappers.go` to encode/decode scalar-as-message wrappers.
- **Risks:** Minimal logic here; correctness depends mostly on tags and registration names.
- **Study notes:** This file provides the concrete message types; behavior lives in generated closure factories in `wrappers.go`.

