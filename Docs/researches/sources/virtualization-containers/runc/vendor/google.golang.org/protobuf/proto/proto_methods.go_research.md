# Research: sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/proto/proto_methods.go

Source group: `group-037195-d16a9f0a393b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/proto/checkinit.go`
- **Purpose:** Validates proto2 required-field presence (`CheckInitialized`) before/after wire operations when partial messages are disallowed.
- **Key symbols/config:** `CheckInitialized`, internal `checkInitialized`, recursive `checkInitializedSlow`; fast-path via `protoMethods(...).CheckInitialized`.
- **Dependencies:** `protoreflect` descriptors/field iteration, `protoiface` method hooks, internal `errors.RequiredNotSet`.
- **Integration role:** Called by marshal/unmarshal flows to enforce required-field semantics when `AllowPartial` is false.
- **Risks/study notes:** Recursive traversal can be deep on nested/list/map message trees; behavior differs based on fast-path availability and may hide perf differences between generated/runtime implementations.

## `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/proto/decode.go`
- **Purpose:** Core wire-format decoding entrypoints and control plane (`Unmarshal`, `UnmarshalOptions`, slow-path message/list/map/singular decoding).
- **Key symbols/config:** `UnmarshalOptions` fields (`Merge`, `AllowPartial`, `DiscardUnknown`, `Resolver`, `RecursionLimit`, `NoLazyDecoding`); `unmarshal` central funnel; `errUnknown/errDecode/errRecursionDepth`.
- **Dependencies:** `protowire` parsers, `protoregistry` extension resolution, `messageset`, `protoiface` fast-path methods.
- **Integration role:** Main ingest path for protobuf bytes into message instances across vendored consumers (e.g., runc’s dependencies using protobuf APIs).
- **Risks/study notes:**  
  - Unknown-field retention toggled by `DiscardUnknown`.  
  - Extension resolution failures become hard errors except `NotFound`.  
  - Recursion limit is defensive against malicious nesting; ensure callers do not set it too low for legitimate payloads.  
  - `Merge=false` resets destination first, which can surprise incremental update code.

## `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/proto/decode_gen.go`
- **Purpose:** Generated per-kind decode logic for scalars and repeated fields, including packed/unpacked handling.
- **Key symbols/config:** `unmarshalScalar`, `unmarshalList`, `emptyBuf`; UTF-8 enforcement for strings via `strs.EnforceUTF8`.
- **Dependencies:** `protowire` low-level readers, `protoreflect` value constructors, internal UTF-8/error helpers.
- **Integration role:** Performance-critical backend invoked by `decode.go` for typed value decoding.
- **Risks/study notes:**  
  - `MessageKind` returns aliased bytes for deferred submessage decode paths; caller correctness depends on later handling.  
  - Bytes fields are copied to avoid aliasing; important for mutability safety.  
  - Any kind/wire-type mismatch maps to `errUnknown`, feeding unknown-field handling logic.

## `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/proto/doc.go`
- **Purpose:** Package-level API documentation and conceptual map.
- **Key symbols/config:** Documents major APIs (`Marshal`, `Unmarshal`, `Clone`, `Merge`, `Equal`, `Reset`, `CheckInitialized`, extensions, scalar pointer helpers).
- **Dependencies:** References related packages (`protojson`, `prototext`, `protoreflect`, `protocmp`, `dynamicpb`).
- **Integration role:** Defines intended contract and usage patterns for all files in this `proto` package.
- **Risks/study notes:** Not executable, but useful as canonical behavior baseline when auditing implementation choices.

