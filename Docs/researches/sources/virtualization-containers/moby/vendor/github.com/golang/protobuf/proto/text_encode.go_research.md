# Research: sources/virtualization-containers/moby/vendor/github.com/golang/protobuf/proto/text_encode.go

Source group: `group-033407-6d99d9bf4b48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `buffer.go`
- **Purpose:** Legacy v1 `Buffer` API for protobuf wire encode/decode, backed by v2 `protowire` + `proto` internals.
- **Important symbols/config:** `Buffer{buf, idx, deterministic}`, wire constants (`WireVarint` etc.), `SetDeterministic`, `Marshal`/`Unmarshal`, scalar encoders/decoders, `DecodeGroup` + `consumeGroup`.
- **Dependencies:** `protowire`, `prototext`, `protoimpl`, plus package-level `marshalAppend`, `UnmarshalMerge`, `Size`.
- **Integration role:** Compatibility layer for old callers that expect manual buffer-style streaming and primitive field operations.
- **Risks:** Group parsing is manual and depth-based; malformed wire data can fail late. `DecodeRawBytes(false)` aliases backing buffer. Deterministic mode is intentionally non-canonical across languages/builds.
- **Study notes:** Compare `consumeGroup` behavior to modern `protowire` group handling; this file is mostly adapter code, not core serialization logic.

## `defaults.go`
- **Purpose:** Recursively populate unset scalar fields with declared proto defaults.
- **Important symbols/config:** `SetDefaults`, internal `setDefaults`; skips oneof defaults; copies default `bytes` values defensively.
- **Dependencies:** `protoreflect` message/field traversal APIs.
- **Integration role:** Post-construction/post-unmarshal normalization for legacy proto2-style default semantics.
- **Risks:** Mutates message in place; only sets unpopulated fields; oneof defaults intentionally not applied.
- **Study notes:** Message/list/map recursion mirrors traversal style used in `discard.go`.

## `deprecated.go`
- **Purpose:** Preserve removed/legacy v1 surface area with stubs, shims, and deprecated types/errors.
- **Important symbols/config:** Deprecated errors (`ErrNil`, `ErrTooLarge`, `ErrInternalBadWireType`), `Stats`, MessageSet APIs (not implemented), `InternalMessageInfo` methods forwarding to v2.
- **Dependencies:** `encoding/json`, `strconv`, `protoV2`.
- **Integration role:** Source-compat bridge so old generated/runtime code still compiles.
- **Risks:** Many APIs intentionally non-functional (`not implemented`) or misleading for new code paths.
- **Study notes:** `UnmarshalJSONEnum` supports both quoted enum names and legacy numeric JSON enum forms.

## `discard.go`
- **Purpose:** Remove unknown fields recursively from a message graph.
- **Important symbols/config:** `DiscardUnknown`, internal `discardUnknown`, final `m.SetUnknown(nil)` when present.
- **Dependencies:** `protoreflect`.
- **Integration role:** Optional cleanup after unmarshal to prevent unknown field round-tripping.
- **Risks:** Data-loss by design; callers must decide when forward-compat unknown preservation is needed.
- **Study notes:** Traversal logic is nearly parallel to `setDefaults` recursion patterns.

## `extensions.go`
- **Purpose:** Legacy proto2 extension management (query/set/clear/list), including unknown-field fallback behavior.
- **Important symbols/config:** `ExtensionDesc` alias, `ErrMissingExtension`, `HasExtension`, `GetExtension`, `SetExtension`, `ExtensionDescs`, `clearUnknown`.
- **Dependencies:** `protowire`, `proto`, `protoreflect`, `protoregistry`, `protoimpl`, `reflect`.
- **Integration role:** Critical compatibility for old extension-heavy schemas and generated v1 APIs.
- **Risks:** Heavy reflection/type checks; runtime errors for mismatched extension types/messages; unknown/known extension state reconciliation is subtle.
- **Study notes:** `GetExtension` can lazily unmarshal extension bytes from unknown fields via custom `extensionResolver`.

## `properties.go`
- **Purpose:** Legacy reflection metadata for open-struct generated messages and oneofs.
- **Important symbols/config:** `StructProperties`, `Properties`, `OneofProperties`, `Parse`, `GetProperties`, cache (`propertiesCache`), oneof wrapper discovery (`XXX_OneofFuncs`, `XXX_OneofWrappers`, `ProtoMessageInfo`).
- **Dependencies:** `reflect`, `sync`, `strings`, `strconv`, `protoimpl`, `protoreflect`.
- **Integration role:** Supports older reflection/introspection patterns based on struct tags instead of modern descriptors.
- **Risks:** Deprecated and brittle to nonstandard/generated type shapes; panics for unexpected types.
- **Study notes:** Tag parser defines wire/type flags and default parsing behavior used by old ecosystem tooling.

## `proto.go`
- **Purpose:** Core v1 facade and type bridge to v2 protobuf runtime.
- **Important symbols/config:** version sentinel constants, `Message` alias (`protoiface.MessageV1`), `MessageV1`/`MessageV2`/`MessageReflect`, `Clone`, `Merge`, `Equal`, `RequiredNotSetError`.
- **Dependencies:** `protoV2`, `protoreflect`, `protoiface`, `protoimpl`.
- **Integration role:** Anchor of compatibility package; nearly all other files call these conversion helpers.
- **Risks:** Interface is deprecated and intentionally limited; callers can mis-assume v1 semantics while actually using v2 behavior underneath.
- **Study notes:** `checkRequiredNotSet` wraps `protoV2.CheckInitialized` into v1-specific error type.

## `registry.go`
- **Purpose:** Legacy registration/lookups for files, enums, messages, and extensions with local caches plus v2 registry bridging.
- **Important symbols/config:** `RegisterFile`, `FileDescriptor`, `RegisterEnum`/`EnumValueMap`, `RegisterType`/`MessageType`, `RegisterExtension`, `RegisteredExtensions`; caches via `sync.Map`.
- **Dependencies:** gzip/i/o/reflect/sync plus `protodesc`, `protoreflect`, `protoregistry`, `protoimpl`.
- **Integration role:** Keeps old generated registration calls operational while interoperating with global v2 registries.
- **Risks:** Panics on duplicate or invalid registration; cache staleness logic is heuristic (file-count based) before refresh.
- **Study notes:** Map-entry pseudo-message handling in `MessageType` is a key compatibility edge case.

## `text_decode.go`
- **Purpose:** Parse protobuf text format into messages; default path uses custom legacy parser (`wrapTextUnmarshalV2 = false`).
- **Important symbols/config:** `ParseError`, `UnmarshalText`, `textParser` tokenizer/state machine, extension/Any parsing, C++-compat number/escape handling.
- **Dependencies:** `prototext` (optional path), `protoV2`, `protoreflect`, `protoregistry`, `encoding`, `utf8`, `strconv`, `strings`.
- **Integration role:** Backward-compatible text parsing behavior (including quirks) for old workflows/tests.
- **Risks:** Custom parser complexity (token backtracking, escape rules, permissive separators); behavior differences vs pure v2 parser are intentional.
- **Study notes:** Supports expanded Any syntax (`[type/url] { ... }`) and extension fields in `[...]`.

## `text_encode.go`
- **Purpose:** Emit protobuf text format; default path uses custom legacy writer (`wrapTextMarshalV2 = false`).
- **Important symbols/config:** `TextMarshaler{Compact, ExpandAny}`, helpers (`MarshalTextString`, `CompactTextString`), `textWriter`, deterministic map-key sorting, unknown/extension rendering.
- **Dependencies:** `prototext` (optional path), `protowire`, `proto`, `protoreflect`, `protoregistry`, `math`, `sort`.
- **Integration role:** Stable-ish legacy text output with compatibility features not identical to modern v2 formatting defaults.
- **Risks:** Formatting and escaping semantics are legacy-specific; unknown field printing can stop silently on malformed raw bytes.
- **Study notes:** `ExpandAny` resolves type URLs and pretty-prints embedded messages when descriptors are registered.

## `wire.go`
- **Purpose:** Wire-format marshal/unmarshal/size entrypoints for v1 package, delegated to v2 runtime.
- **Important symbols/config:** `Size`, `Marshal`, `marshalAppend`, `Unmarshal`, `UnmarshalMerge`, `zeroBytes`.
- **Dependencies:** `protoV2`, `protoiface`, plus `MessageV2`/`checkRequiredNotSet`.
- **Integration role:** Main binary serialization bridge used by higher-level APIs (`Buffer`, callers of `proto.Marshal`/`proto.Unmarshal`).
- **Risks:** `ErrNil` behavior is legacy-sensitive; `AllowPartial: true` plus post-check can surprise callers expecting strict fail-fast.
- **Study notes:** `Unmarshal` resets message first; `UnmarshalMerge` preserves existing content and merges.

## `wrappers.go`
- **Purpose:** Tiny helpers returning pointers to scalar values for legacy optional-field ergonomics.
- **Important symbols/config:** `Bool`, `Int`(deprecated), `Int32`, `Int64`, `Uint32`, `Uint64`, `Float32`, `Float64`, `String`.
- **Dependencies:** none beyond language primitives.
- **Integration role:** Convenience API used by older generated code/tests constructing pointer scalars.
- **Risks:** Minimal; `Int` narrows from platform `int` to `int32`.
- **Study notes:** Pure compatibility sugar; no protobuf runtime coupling here.

