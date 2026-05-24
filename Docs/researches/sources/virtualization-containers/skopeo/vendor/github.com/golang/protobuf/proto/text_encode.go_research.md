# Research: sources/virtualization-containers/skopeo/vendor/github.com/golang/protobuf/proto/text_encode.go

Source group: `group-037307-d9e85b4c2409`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/github.com/golang/protobuf/proto/buffer.go`
- **Purpose**: Legacy v1 `Buffer` helper for protobuf wire encode/decode, now mostly a thin wrapper over `protowire` and v2 marshal/unmarshal paths.
- **Important symbols/config**:
  - Wire constants (`WireVarint`, `WireFixed32`, etc.) mirror protobuf wire types.
  - `Buffer{buf, idx, deterministic}` with `SetDeterministic` controlling map-order deterministic marshaling.
  - Top-level and method forms of varint/fixed/bytes/string/message encode/decode.
  - `consumeGroup` parses deprecated group wire format with depth tracking.
  - `DebugPrint` renders unknown bytes using `prototext`.
- **Dependencies**: `encoding/protowire`, `encoding/prototext`, `runtime/protoimpl`, local `marshalAppend`, `UnmarshalMerge`, `Size`.
- **Integration role**: Compatibility surface for older callers expecting mutable buffer-style incremental wire operations.
- **Risks**:
  - Many methods return `error` but cannot fail in normal path (API legacy awkwardness).
  - Group parsing is complex/legacy and easiest place for malformed-input edge bugs.
  - `DecodeRawBytes(false)` returns subslice aliasing internal buffer.
- **Study notes**: Good file to understand how v1 API preserves behavior while delegating core wire work to v2/protowire primitives.

### `sources/virtualization-containers/skopeo/vendor/github.com/golang/protobuf/proto/defaults.go`
- **Purpose**: Recursively populate unset scalar fields with declared proto defaults.
- **Important symbols/config**:
  - `SetDefaults(m Message)` entrypoint.
  - `setDefaults(protoreflect.Message)` iterates descriptors, applies defaults only when `!Has(fd)`, `HasDefault`, and not in oneof.
  - Bytes defaults are copied (`append([]byte(nil), ...)`) to avoid shared mutable backing.
  - Recurses into populated singular/list/map message fields.
- **Dependencies**: `protoreflect` descriptors and reflective field access.
- **Integration role**: Post-unmarshal normalization utility for proto2-style defaults in legacy code paths.
- **Risks**:
  - Does not set defaults inside unset message subtrees (only recurses into populated messages).
  - Oneof defaults intentionally skipped; callers may mis-assume otherwise.
- **Study notes**: Reflective traversal pattern matches `discard.go`; useful reference for recursive message walking.

### `sources/virtualization-containers/skopeo/vendor/github.com/golang/protobuf/proto/deprecated.go`
- **Purpose**: Retains deprecated v1 APIs/types for source compatibility, many as stubs or wrappers.
- **Important symbols/config**:
  - Legacy errors (`ErrNil`, `ErrTooLarge`, `ErrInternalBadWireType`) marked “no longer returned”.
  - MessageSet functions return `"not implemented"`.
  - `EnumName`, `UnmarshalJSONEnum` preserve legacy enum JSON parsing behavior (string/new style + int/old style).
  - `InternalMessageInfo` methods bridge to v2 (`Merge`, `Size`, deterministic marshal, merge unmarshal).
- **Dependencies**: stdlib `encoding/json`, `strconv`, `fmt`; v2 `proto`.
- **Integration role**: Shim layer to keep old generated/user code compiling during v1→v2 transition.
- **Risks**:
  - Stubbed MessageSet APIs can surprise runtime callers.
  - `UnmarshalJSONEnum` indexes `data[0]` without empty-check (caller must pass non-empty JSON token).
  - Typoed deprecation comments (“intenal-use”) indicate low-maintenance legacy area.
- **Study notes**: Treat this as compatibility debt; avoid new usage.

### `sources/virtualization-containers/skopeo/vendor/github.com/golang/protobuf/proto/discard.go`
- **Purpose**: Remove unknown fields recursively from a message tree.
- **Important symbols/config**:
  - `DiscardUnknown(m Message)` public entry.
  - `discardUnknown(protoreflect.Message)` traverses singular/list/map message fields then clears `GetUnknown`.
- **Dependencies**: `protoreflect` reflection APIs.
- **Integration role**: Optional sanitization after unmarshal when unknown field retention is undesirable.
- **Risks**:
  - Destructive; drops forward-compatibility payload that might otherwise round-trip.
- **Study notes**: Traversal structure parallels `setDefaults`; shared recursion idiom in this package.

### `sources/virtualization-containers/skopeo/vendor/github.com/golang/protobuf/proto/extensions.go`
- **Purpose**: Full legacy extension-field management (query/get/set/clear/list), bridging known+unknown extension states.
- **Important symbols/config**:
  - Aliases: `ExtensionDesc`, `ExtensionRange`; deprecated internal extension types.
  - Errors: `ErrMissingExtension`, `errNotExtendable`.
  - `HasExtension`, `ClearExtension`, `ClearAllExtensions`, `GetExtension(s)`, `SetExtension`, `SetRawExtension`, `ExtensionDescs`.
  - `extensionResolver` lets single provided extension override global registry during ad-hoc unmarshal.
  - `isValidExtension`, `clearUnknown`, `fieldNum` helpers.
- **Dependencies**: `protowire`, v2 `proto`, `protoreflect`, `protoregistry`, `protoimpl`, `protoiface`, `reflect`.
- **Integration role**: Critical compatibility layer for proto2 extension-heavy code on top of v2 reflection/runtime.
- **Risks**:
  - Mixed known/unknown extension state is subtle; clearing and lazy hydration can change message internals.
  - `SetRawExtension` panics on field-number mismatch.
  - Returned scalar extensions are pointer-wrapped for v1 compatibility, easy to misuse in modern code.
- **Study notes**: This is one of the densest compatibility files; understand unknown-field scanning and resolver usage first.

### `sources/virtualization-containers/skopeo/vendor/github.com/golang/protobuf/proto/properties.go`
- **Purpose**: Legacy open-struct metadata parsing/caching from struct tags (`protobuf`, `protobuf_oneof`, map key/value tags).
- **Important symbols/config**:
  - Types: `StructProperties`, `Properties`, `OneofProperties` (all deprecated).
  - `Properties.Parse` decodes tag grammar (`wire,num,opt/req/rep,packed,name=...,def=...` etc.).
  - `GetProperties` with `sync.Map` cache; `newProperties` builds field list and oneof wrapper mapping.
  - Legacy discovery of oneof wrappers via `XXX_OneofFuncs`, `XXX_OneofWrappers`, or `protoimpl.MessageInfo`.
- **Dependencies**: `reflect`, `strconv`, `strings`, `sync`, `protoreflect`, `protoimpl`.
- **Integration role**: Supports old reflection-by-struct-tag workflows and generated-code conventions pre-v2 reflection.
- **Risks**:
  - Panics when type is not expected generated open-struct form.
  - Heavily dependent on legacy generated method names and conventions.
  - `Less/Swap` stubs are inert; don’t assume sortable behavior.
- **Study notes**: Mostly migration-era scaffolding; modern code should rely on `protoreflect` descriptors directly.

### `sources/virtualization-containers/skopeo/vendor/github.com/golang/protobuf/proto/proto.go`
- **Purpose**: Core package-level compatibility definitions and v1↔v2 conversion helpers.
- **Important symbols/config**:
  - Compile-time constants `ProtoPackageIsVersion1..4` for generated-code compatibility checks.
  - Type aliases/interfaces: `Message` (`protoiface.MessageV1`), `Marshaler`, `Unmarshaler`, `Merger`.
  - Conversion helpers: `MessageV1`, `MessageV2`, `MessageReflect`.
  - `RequiredNotSetError` + `checkRequiredNotSet`.
  - `Clone`, `Merge`, `Equal` delegate to v2.
- **Dependencies**: v2 `proto`, `protoreflect`, `protoiface`, `protoimpl`.
- **Integration role**: Central adapter layer; other files call these helpers to route behavior through v2 runtime.
- **Risks**:
  - Deprecated interfaces still exposed; custom implementations can diverge from v2 expectations.
- **Study notes**: Read first when mapping how v1 API surfaces are translated into v2 operations.

### `sources/virtualization-containers/skopeo/vendor/github.com/golang/protobuf/proto/registry.go`
- **Purpose**: Legacy global registration/lookup APIs for files, enums, messages, and extensions with local caches backed by v2 registries.
- **Important symbols/config**:
  - File APIs: `RegisterFile`, `FileDescriptor` with gzip descriptor handling.
  - Enum APIs: `RegisterEnum`, `EnumValueMap`, `walkEnums`, package-level staleness cache (`numFilesCache`).
  - Message APIs: `RegisterType`, `RegisterMapType`, `MessageType`, `MessageName`.
  - Extension APIs: `RegisterExtension`, `RegisteredExtensions`.
- **Dependencies**: `protoregistry`, `protodesc`, `protoreflect`, `protoimpl`, `reflect`, `gzip`, `sync`.
- **Integration role**: Compatibility registry facade for old generated code while leveraging v2 global registries.
- **Risks**:
  - Panics on duplicate/invalid registrations.
  - Cache staleness logic is heuristic (counts), not strict invalidation.
  - `ioutil.ReadAll` legacy usage (works, but old API).
- **Study notes**: Good example of “local cache + authoritative global registry” transition design.

### `sources/virtualization-containers/skopeo/vendor/github.com/golang/protobuf/proto/text_decode.go`
- **Purpose**: Parse protobuf text format into messages; includes custom legacy parser path.
- **Important symbols/config**:
  - `wrapTextUnmarshalV2 = false` selects custom parser, not v2 `prototext.Unmarshal`.
  - `ParseError` with line/offset info.
  - `UnmarshalText` resets message then parses and checks required fields.
  - `textParser` tokenizer/parser supports fields, oneofs, lists, maps, extensions, expanded `Any` (`[type/url] { ... }`), comments, separators.
  - String escape handling via `unquoteC`/`unescape`.
- **Dependencies**: `prototext` (optional path), v2 `proto`, `protoreflect`, `protoregistry`, stdlib parsing/utf8.
- **Integration role**: Preserves v1 text-format behavior and error style for legacy callers.
- **Risks**:
  - Custom parser complexity and backward-compat quirks (e.g., C++-style hex two’s-complement parsing).
  - Behavior differs from v2 parser due to flag default and permissive legacy rules.
  - Manual tokenization can be sensitive to malformed input corner cases.
- **Study notes**: If debugging text parse discrepancies, first check whether legacy path is active (`wrapTextUnmarshalV2`).

### `sources/virtualization-containers/skopeo/vendor/github.com/golang/protobuf/proto/text_encode.go`
- **Purpose**: Marshal messages to protobuf text format (pretty or compact), with optional expanded `Any`.
- **Important symbols/config**:
  - `wrapTextMarshalV2 = false` selects custom writer path.
  - `TextMarshaler{Compact, ExpandAny}` and convenience funcs (`MarshalText`, `CompactTextString`, etc.).
  - `textWriter` manages indentation/newline compaction.
  - `writeMessage` handles oneofs, lists, sorted map keys, unknown fields, and extensions.
  - `writeProto3Any` expands `google.protobuf.Any` when resolvable.
- **Dependencies**: `prototext` (optional path), `protowire`, v2 `proto`, `protoreflect`, `protoregistry`, `sort`, `math`.
- **Integration role**: Legacy text output compatibility layer with deterministic-ish map ordering.
- **Risks**:
  - Unknown fields output is best-effort; malformed unknown bytes terminate parsing quietly.
  - Custom escaping/formatting may not match modern `prototext` exactly.
  - `Any` expansion silently falls back when type not linked/unmarshal fails.
- **Study notes**: Map sorting logic is key for stable text output; extension rendering happens after normal fields.

### `sources/virtualization-containers/skopeo/vendor/github.com/golang/protobuf/proto/wire.go`
- **Purpose**: Wire-format marshal/unmarshal/size APIs delegating to v2 runtime.
- **Important symbols/config**:
  - `Size`, `Marshal`, `Unmarshal`, `UnmarshalMerge`, internal `marshalAppend`.
  - Uses `AllowPartial: true`; required-field enforcement deferred via `checkRequiredNotSet`.
  - Deterministic marshal option passed through `marshalAppend`.
  - `zeroBytes` ensures non-nil empty slice return in some marshal paths.
- **Dependencies**: v2 `proto`, `protoiface`, helpers from `proto.go`.
- **Integration role**: Main binary serialization entrypoints used across package and legacy callers.
- **Risks**:
  - `ErrNil` semantics are legacy and partially preserved.
  - Merge behavior on unmarshal can surprise callers expecting overwrite semantics unless using `Unmarshal` (which resets first).
- **Study notes**: This file defines practical wire behavior policy (partial allowed, required checked post-operation).

### `sources/virtualization-containers/skopeo/vendor/github.com/golang/protobuf/proto/wrappers.go`
- **Purpose**: Tiny helper constructors returning pointers to scalar values.
- **Important symbols/config**: `Bool`, `Int`(deprecated), `Int32`, `Int64`, `Uint32`, `Uint64`, `Float32`, `Float64`, `String`.
- **Dependencies**: none beyond language primitives.
- **Integration role**: Convenience for populating optional scalar pointer fields in legacy generated structs.
- **Risks**:
  - Minimal; `Int` can truncate on 64-bit `int` values > `int32`.
- **Study notes**: Pure compatibility sugar; modern APIs often avoid these helpers.