## `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/proto/encode.go`
- **Purpose:** Core wire-format encoding entrypoints/options and slow-path field/list/map serialization.
- **Key symbols/config:** `MarshalOptions` (`AllowPartial`, `Deterministic`, `UseCachedSize`), `marshal` central funnel, `growcap`, speculative length helpers.
- **Dependencies:** `protowire`, `order` (field/map ordering), `messageset`, `protoiface` fast-path, internal size-mismatch errors.
- **Integration role:** Main serializer for outbound protobuf bytes; paired with `size.go` and required-field checks.
- **Risks/study notes:**  
  - `UseCachedSize` has strict invariants; misuse can corrupt output or panic.  
  - Deterministic mode is stable within binary execution contract but not canonical across languages/build evolution.  
  - Size mismatch wrapping indicates potential generated/runtime inconsistency.

## `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/proto/encode_gen.go`
- **Purpose:** Generated per-kind marshal logic and kind→wire-type mapping.
- **Key symbols/config:** `wireTypes` map, `marshalSingular`.
- **Dependencies:** `protowire`, `protoreflect`, UTF-8 validation helpers.
- **Integration role:** Hot-path scalar/message/group encoding used by `encode.go` list/map/field routines.
- **Risks/study notes:** UTF-8 enforcement can fail serialization for invalid strings; group handling appends explicit end-group tag and relies on correct field number.

## `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/proto/equal.go`
- **Purpose:** Semantic message equality including extensions/unknown fields and NaN-equal float behavior.
- **Key symbols/config:** `Equal(x,y Message)` with pointer identity short-circuit and optional fast-path `protoiface.Equal`.
- **Dependencies:** `reflect`, `protoreflect` value equality, `protoiface`.
- **Integration role:** Shared comparison primitive for tests/logic expecting protobuf-semantic equality.
- **Risks/study notes:** Invalid vs valid message distinction matters (nil pointers vs zero-value structs); deterministic-marshal equivalence guarantee is one-way (`same bytes => Equal true`).

## `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/proto/extension.go`
- **Purpose:** Public extension-field CRUD and iteration helpers.
- **Key symbols/config:** `HasExtension`, `ClearExtension`, `GetExtension`, `SetExtension`, `RangeExtensions`.
- **Dependencies:** `protoreflect.ExtensionType` conversion APIs (`TypeDescriptor`, `ValueOf`, `InterfaceOf`).
- **Integration role:** Compatibility layer for proto2 extension workflows used by generated code and legacy patterns.
- **Risks/study notes:**  
  - Several functions panic on descriptor/type mismatch or invalid message.  
  - `SetExtension` treats invalid list/map/message values as clear; subtle behavior to remember during migrations.  
  - Nil message in `GetExtension` returns extension default, not error.

## `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/proto/merge.go`
- **Purpose:** Deep merge and clone semantics over reflective message graph.
- **Key symbols/config:** `Merge`, `Clone`, generic `CloneOf`, `mergeOptions.mergeMessage/list/map`, `cloneBytes`.
- **Dependencies:** `protoreflect`, optional `protoiface.Merge` fast-path.
- **Integration role:** Used for semantic merge behavior matching unmarshal-with-merge; foundational utility for copy/update flows.
- **Risks/study notes:**  
  - Panics on descriptor mismatch or merge into invalid destination.  
  - List merge appends; map merge replaces by key; unknown fields append.  
  - Bytes are explicitly copied to avoid aliasing.

## `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/proto/messageset.go`
- **Purpose:** Specialized size/marshal/unmarshal support for legacy `message_set_wire_format`.
- **Key symbols/config:** `sizeMessageSet`, `marshalMessageSet`, `unmarshalMessageSet`, field helper functions.
- **Dependencies:** internal `messageset` package, `protowire`, `flags.ProtoLegacy`, `protoregistry` extension lookup.
- **Integration role:** Conditional legacy path activated when descriptor is message-set type.
- **Risks/study notes:** Disabled unless `ProtoLegacy` flag permits; unresolved extensions are preserved as unknown fields; legacy format handling increases compatibility complexity.

