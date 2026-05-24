# Research: sources/virtualization-containers/podman/vendor/github.com/golang/protobuf/proto/text_decode.go

Source group: `group-035263-05b71de9ba51`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `buffer.go`
- **Purpose:** Implements legacy `proto.Buffer` read/write helpers for wire-format encoding/decoding, now backed by `protowire` and v2 marshal/unmarshal paths.
- **Important symbols/config:** Wire type constants (`WireVarint`, `WireFixed32`, etc.); `Buffer{buf, idx, deterministic}`; `SetDeterministic` controls stable ordering for serialization.
- **Dependencies:** `protowire` for low-level field primitives, `prototext` for `DebugPrint`, `protoimpl` for unknown-field wrapper, package-local `marshalAppend` / `UnmarshalMerge`.
- **Integration role:** Compatibility layer for older call sites expecting incremental encode/decode methods (`Encode*`, `Decode*`, `DecodeGroup`, `EncodeMessage`).
- **Risks:** `Decode*` state depends on `idx` correctness; `DecodeRawBytes(false)` aliases underlying buffer; deterministic output is explicitly non-canonical across languages/builds; `consumeGroup` can fail on malformed wire data/reserved wire type.
- **Study notes:** This file is mostly an adapter; real wire correctness and perf behavior come from `google.golang.org/protobuf/*`.

## `defaults.go`
- **Purpose:** Recursively populates unset scalar fields with schema defaults (`SetDefaults`).
- **Important symbols/config:** `SetDefaults`, internal `setDefaults`; skips defaults inside oneofs; copies default `bytes` to avoid aliasing shared backing data.
- **Dependencies:** `protoreflect` descriptors, `MessageReflect`.
- **Integration role:** Post-unmarshal or initialization normalization for legacy code expecting explicit default presence.
- **Risks:** Mutates messages in place; does not set oneof defaults by design; recursion traverses populated nested messages/lists/maps only.
- **Study notes:** Useful for proto2 semantics compatibility; proto3 users often should not rely on explicit default setting.

## `deprecated.go`
- **Purpose:** Holds deprecated v1-era APIs, sentinel errors, and compatibility stubs.
- **Important symbols/config:** `ErrNil`, `ErrTooLarge`, `ErrInternalBadWireType` (documented “no longer returned”); unimplemented MessageSet helpers; `InternalMessageInfo` bridge methods.
- **Dependencies:** `encoding/json`, v2 `proto` package for marshal/merge/size/unmarshal delegation.
- **Integration role:** Prevents breakage for old generated/runtime code still referencing removed APIs.
- **Risks:** Several functions always return “not implemented”; typoed comments (“intenal-use”) indicate historical carryover; callers may assume behavior that no longer exists.
- **Study notes:** Treat as compatibility surface only; avoid adding new usage.

## `discard.go`
- **Purpose:** Removes unknown fields recursively from a message graph.
- **Important symbols/config:** `DiscardUnknown`, internal `discardUnknown`; traverses singular/list/map message fields then clears `m.GetUnknown()`.
- **Dependencies:** `protoreflect`, `MessageReflect`.
- **Integration role:** Opt-out of unknown-field preservation after unmarshal for stricter canonicalization or memory trimming.
- **Risks:** Destructive operation; drops forward-compatibility data that might be needed when re-marshaling for newer peers.
- **Study notes:** Call only when unknown retention is explicitly undesired.

## `extensions.go`
- **Purpose:** Legacy extension-field management (presence, get/set/clear, descriptor enumeration) for proto2.
- **Important symbols/config:** `ExtensionDesc` alias, `ErrMissingExtension`, `HasExtension`, `GetExtension`, `SetExtension`, `ExtensionDescs`, `clearUnknown`, `isValidExtension`.
- **Dependencies:** `protowire` parsing for unknown fields, `protoregistry` global type lookup, `protoreflect`, `protoimpl/protoiface`.
- **Integration role:** Bridges typed extension APIs with both populated fields and raw unknown-wire storage.
- **Risks:** Heavy reliance on global registries and reflection; type-mismatch and invalid-extension errors common; `SetRawExtension` can panic on mismatched field numbers; partial unknown/known dual-state can be subtle.
- **Study notes:** Extension handling is one of the highest-complexity compatibility areas; prefer v2 extension APIs in new code.

## `properties.go`
- **Purpose:** Builds deprecated metadata objects (`StructProperties`, `Properties`, `OneofProperties`) from legacy generated struct tags.
- **Important symbols/config:** Tag parser (`Parse`), constructor (`Init`), global `propertiesCache`, `GetProperties`/`newProperties`, oneof wrapper discovery via `XXX_Oneof*` and `MessageInfo`.
- **Dependencies:** `reflect`, `sync.Map`, `protoreflect`, `protoimpl`.
- **Integration role:** Supports old open-struct API introspection patterns and reflection-like behavior pre-v2.
- **Risks:** Panics if type is not expected generated form; relies on historical tag/ABI conventions (`XXX_` fields, wrapper methods); deprecated semantics may diverge from modern codegen.
- **Study notes:** This is migration baggage; avoid for new reflection logic.

