# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/proto/wrapperopaque.go

Source group: `group-037771-a55c1f2710ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/proto/checkinit.go`
- **Purpose:** Validates that all `required` proto2 fields are populated (`CheckInitialized`).
- **Key symbols/config:** `CheckInitialized(Message)`, internal `checkInitialized(protoreflect.Message)`, `checkInitializedSlow`; fast path via `protoMethods(...).CheckInitialized`.
- **Dependencies:** `protoreflect` descriptors/field traversal, `protoiface` method hooks, internal `errors.RequiredNotSet`.
- **Integration role:** Called after marshal/unmarshal when `AllowPartial=false` to enforce required-field semantics.
- **Risks:** Deep recursive traversal of nested message/list/map fields can be expensive on large graphs; behavior depends on schema `RequiredNumbers()`.
- **Study notes:** Note nil top-level `Message` is treated as empty and valid.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/proto/decode.go`
- **Purpose:** Core wire-format decode pipeline and `UnmarshalOptions`.
- **Key symbols/config:** `UnmarshalOptions` (`Merge`, `AllowPartial`, `DiscardUnknown`, `Resolver`, `RecursionLimit`, `NoLazyDecoding`), `unmarshal`, `unmarshalMessageSlow`, `unmarshalMap`, `errUnknown/errDecode/errRecursionDepth`.
- **Dependencies:** `protowire` parsing, `protoregistry.GlobalTypes` for extension resolution, `messageset` handling, `protoiface` fast-path methods.
- **Integration role:** Main entry point for decoding into mutable messages; routes to optimized generated/runtime methods when available.
- **Risks:** Wrong recursion limit can reject valid deep inputs; unknown-field retention can increase memory; extension lookup failures surface as decode errors.
- **Study notes:** Non-merge mode resets destination first; required-field check is deferred unless `AllowPartial=true`.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/proto/decode_gen.go`
- **Purpose:** Generated scalar/list decode implementations by `protoreflect.Kind`.
- **Key symbols/config:** `unmarshalScalar`, `unmarshalList`, `emptyBuf`; packed repeated handling for numeric/fixed types.
- **Dependencies:** `protowire` consume APIs, UTF-8 policy via `internal/strs.EnforceUTF8`, `internal/errors.InvalidUTF8`.
- **Integration role:** Used by slow decode path in `decode.go` for field-level value parsing.
- **Risks:** Message scalar decode returns aliased `[]byte` (not deep-copied) until parsed into submessage; strict wire-type checks return `errUnknown`.
- **Study notes:** `bytes` fields are copied to non-nil slices (`append(emptyBuf[:], v...)`), unlike message payload bytes.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/proto/doc.go`
- **Purpose:** Package-level API documentation for `proto`.
- **Key symbols/config:** Documents marshal/unmarshal/size/merge/equal/reset/extensions/wrapper helpers.
- **Dependencies:** References related packages (`protojson`, `prototext`, `protoreflect`, `dynamicpb`, `protocmp`).
- **Integration role:** Canonical high-level contract for users of this package.
- **Risks:** None in runtime; documentation drift risk only.
- **Study notes:** Explicitly frames proto2-only concepts (`required`, extensions, optional scalar pointers).

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/proto/encode.go`
- **Purpose:** Core wire-format encoding pipeline and `MarshalOptions`.
- **Key symbols/config:** `MarshalOptions` (`AllowPartial`, `Deterministic`, `UseCachedSize`), `marshal`, `marshalMessageSlow`, `marshalList`, `marshalMap`, speculative length helpers.
- **Dependencies:** `protowire`, field/key ordering from internal `order`, message-set support, `protoiface` fast-path marshal/size hooks.
- **Integration role:** Primary serialization entry; supports deterministic output and optional cached-size optimization.
- **Risks:** `UseCachedSize` has strict invariants (stale cache can corrupt output/panic); deterministic mode is stable-in-binary, not canonical across languages/builds.
- **Study notes:** Slow path appends unknown fields verbatim; deterministic map ordering uses `GenericKeyOrder`.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/proto/encode_gen.go`
- **Purpose:** Generated singular-value encode logic and kind→wire-type mapping.
- **Key symbols/config:** `wireTypes` map, `marshalSingular`.
- **Dependencies:** `protowire` append APIs, UTF-8 validation (`strs.EnforceUTF8` + `utf8.ValidString`).
- **Integration role:** Called by generic marshal flow for scalar/message/group fields.
- **Risks:** Invalid UTF-8 in constrained string fields hard-fails marshal.
- **Study notes:** Group encoding appends explicit `EndGroup` tag after nested message bytes.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/proto/equal.go`
- **Purpose:** Semantic equality for protobuf messages.
- **Key symbols/config:** `Equal(x,y Message)`; pointer identity short-circuit; invalid-vs-valid distinction.
- **Dependencies:** `protoreflect.Value.Equal`, optional `protoiface` fast-path `Equal`.
- **Integration role:** Canonical equality check used by callers/tests needing protobuf semantics (NaN==NaN, bytes nil/empty equivalence).
- **Risks:** Without fast path, deep reflect comparison cost on large messages.
- **Study notes:** Deterministic-marshal-equal bytes imply `Equal=true` per contract.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/proto/extension.go`
- **Purpose:** Extension-field accessor APIs.
- **Key symbols/config:** `HasExtension`, `ClearExtension`, `GetExtension`, `SetExtension`, `RangeExtensions`.
- **Dependencies:** `protoreflect.ExtensionType` and descriptor/value conversion APIs.
- **Integration role:** Bridges typed Go values and reflective extension storage for proto2 extension usage.
- **Risks:** Several functions panic on invalid/mismatched extension/message; callers must enforce descriptor compatibility.
- **Study notes:** `SetExtension` treats invalid list/map/message values as clear operation.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/proto/merge.go`
- **Purpose:** Deep merge and clone operations for messages.
- **Key symbols/config:** `Merge`, `Clone`, `CloneOf`, internal `mergeOptions` with `mergeMessage/list/map`, `cloneBytes`.
- **Dependencies:** `protoreflect` traversal/mutation, `protoiface.Merge` fast path.
- **Integration role:** Implements semantic equivalent of unmarshaling `src` into `dst` with merge mode.
- **Risks:** Panics on descriptor mismatch or invalid destination; map merge replaces entries (not recursive merge into existing scalar entries).
- **Study notes:** Bytes are defensively copied; unknown fields are appended, not deduplicated.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/proto/messageset.go`
- **Purpose:** Legacy `message_set_wire_format` size/marshal/unmarshal support.
- **Key symbols/config:** `sizeMessageSet`, `marshalMessageSet`, `unmarshalMessageSet`, per-field helpers; gated by `flags.ProtoLegacy`.
- **Dependencies:** internal `messageset` codec, `protoregistry` extension resolution, `protowire`.
- **Integration role:** Special-case path selected when descriptor indicates MessageSet.
- **Risks:** Disabled when `ProtoLegacy` false; extension resolution failures can downgrade to unknown or hard error depending case.
- **Study notes:** Marshal validates computed vs measured nested message size for consistency.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/proto/proto.go`
- **Purpose:** Core package types/constants: `Message` alias, module-wide error sentinel, `MessageName`.
- **Key symbols/config:** `type Message = protoreflect.ProtoMessage`, `var Error`, `MessageName`.
- **Dependencies:** internal protobuf error sentinel and `protoreflect.FullName`.
- **Integration role:** Public API foundation used throughout package signatures.
- **Risks:** None significant; `MessageName(nil)` safely returns empty name.
- **Study notes:** `Error` enables `errors.Is(err, proto.Error)` checks across module errors.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/proto/proto_methods.go`
- **Purpose:** Build-tagged fast-path enablement (`!protoreflect`).
- **Key symbols/config:** `hasProtoMethods=true`, `protoMethods(m)=m.ProtoMethods()`.
- **Dependencies:** `protoiface.Methods` on reflective message implementation.
- **Integration role:** Enables optimized marshal/unmarshal/size/equal/merge/checkinit hooks.
- **Risks:** Behavior/perf changes by build tag.
- **Study notes:** This file and `proto_reflect.go` are mutually exclusive at build time.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/proto/proto_reflect.go`
- **Purpose:** Build-tagged fast-path disablement (`protoreflect`).
- **Key symbols/config:** `hasProtoMethods=false`, `protoMethods(...)` returns `nil`.
- **Dependencies:** minimal; intentionally bypasses `protoiface.Methods`.
- **Integration role:** Forces generic reflective implementations for debugging/compat/perf experiments.
- **Risks:** Potential performance regressions due to no fast paths.
- **Study notes:** Useful to isolate correctness independent of generated/runtime optimizations.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/proto/reset.go`
- **Purpose:** Clears message content to zero state.
- **Key symbols/config:** `Reset(m Message)`, `resetMessage`.
- **Dependencies:** optional concrete `Reset()` method (when fast methods enabled), otherwise `protoreflect` field iteration/clear.
- **Integration role:** Used by unmarshal when not merging, and by callers for object reuse.
- **Risks:** Panics on invalid message in reflective path.
- **Study notes:** Clears known fields, extensions (via `Range`), and unknown bytes; aims for no observable shared prior state.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/proto/size.go`
- **Purpose:** Computes encoded byte size without full marshal.
- **Key symbols/config:** `Size`, `MarshalOptions.Size`, internal `size`, `sizeMessageSlow`, `sizeField/list/map`.
- **Dependencies:** `protowire` size helpers, `messageset` support, `protoiface` size/marshal hooks.
- **Integration role:** Preallocation and fast-path support for marshaling.
- **Risks:** For lazy-decoded/non-minimal inputs, size can exceed eventual marshal output (documented behavior).
- **Study notes:** Falls back to marshal-then-len when only marshal fast-path exists.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/proto/size_gen.go`
- **Purpose:** Generated per-kind scalar size calculations.
- **Key symbols/config:** `sizeSingular(num, kind, v)`.
- **Dependencies:** `protowire.Size*` helpers and recursive `o.size` for embedded messages/groups.
- **Integration role:** Used by `sizeField/list` in slow size path.
- **Risks:** None obvious; correctness tied to wire-format invariants.
- **Study notes:** Groups include both start/end tags via `protowire.SizeGroup`.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/proto/wrapperopaque.go`
- **Purpose:** Generic helpers for Opaque API/builders and oneof/message nilness handling.
- **Key symbols/config:** `ValueOrNil`, `ValueOrDefault`, `ValueOrDefaultBytes`.
- **Dependencies:** Go generics + `proto.Message` constraints.
- **Integration role:** Migration ergonomics from Open Struct API semantics to Opaque API builders.
- **Risks:** Subtle presence semantics if callers misuse `has`/getter coupling.
- **Study notes:** `ValueOrDefault` ensures “set oneof with empty message” remains representable.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/proto/wrappers.go`
- **Purpose:** Simple pointer constructors for optional scalar fields.
- **Key symbols/config:** `Bool`, `Int32`, `Int64`, `Float32`, `Float64`, `Uint32`, `Uint64`, `String`.
- **Dependencies:** none beyond language primitives.
- **Integration role:** Convenience API for proto2 optional scalar assignment in generated structs/builders.
- **Risks:** Minimal; allocates new variable each call.
- **Study notes:** Superseded in some flows by generic helpers in `wrapperopaque.go` for broader field types.

