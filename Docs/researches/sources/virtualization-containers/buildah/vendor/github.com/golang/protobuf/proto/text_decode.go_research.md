# Research: sources/virtualization-containers/buildah/vendor/github.com/golang/protobuf/proto/text_decode.go

Source group: `group-027703-14d702e3beac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/github.com/golang/protobuf/proto/buffer.go`
- **Purpose:** Legacy v1 `Buffer` API for protobuf wire encode/decode, now implemented via v2 `protowire`/marshal paths.
- **Important symbols/config:** wire constants (`WireVarint`, etc.), `Buffer{buf, idx, deterministic}`, `SetDeterministic`, `Marshal`/`Unmarshal`, primitive `Encode*`/`Decode*`, `consumeGroup`.
- **Dependencies:** `protowire`, `prototext`, `protoimpl`, plus local `marshalAppend`/`UnmarshalMerge`.
- **Integration role:** Compatibility layer for callers still using stateful v1 buffer methods instead of direct v2 APIs.
- **Risks:** deterministic mode is explicitly non-canonical/stability-limited; decode methods advance shared cursor; `DecodeRawBytes(false)` aliases backing storage; group parsing is legacy/complex; `DebugPrint` is debug-only stdout behavior.
- **Study notes:** `consumeGroup` tracks nested group depth manually; `unknownFields` shim is only for formatting raw unknown bytes through `prototext`.

## `sources/virtualization-containers/buildah/vendor/github.com/golang/protobuf/proto/defaults.go`
- **Purpose:** Fill unset scalar fields with declared defaults, recursively through populated nested messages.
- **Important symbols/config:** `SetDefaults`, internal `setDefaults`, oneof exclusion, bytes default copy (`append([]byte(nil), ...)`) to avoid aliasing.
- **Dependencies:** `protoreflect` message/field descriptors and reflective mutation.
- **Integration role:** Post-unmarshal or pre-use normalization for proto2-style defaults in v1 compatibility flows.
- **Risks:** mutates message in place; does not set oneof members; only recurses into currently populated message/list/map values.
- **Study notes:** Two-pass shape: first set missing defaults, then recurse with `Range` over present fields.

## `sources/virtualization-containers/buildah/vendor/github.com/golang/protobuf/proto/deprecated.go`
- **Purpose:** Keep deprecated v1 surface area compiling, mostly no-op/stub behavior.
- **Important symbols/config:** legacy errors (`ErrNil`, etc.) marked “no longer returned,” `Stats`/`GetStats`, MessageSet stubs, enum helpers, `InternalMessageInfo` bridge methods.
- **Dependencies:** `encoding/json`, `strconv`, v2 `proto` for marshal/merge/size/unmarshal bridging.
- **Integration role:** Backward compatibility for old generated/runtime call paths during v1→v2 transition.
- **Risks:** many functions return “not implemented”; typoed “intenal-use” comments reflect legacy quality; callers relying on old semantics can silently degrade.
- **Study notes:** `UnmarshalJSONEnum` supports both string and numeric enum JSON forms for compatibility.

## `sources/virtualization-containers/buildah/vendor/github.com/golang/protobuf/proto/discard.go`
- **Purpose:** Recursively remove unknown fields from a message graph.
- **Important symbols/config:** `DiscardUnknown`, internal `discardUnknown`, traversal for singular/list/map message fields, final `SetUnknown(nil)`.
- **Dependencies:** `protoreflect` reflective traversal APIs.
- **Integration role:** Optional cleanup after unmarshal when forward-unknown preservation is undesired.
- **Risks:** strips forward-compatible data and extension-like unknown payloads permanently.
- **Study notes:** Recurses first, then clears unknown bytes on current node.

## `sources/virtualization-containers/buildah/vendor/github.com/golang/protobuf/proto/extensions.go`
- **Purpose:** Legacy proto2 extension management API (presence, get/set/clear, descriptor listing).
- **Important symbols/config:** aliases (`ExtensionDesc`, `ExtensionRange`), `ErrMissingExtension`, `HasExtension`, `GetExtension`, `SetExtension`, `SetRawExtension`, `ExtensionDescs`, `clearUnknown`, `isValidExtension`.
- **Dependencies:** `protowire`, v2 `proto`, `protoreflect`, `protoregistry`, `protoimpl`, `protoiface`, `reflect`.
- **Integration role:** Bridges old extension access patterns onto v2 reflection/registry and unknown-field storage.
- **Risks:** `SetRawExtension` can panic on field-number mismatch; type checks are strict and error-prone for callers; map iteration order in descriptor collection is undefined.
- **Study notes:** `GetExtension` can lazily unmarshal from unknown bytes via `extensionResolver` and then migrate data into known extension storage.

## `sources/virtualization-containers/buildah/vendor/github.com/golang/protobuf/proto/properties.go`
- **Purpose:** Deprecated reflection metadata parser for open-struct generated messages.
- **Important symbols/config:** `StructProperties`, `Properties`, `OneofProperties`, tag parser (`Parse`), `GetProperties` cache, `newProperties` oneof-wrapper discovery.
- **Dependencies:** `reflect`, `sync.Map`, `strconv/strings`, `protoreflect`, `protoimpl`.
- **Integration role:** Supports legacy code inspecting struct tags/oneof wrappers rather than using modern protobuf reflection directly.
- **Risks:** panics on non-generated/non-struct shapes; relies on fragile legacy methods (`XXX_OneofFuncs`, `XXX_OneofWrappers`); compatibility-driven `XXX_` renaming can surprise consumers.
- **Study notes:** `Less`/`Swap` are inert stubs, indicating historical interface compatibility rather than active sorting behavior.

