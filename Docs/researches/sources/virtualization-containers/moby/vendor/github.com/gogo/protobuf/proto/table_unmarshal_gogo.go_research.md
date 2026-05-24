# Research: sources/virtualization-containers/moby/vendor/github.com/gogo/protobuf/proto/table_unmarshal_gogo.go

Source group: `group-033384-6345508fd427`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/gogo/protobuf/proto/table_merge.go`

- **Purpose:** Reflection-driven merge engine for protobuf messages (`Merge(dst, src)`), including scalar/repeated/map/message/oneof fields, extensions, and `XXX_unrecognized`.
- **Important symbols/configuration:** `InternalMessageInfo.Merge`, `mergeInfo`, `mergeFieldInfo`, global `mergeInfoMap`; lazy init via `atomic.LoadInt32` + `computeMergeInfo`; zero-value fast-path via `unsafeAllowed`, `isPointer`, `basicWidth`.
- **Dependencies:** `reflect`, `sync`, `sync/atomic`, internal pointer helpers (`pointer`, `toField`, `valToPointer`), `GetProperties`, extension APIs (`extendable`, `mergeExtension`), `Clone`.
- **Integration role:** Core runtime path for “merge semantics” used by generated message helpers and recursive message handling.
- **Risks:** Heavy reflection and many panic paths on unexpected struct/tag shapes; subtle proto2/proto3 semantics (zero-value handling, bytes copy behavior); concurrency correctness relies on atomic + mutex discipline.
- **Study notes:** Field merge closures are generated once per type and cached; maps deep-copy pointer/slice values but assign basic values directly; oneof/interface merging depends on runtime type matching.

## `sources/virtualization-containers/moby/vendor/github.com/gogo/protobuf/proto/table_unmarshal.go`

- **Purpose:** Main binary protobuf decode pipeline from bytes to message structs using precomputed per-type unmarshal tables.
- **Important symbols/configuration:** `InternalMessageInfo.Unmarshal`, `unmarshalInfo`, `unmarshalFieldInfo`, `setTag`, `fieldUnmarshaler`, `typeUnmarshaler`; dense vs sparse tag dispatch; required-field bitmask (`reqMask`); unknown field preservation in `XXX_unrecognized`/extensions.
- **Dependencies:** `reflect`, `sync/atomic`, wire helpers (`decodeVarint`, `skipField`, `findEndGroup`), extension machinery, oneof metadata (`XXX_OneofFuncs`/`XXX_OneofWrappers`), UTF-8 validation (`proto3`).
- **Integration role:** Primary decode engine used by generated `.pb.go`; recursively decodes submessages, groups, maps, oneofs, custom types, stdtime/stdduration, and wrapper-style pointer variants.
- **Risks:** Large reflection surface with panic-on-bad-tags; malformed wire data can trigger many EOF/wire errors; required-field tracking capped at 64 fields; unknown/extension handling complexity is easy to regress.
- **Study notes:** `errInternalBadWireType` is used as control flow to treat mismatched fragments as unknown; packed repeated handling is duplicated across scalar unmarshalers for performance.

## `sources/virtualization-containers/moby/vendor/github.com/gogo/protobuf/proto/table_unmarshal_gogo.go`

- **Purpose:** Gogo-specific unmarshaler constructors that override/extend base behavior for messages, custom types, `stdtime`, and `stdduration`.
- **Important symbols/configuration:** `makeUnmarshalMessage`, `makeUnmarshalMessageSlice`, `makeUnmarshalCustom*`, `makeUnmarshalTime*`, `makeUnmarshalDuration*`; gogo deltas like `f.appendRef(...)`.
- **Dependencies:** Base unmarshal helpers (`decodeVarint`, `Unmarshal`, `errInternalBadWireType`), reflection, local `timestamp`/`duration` conversion helpers.
- **Integration role:** Plug-in constructors called by `typeUnmarshaler` paths in `table_unmarshal.go` when gogo tags/options are present.
- **Risks:** Behavioral differences from upstream (`v := f` vs pointer getter, `appendRef`) can surprise maintainers; repeated reflection allocations may be costly.
- **Study notes:** This file is mostly adapter glue: decode length-delimited payload, unmarshal temp proto wrapper, convert/set Go-native type.

## `sources/virtualization-containers/moby/vendor/github.com/gogo/protobuf/proto/text.go`

- **Purpose:** Text-format protobuf marshaler implementation (pretty and compact modes), including extensions and optional `Any` expansion.
- **Important symbols/configuration:** `TextMarshaler{Compact, ExpandAny}`, `textWriter`, `writeStruct`, `writeAny`, `writeProto3Any`, `writeUnknownStruct`, extension writers.
- **Dependencies:** Reflection property metadata (`GetProperties`), extension maps/APIs, `encoding.TextMarshaler`, time conversion helpers, unknown-field `Buffer`.
- **Integration role:** Human-readable serialization path used for logging/debug/testing interoperability with protobuf text format.
- **Risks:** Reflection-heavy and potentially slow; output differences based on proto2/proto3 zero-value omission; concurrent mutation warning around struct copies is explicitly handled but still nuanced.
- **Study notes:** Handles oneof, maps (sorted keys), enum rendering, unknown bytes rendering, and preserves canonical extension ordering.

## `sources/virtualization-containers/moby/vendor/github.com/gogo/protobuf/proto/text_gogo.go`

- **Purpose:** Gogo enum text rendering helper.
- **Important symbols/configuration:** `TextMarshaler.writeEnum`; looks up `enumStringMaps[props.Enum]`, falls back to `writeAny`.
- **Dependencies:** Global enum metadata maps and reflection.
- **Integration role:** Called from `writeStruct` in `text.go` for enum fields.
- **Risks:** Uses fallback paths if enum map/key missing; map absence may hide registration/config issues.
- **Study notes:** Pointer and non-pointer enum values are both supported.

## `sources/virtualization-containers/moby/vendor/github.com/gogo/protobuf/proto/text_parser.go`

- **Purpose:** Text-format protobuf parser (`UnmarshalText`) converting text protobuf into message structs.
- **Important symbols/configuration:** `textParser`, tokenizer (`next`, `advance`, `unquoteC`), `readStruct`, `readAny`, extension/Any parsing (`consumeExtName`), optional separators for compatibility.
- **Dependencies:** Reflection metadata (`GetProperties`, oneof maps), enum maps, extension registry APIs, binary `Marshal` for packing expanded `Any`, timestamp/duration conversions.
- **Integration role:** Inverse of `text.go`; used for ingesting protobuf text fixtures/debug input.
- **Risks:** Reflection/parsing complexity with many edge cases; repeated/non-repeated enforcement; `Any` unpack conflict checks (`anyRepeatedlyUnpacked`); malformed escapes/UTF-8 parsing errors.
- **Study notes:** Supports both `<...>` and `{...}`, list notation for repeated fields (`[a,b]`), comments (`#`), and quoted/concatenated strings.

