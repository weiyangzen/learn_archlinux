# Research: sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/proto/proto_methods.go

Source group: `group-028242-6f307e0a33b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/proto/checkinit.go`
- **Purpose:** Validates proto2 required-field initialization before returning from marshal/unmarshal paths.
- **Important symbols/config:** `CheckInitialized`, internal `checkInitialized`, recursive `checkInitializedSlow`; required numbers read via `md.RequiredNumbers()`.
- **Dependencies:** `protoreflect` descriptors/messages, `protoiface` fast-path `CheckInitialized`, internal `errors.RequiredNotSet`.
- **Integration role:** Final safety gate used when `AllowPartial` is false (called from decode/encode flows).
- **Risks:** Deep recursion on nested messages; correctness depends on accurate reflection metadata and `Has` semantics for required fields.
- **Study notes:** Fast-path method dispatch is preferred; slow path iterates required fields then recursively traverses list/map/message values.

### FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/proto/decode.go`
- **Purpose:** Core wire-format unmarshaling entrypoints and option handling.
- **Important symbols/config:** `UnmarshalOptions` (`Merge`, `AllowPartial`, `DiscardUnknown`, `Resolver`, `RecursionLimit`, `NoLazyDecoding`), central `unmarshal`, fallback `unmarshalMessageSlow`, errors `errUnknown`, `errDecode`, `errRecursionDepth`.
- **Dependencies:** `protowire` parsing, `protoregistry.GlobalTypes`, `messageset`, `genid` map entry tags, `protoiface` fast unmarshal hooks.
- **Integration role:** Main decode orchestrator; chooses fast generated methods or reflective slow path; enforces initialization checks when required.
- **Risks:** Recursion-limit exhaustion, extension-resolution failures, unknown-field retention growth, malformed wire data handling.
- **Study notes:** `Merge=false` triggers `Reset`; function force-sets internal `Merge=true`/`AllowPartial=true` then applies post-check for required fields.

### FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/proto/decode_gen.go`
- **Purpose:** Generated scalar/list decode implementations by `protoreflect.Kind`.
- **Important symbols/config:** `unmarshalScalar`, `unmarshalList`, `emptyBuf`; packed repeated decoding via `BytesType`; UTF-8 validation via `strs.EnforceUTF8`.
- **Dependencies:** `protowire` consume helpers, `math` zigzag/float conversions, `utf8`, internal `errors.InvalidUTF8`.
- **Integration role:** Performance-critical typed decode primitives called from `decode.go`.
- **Risks:** Any mismatch between wire type and field kind returns internal `errUnknown`; packed/unpacked handling complexity; alias/copy behavior differs (`bytes` copied, message payload as aliased `[]byte` before recursive decode).
- **Study notes:** Generated file, so behavior changes should come from generator/templates, not manual edits.

### FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/proto/doc.go`
- **Purpose:** Package-level API documentation and capability map.
- **Important symbols/config:** Documents major APIs: marshal/unmarshal, clone/merge/equal/reset/checkinit, extension accessors, optional scalar helpers.
- **Dependencies:** References sibling packages (`protojson`, `prototext`, `protoreflect`, `protocmp`, `dynamicpb`).
- **Integration role:** Canonical high-level contract for this package’s public behavior.
- **Risks:** Documentation drift versus implementation behavior.
- **Study notes:** Good orientation point for expected semantics before reading internals.

### FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/proto/encode.go`
- **Purpose:** Core wire-format marshaling entrypoints and option handling.
- **Important symbols/config:** `MarshalOptions` (`AllowPartial`, `Deterministic`, `UseCachedSize`), central `marshal`, `growcap`, speculative length helpers.
- **Dependencies:** `protowire`, `messageset`, `order` (field/map ordering), `protoiface` fast marshal/size, internal size-mismatch errors.
- **Integration role:** Main encode orchestrator; invokes fast-path methods when available, otherwise reflective slow path and unknown field append.
- **Risks:** `UseCachedSize` invariant violations can cause undefined behavior; deterministic output not cross-language canonical; size mismatch handling indicates potential impl bugs.
- **Study notes:** `AllowPartial` is forced true internally and required-field check is applied afterward unless caller allowed partial.

### FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/proto/encode_gen.go`
- **Purpose:** Generated scalar encode implementations and kind→wire-type table.
- **Important symbols/config:** `wireTypes` map, `marshalSingular`; UTF-8 enforcement for strings; explicit end-group tag for groups.
- **Dependencies:** `protowire` append helpers, `math` float bits, `utf8`, internal `strs`/`errors`.
- **Integration role:** Low-level typed encoding used by `encode.go` field/list/map encoders.
- **Risks:** Invalid UTF-8 errors for constrained string fields; wrong kind handling returns hard error.
- **Study notes:** Message encoding uses speculative length prefix then backfill, aligning with `finishSpeculativeLength`.

### FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/proto/equal.go`
- **Purpose:** Semantic message equality comparison.
- **Important symbols/config:** `Equal(x,y Message)` with nil/identity/validity checks; fast-path via `protoiface.Equal` if both methods exist.
- **Dependencies:** `reflect` (pointer identity short-circuit), `protoreflect.Value.Equal`.
- **Integration role:** Public equality primitive for callers/tests where deterministic-byte equivalence implies equality.
- **Risks:** Fast-path availability asymmetry note in comment vs code (current check requires both method tables and both `Equal` funcs).
- **Study notes:** Explicitly treats NaN==NaN and empty bytes equal regardless of nilness via protobuf semantics.

### FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/proto/extension.go`
- **Purpose:** Public extension-field access/manipulation helpers.
- **Important symbols/config:** `HasExtension`, `ClearExtension`, `GetExtension`, `SetExtension`, `RangeExtensions`.
- **Dependencies:** `protoreflect.ExtensionType` + descriptor/value conversion APIs.
- **Integration role:** Encapsulates extension operations so callers avoid direct reflective plumbing.
- **Risks:** Several functions can panic on invalid message/type mismatch (as documented); nil-handling differs by function (`Has`/`Range` safe, `Clear`/`Set` not guarded).
- **Study notes:** `SetExtension` treats invalid list/map/message values as clear operation, which is a subtle semantic edge case.

### FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/proto/merge.go`
- **Purpose:** Merge/clone semantics for protobuf messages.
- **Important symbols/config:** `Merge`, `Clone`, generic `CloneOf`, internal `mergeOptions` with `mergeMessage/list/map`, `cloneBytes`.
- **Dependencies:** `protoreflect` traversal/mutation, optional fast-path `protoiface.Merge`.
- **Integration role:** Shared semantic operation used directly by callers and conceptually equivalent to unmarshal-with-merge.
- **Risks:** Panics on descriptor mismatch or invalid destination; map merge replaces entries (not deep-merge existing entry in place).
- **Study notes:** Bytes are defensively copied; unknown fields are appended, preserving source unknown payload.

### FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/proto/messageset.go`
- **Purpose:** Legacy MessageSet wire-format size/marshal/unmarshal support.
- **Important symbols/config:** `sizeMessageSet`, `marshalMessageSet`, `unmarshalMessageSet`, `unmarshalMessageSetField`; gated by `flags.ProtoLegacy`.
- **Dependencies:** internal `messageset` package, `protowire`, `order`, `protoregistry` extension resolver.
- **Integration role:** Alternate encoding path triggered when descriptor is MessageSet.
- **Risks:** Disabled when legacy flag off; extension resolution failures; unknown MessageSet items preserved as unknown fields.
- **Study notes:** Marshal validates calculated vs measured embedded message size and errors on mismatch.

### FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/proto/proto.go`
- **Purpose:** Core package type aliases and common error sentinel exposure.
- **Important symbols/config:** `type Message = protoreflect.ProtoMessage`, package-wide `Error`, `MessageName`.
- **Dependencies:** internal `errors.Error` sentinel, `protoreflect.FullName`.
- **Integration role:** Establishes top-level public interface type and shared error matching entrypoint.
- **Risks:** `MessageName` returns empty on nil only; invalid non-nil message behavior depends on descriptor access.
- **Study notes:** Clarifies v1/v2 interop direction via `protoadapt` references.

### FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/proto/proto_methods.go`
- **Purpose:** Build-tag variant enabling fast-path method dispatch (`!protoreflect` build).
- **Important symbols/config:** `hasProtoMethods = true`, `protoMethods(m) = m.ProtoMethods()`.
- **Dependencies:** `protoreflect.Message`, `protoiface.Methods`.
- **Integration role:** Switch point for optimized generated/runtime methods across marshal/unmarshal/size/equal/merge/checkinit paths.
- **Risks:** Behavior/perf depends on build tags; callers relying on fast-path-only semantics would be fragile.
- **Study notes:** Companion to `proto_reflect.go`; only one compiles per build tag set.

### FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/proto/proto_reflect.go`
- **Purpose:** Build-tag variant disabling fast-path methods (`protoreflect` build).
- **Important symbols/config:** `hasProtoMethods = false`, `protoMethods` always `nil`.
- **Dependencies:** same type imports as alternate file.
- **Integration role:** Forces reflective slow paths for portability/debug/profiling scenarios.
- **Risks:** Performance regression relative to fast-path builds.
- **Study notes:** Important when comparing benchmark or behavior differences across build configurations.

### FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/proto/reset.go`
- **Purpose:** Resets message state (known, extension, unknown fields).
- **Important symbols/config:** `Reset`, `resetMessage`; fast direct `Reset()` call when available and `hasProtoMethods`.
- **Dependencies:** `protoreflect` descriptor/field iteration.
- **Integration role:** Used by unmarshal when not merging and as public mutating utility.
- **Risks:** Panics on invalid messages in reflective path; extension clear done by ranging populated fields, so semantics rely on `Range` coverage.
- **Study notes:** Contract emphasizes no observable shared memory with prior state except message object itself.

### FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/proto/size.go`
- **Purpose:** Computes wire-encoding size for messages.
- **Important symbols/config:** `Size`, `MarshalOptions.Size`, internal `size`, `sizeMessageSlow`, field/list/map size helpers.
- **Dependencies:** `protowire` sizing, `messageset`, optional `protoiface.Size`/`Marshal` fast paths.
- **Integration role:** Used by callers and by marshal preallocation/cached-size optimizations.
- **Risks:** For lazy-decoded non-minimal wire format, reported size may exceed eventual marshal output (documented).
- **Study notes:** Fallback to marshal-based size when only Marshal method exists is intentionally less efficient.

### FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/proto/size_gen.go`
- **Purpose:** Generated scalar-kind size calculator.
- **Important symbols/config:** `sizeSingular(num, kind, v)` handling varint/fixed/bytes/message/group sizing.
- **Dependencies:** `protowire` size helpers, `protoreflect.Kind`.
- **Integration role:** Hot path invoked by list/map/message size routines.
- **Risks:** Unknown/invalid kind returns 0, which could hide misuse if upstream kind handling is wrong.
- **Study notes:** Message/group paths recurse through `o.size`, preserving fast-path opportunities.

### FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/proto/wrapperopaque.go`
- **Purpose:** Helper utilities for Opaque API ergonomics and migration patterns.
- **Important symbols/config:** `ValueOrNil`, generic `ValueOrDefault` (message pointer type constraint), `ValueOrDefaultBytes`.
- **Dependencies:** Only package `Message` constraint; no reflection/runtime dependencies.
- **Integration role:** Convenience layer for builder/oneof presence semantics and nil/default translation.
- **Risks:** `ValueOrNil` executes getter only when `has`; callers must ensure getter side effects/expensive ops are acceptable.
- **Study notes:** `ValueOrDefault` is specifically about preserving “set oneof with nil message” intent during Open Struct → Opaque migration.

### FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/proto/wrappers.go`
- **Purpose:** Simple pointer constructors for optional scalar fields (proto2 style).
- **Important symbols/config:** `Bool`, `Int32`, `Int64`, `Float32`, `Float64`, `Uint32`, `Uint64`, `String`.
- **Dependencies:** None beyond language primitives.
- **Integration role:** Public ergonomic helpers used widely in message construction code.
- **Risks:** Minimal; allocation per call is expected behavior.
- **Study notes:** Overlaps conceptually with `wrapperopaque.go` but this file is scalar-focused and pre-generics-era style.