## `proto.go`
- **Purpose:** Core package facade defining legacy `Message` type alias and v1↔v2 conversion helpers.
- **Important symbols/config:** `Message`, `MessageV1`, `MessageV2`, `MessageReflect`, `Clone`, `Merge`, `Equal`, `RequiredNotSetError`, `ProtoPackageIsVersion*` constants.
- **Dependencies:** v2 `proto`, `protoreflect`, `protoiface`, `protoimpl`.
- **Integration role:** Main compatibility entrypoint keeping old import path functional while delegating behavior to v2 runtime.
- **Risks:** Deprecated package; `Message` interface is intentionally weak; required-field errors are wrapped, so error-type handling matters.
- **Study notes:** Understand this as a shim boundary: most real semantics live in v2.

## `registry.go`
- **Purpose:** Legacy registration/lookup APIs for files, enums, messages, and extensions, plus local caches.
- **Important symbols/config:** `RegisterFile`/`FileDescriptor`, `RegisterEnum`/`EnumValueMap`, `RegisterType`/`MessageType`, `RegisterExtension`, `RegisteredExtensions`; multiple `sync.Map` caches.
- **Dependencies:** `gzip` decompression, `protodesc`, global `protoregistry`, `protoimpl`.
- **Integration role:** Keeps generated v1 registration hooks operational and lazily reconciles with v2 global registries.
- **Risks:** Several paths panic on duplicates/invalid input; cache staleness logic depends on registry counts; deprecated `ioutil.ReadAll`; map-entry pseudo-message type synthesis may be surprising.
- **Study notes:** Registration side effects are global-process state; tests can interfere if not isolated.

## `text_decode.go`
- **Purpose:** Parses protobuf text format into messages; currently uses custom parser path (`wrapTextUnmarshalV2 = false`).
- **Important symbols/config:** `ParseError`, `UnmarshalText`, `textParser` tokenizer/parser, Any/extension handling (`unmarshalExtensionOrAny`), C-style string unescape.
- **Dependencies:** `prototext` (optional path), v2 `proto`, `protoreflect`, `protoregistry`, `encoding.TextUnmarshaler`.
- **Integration role:** Backward-compatible text parsing semantics (including legacy quirks) for older callers/tools.
- **Risks:** Custom parser complexity; line/offset behavior is legacy; permissive/quirky numeric parsing (including C++ compatibility hex-two’s-complement handling); no UTF-8 validation for raw bytes/string fields beyond token decode rules.
- **Study notes:** Dual-path flag suggests maintainers can switch to v2 parser semantics; behavior differences should be tested if toggled.

## `text_encode.go`
- **Purpose:** Serializes messages to protobuf text format (pretty or compact), with optional Any expansion.
- **Important symbols/config:** `TextMarshaler{Compact, ExpandAny}`, `wrapTextMarshalV2 = false`, `textWriter`, unknown-field rendering, extension rendering sorted by field number.
- **Dependencies:** `prototext` (optional path), `protowire` (unknown fields), v2 `proto`, `protoreflect`, `protoregistry`.
- **Integration role:** Legacy text output compatibility with deterministic map-key sorting and historical formatting choices.
- **Risks:** Unknown fields emitted in custom format may not round-trip with all parsers; Any expansion depends on type registry and valid payload; string writing intentionally does not validate UTF-8.
- **Study notes:** Compare output against v2 `prototext` if migrating tooling; formatting differences are expected.

## `wire.go`
- **Purpose:** Wire binary marshal/unmarshal/size entrypoints for the legacy package.
- **Important symbols/config:** `Size`, `Marshal`, `marshalAppend`, `Unmarshal`, `UnmarshalMerge`, `zeroBytes`.
- **Dependencies:** v2 `proto` marshal/unmarshal options, `protoiface.UnmarshalInput`, `checkRequiredNotSet`.
- **Integration role:** Thin compatibility wrappers that enforce legacy behaviors (e.g., `AllowPartial: true`, merge semantics, required-field post-checks).
- **Risks:** `marshalAppend` returns `ErrNil` for nil/invalid messages via subtle path; required-field errors surface after decode/encode; behavior may differ from callers expecting strict non-partial unmarshaling.
- **Study notes:** Most encoding logic is in v2 runtime; this file mainly fixes compatibility policy knobs.

## `wrappers.go`
- **Purpose:** Convenience constructors returning pointers to scalar values (`Bool`, `Int32`, `String`, etc.).
- **Important symbols/config:** Simple `func T(v T) *T`; `Int(int)` deprecated in favor of `Int32`.
- **Dependencies:** None beyond language primitives.
- **Integration role:** Supports legacy generated-code/user patterns for setting optional scalar pointers.
- **Risks:** Minimal; only potential confusion is `Int` narrowing to `int32`.
- **Study notes:** Still common in old codebases; modern APIs may use direct field assignment/builders instead.