## `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/proto/proto.go`
- **Purpose:** Core type alias and package-wide error sentinel exposure.
- **Key symbols/config:** `type Message = protoreflect.ProtoMessage`, `var Error`, `MessageName`.
- **Dependencies:** internal protobuf error type, `protoreflect`.
- **Integration role:** Defines top-level API identity used across all other package files.
- **Risks/study notes:** `MessageName(nil)` returns empty string; `Error` intended for `errors.Is` matching across protobuf module errors.

## `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/proto/proto_methods.go`
- **Purpose:** Build-tag-specific fast-path enablement (`!protoreflect` build).
- **Key symbols/config:** `hasProtoMethods = true`, `protoMethods` returning `m.ProtoMethods()`.
- **Dependencies:** `protoreflect`, `protoiface.Methods`.
- **Integration role:** Switches package behavior to use generated/runtime optimized method tables.
- **Risks/study notes:** Behavior/performance changes by build tag; impacts reset/marshal/unmarshal/equal/checkinit fast-path usage.

## `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/proto/proto_reflect.go`
- **Purpose:** Build-tag variant disabling fast-path methods (`protoreflect` build).
- **Key symbols/config:** `hasProtoMethods = false`, `protoMethods` always `nil`.
- **Dependencies:** same type imports as counterpart.
- **Integration role:** Forces reflective slow-path implementations for debugging/compat builds.
- **Risks/study notes:** Significant performance impact possible; useful for behavior isolation when investigating method-table bugs.

## `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/proto/reset.go`
- **Purpose:** Clears all known/extension/unknown state from a message.
- **Key symbols/config:** `Reset`, internal `resetMessage`.
- **Dependencies:** `protoreflect`; optional direct `Reset()` method call when `hasProtoMethods`.
- **Integration role:** Used by unmarshal default (non-merge) and public API.
- **Risks/study notes:** Panics on invalid message in reflective path; extension clearing done by ranging populated fields, not descriptor extension registry scan.

## `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/proto/size.go`
- **Purpose:** Computes encoded wire size via fast-path or reflective slow-path.
- **Key symbols/config:** `Size`, `MarshalOptions.Size`, internal `size`, `sizeMessageSlow`, `sizeField/list/map`.
- **Dependencies:** `protowire`, `messageset`, `protoreflect`, `protoiface`.
- **Integration role:** Supports preallocation and `UseCachedSize`-related optimization in marshal flow.
- **Risks/study notes:** For lazy-decoded/non-minimal wire-format messages, reported size may exceed eventual marshaled bytes (documented caveat).

## `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/proto/size_gen.go`
- **Purpose:** Generated per-kind sizing logic for singular values.
- **Key symbols/config:** `sizeSingular`.
- **Dependencies:** `protowire` size helpers, `protoreflect.Kind`.
- **Integration role:** Arithmetic backend for list/map/field size calculations.
- **Risks/study notes:** Message/group sizes recurse into `o.size`; correctness is tightly coupled with marshal kind encoding rules.

## `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/proto/wrapperopaque.go`
- **Purpose:** Generic helpers for Opaque API presence/nil semantics and migration ergonomics.
- **Key symbols/config:** `ValueOrNil`, generic `ValueOrDefault`, `ValueOrDefaultBytes`.
- **Dependencies:** Go generics constraints (`Message` + pointer type parameter).
- **Integration role:** Convenience API for builder patterns and oneof/message presence translation from older APIs.
- **Risks/study notes:** `ValueOrDefault` intentionally creates empty message when nil, which changes “unset vs set-empty” behavior in caller-visible presence semantics if misapplied.

## `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/proto/wrappers.go`
- **Purpose:** Small scalar-pointer constructors for optional proto2-style fields.
- **Key symbols/config:** `Bool`, `Int32`, `Int64`, `Float32`, `Float64`, `Uint32`, `Uint64`, `String`.
- **Dependencies:** None beyond language primitives.
- **Integration role:** Developer ergonomics for constructing pointer-valued optional fields in generated structs.
- **Risks/study notes:** Simple helpers, but still relevant in mixed proto2/proto3 code where pointer presence semantics matter.