## `sources/virtualization-containers/buildah/vendor/github.com/golang/protobuf/proto/proto.go`
- **Purpose:** Package-level v1 compatibility façade and core type bridges.
- **Important symbols/config:** version constants (`ProtoPackageIsVersion1..4`), `Message` alias, `MessageV1`/`MessageV2`/`MessageReflect`, deprecated self-serialization interfaces, `RequiredNotSetError`, `Clone`/`Merge`/`Equal`.
- **Dependencies:** v2 `proto`, `protoreflect`, `protoiface`, `protoimpl`.
- **Integration role:** Central shim letting old v1 APIs operate on modern v2 runtime primitives.
- **Risks:** package is deprecated; v1 `Message` is minimally typed and easy to misuse; required-field failures are wrapped and delayed to checks.
- **Study notes:** `isMessageSet` uses optional interface assertion, preserving support for old MessageSet behavior.

## `sources/virtualization-containers/buildah/vendor/github.com/golang/protobuf/proto/registry.go`
- **Purpose:** Legacy global registration and lookup for files/enums/messages/extensions with local caches.
- **Important symbols/config:** `RegisterFile`/`FileDescriptor`, `RegisterEnum`/`EnumValueMap`, `RegisterType`/`RegisterMapType`/`MessageType`, `RegisterExtension`/`RegisteredExtensions`, cache maps and stale-count heuristics.
- **Dependencies:** `gzip`, `bytes`, `ioutil`, `reflect`, `sync`, `protodesc`, `protoreflect`, `protoregistry`, `protoimpl`.
- **Integration role:** Adapts old generated registration calls to v2 global registries while retaining v1 lookup semantics.
- **Risks:** panics on duplicates/invalid descriptors; stale detection based on counts may miss content changes with same counts; global mutable caches can hide ordering/load issues.
- **Study notes:** `MessageType` can synthesize map-entry pseudo-message Go types when no concrete message type exists.

## `sources/virtualization-containers/buildah/vendor/github.com/golang/protobuf/proto/text_decode.go`
- **Purpose:** Legacy protobuf text-format parser/unmarshaler (custom parser path currently active).
- **Important symbols/config:** `wrapTextUnmarshalV2=false`, `ParseError`, `UnmarshalText`, `textParser` tokenizer/backtracking, Any/extension parsing, type-specific scalar parsing, `unquoteC`/`unescape`.
- **Dependencies:** `prototext`, v2 `proto`, `protoreflect`, `protoregistry`, plus stdlib parsing/unicode helpers.
- **Integration role:** Maintains historical text-format behavior and quirks for existing consumers.
- **Risks:** complex manual parser with many edge paths; behavior intentionally diverges from v2 parser; accepts legacy quirks (e.g., C++-style hex negatives), which may surprise strict users.
- **Study notes:** oneof overwrite detection and non-repeated duplicate detection are explicit; comments (`# ...`) are consumed lexer-side.

## `sources/virtualization-containers/buildah/vendor/github.com/golang/protobuf/proto/text_encode.go`
- **Purpose:** Legacy protobuf text marshaler with compact/pretty and Any-expansion options.
- **Important symbols/config:** `TextMarshaler{Compact, ExpandAny}`, `wrapTextMarshalV2=false`, `textWriter`, deterministic map-key sorting, unknown-field and extension emission.
- **Dependencies:** `prototext`, `protowire`, v2 `proto`, `protoreflect`, `protoregistry`, stdlib formatting/sorting/math.
- **Integration role:** Preserves older text output style while interoperating with v2 reflection.
- **Risks:** format differences vs modern `prototext`; unknown wire parse failures silently stop output; no UTF-8 validation for strings (historical behavior).
- **Study notes:** Any expansion is best-effort: unresolved type URLs or unmarshal failures fall back to regular field output.

## `sources/virtualization-containers/buildah/vendor/github.com/golang/protobuf/proto/wire.go`
- **Purpose:** Binary wire marshal/unmarshal/size wrappers over v2 runtime.
- **Important symbols/config:** `Size`, `Marshal`, `marshalAppend`, `Unmarshal`, `UnmarshalMerge`, `zeroBytes`, `AllowPartial: true`, deterministic flag plumbed for append marshal.
- **Dependencies:** v2 `proto`, `protoiface`, and `checkRequiredNotSet` from package core.
- **Integration role:** Main v1 wire entry points used by older callers, delegated to v2 engine.
- **Risks:** partial decoding/encoding allowed internally; required-field validation happens after operations; nil/invalid-message handling is subtle (`ErrNil` paths).
- **Study notes:** `Unmarshal` always resets target first; use `UnmarshalMerge` to preserve existing content.

## `sources/virtualization-containers/buildah/vendor/github.com/golang/protobuf/proto/wrappers.go`
- **Purpose:** Convenience constructors returning pointers to scalar values.
- **Important symbols/config:** `Bool`, `Int32`, `Int64`, `Uint32`, `Uint64`, `Float32`, `Float64`, `String`, and deprecated `Int`.
- **Dependencies:** none beyond language primitives.
- **Integration role:** Supports legacy proto2 optional-field patterns expecting pointer scalars.
- **Risks:** minimal; `Int` narrows to `int32` and is deprecated.
- **Study notes:** Pure helpers; no protobuf runtime/reflection interaction.