## `sources/virtualization-containers/moby/vendor/github.com/gogo/protobuf/proto/timestamp.go`

- **Purpose:** Validation and conversion utilities between internal `timestamp` proto struct and Go `time.Time`.
- **Important symbols/configuration:** bounds constants (`minValidSeconds`, `maxValidSeconds`), `validateTimestamp`, `timestampFromProto`, `timestampProto`.
- **Dependencies:** `time`, error formatting; internal `timestamp` type from gogo companion file.
- **Integration role:** Shared by stdtime marshal/unmarshal and text parser/marshaler conversions.
- **Risks:** Nil timestamp handling intentionally returns error with non-zero fallback time; range enforcement can reject otherwise representable Go times.
- **Study notes:** Valid range is `[0001-01-01, 10000-01-01)` with nanos `[0,1e9)`.

## `sources/virtualization-containers/moby/vendor/github.com/gogo/protobuf/proto/timestamp_gogo.go`

- **Purpose:** Defines gogo-local `timestamp` message type used for stdtime bridging.
- **Important symbols/configuration:** `timestamp{Seconds,Nanos}`, `Reset/ProtoMessage/String`, `timeType`, `init` registration (`RegisterType`).
- **Dependencies:** `reflect`, `time`, runtime type registry.
- **Integration role:** Concrete message used by marshal/unmarshal helper paths for time conversion.
- **Risks:** Registration/type-name coupling; if altered, stdtime helper interoperability breaks.
- **Study notes:** This is an internal stand-in for well-known `Timestamp`, not public API model code.

## `sources/virtualization-containers/moby/vendor/github.com/gogo/protobuf/proto/wrappers.go`

- **Purpose:** Marshal/unmarshal factories for well-known wrapper semantics (`DoubleValue`, `Int32Value`, etc.) across scalar, pointer, slice, and pointer-slice forms.
- **Important symbols/configuration:** Repeating factory families `makeStd*ValueMarshaler` and `makeStd*Value*Unmarshaler`; wrappers decoded via temporary wrapper messages and set through reflection.
- **Dependencies:** `Marshal`/`Unmarshal`, `Size`, varint helpers, reflection pointer/slice utilities, wrapper structs from `wrappers_gogo.go`.
- **Integration role:** Used by `typeUnmarshaler`/marshal table setup when `wktptr` option is enabled.
- **Risks:** Highly repetitive code increases maintenance drift risk; repeated alloc/unmarshal of tiny wrapper messages may be performance hotspot.
- **Study notes:** Consistent pattern: serialize wrapped message as length-delimited embedded payload, then assign extracted `.Value`.

## `sources/virtualization-containers/moby/vendor/github.com/gogo/protobuf/proto/wrappers_gogo.go`

- **Purpose:** Defines local wrapper message structs (`float64Value`, `stringValue`, etc.) and registers them.
- **Important symbols/configuration:** Nine wrapper structs each with `Value` field + protobuf tag, basic proto methods, `init` with `RegisterType`.
- **Dependencies:** Runtime type registry in `proto`.
- **Integration role:** Data model foundation consumed by wrapper marshal/unmarshal factory code in `wrappers.go`.
- **Risks:** Tag or registration mismatches would break wrapper encoding compatibility.
- **Study notes:** Names/types intentionally mirror protobuf well-known wrapper payload layouts while using gogo-local type names.

