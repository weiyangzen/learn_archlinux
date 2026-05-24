# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/runtime/protoiface/methods.go

Source group: `group-037776-002a59027f68`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/runtime/protoiface/legacy.go`

- **Purpose**
  - Defines minimal legacy protobuf v1 compatibility interfaces/types used by runtime internals.

- **Important symbols/configuration**
  - `MessageV1` interface: `Reset()`, `String() string`, `ProtoMessage()`.
  - `ExtensionRangeV1`: `Start, End int32` with both bounds inclusive.

- **Dependencies**
  - No imports; pure type definitions.

- **Integration role**
  - Acts as a bridge type layer so code can recognize/handle old generated message shapes and extension ranges.

- **Risks**
  - `ExtensionRangeV1` uses inclusive bounds; off-by-one mistakes are easy if callers assume half-open ranges.
  - Very small interface means behavior beyond those methods must be handled elsewhere.

- **Study notes**
  - This file is compatibility scaffolding, not behavior logic.
  - Useful to pair with callers that inspect legacy messages/extensions.

---

### FILE: `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/runtime/protoiface/methods.go`

- **Purpose**
  - Defines the protobuf runtime fast-path method contract (`Methods`) and all operation input/output/flag types for marshal, unmarshal, merge, init-check, and equality.

- **Important symbols/configuration**
  - `Methods` struct (type alias) with optional function slots:
    - `Size`, `Marshal`, `Unmarshal`, `Merge`, `CheckInitialized`, `Equal`.
  - `SupportFlags`:
    - `SupportMarshalDeterministic`, `SupportUnmarshalDiscardUnknown`.
  - Marshal flags: `MarshalDeterministic`, `MarshalUseCachedSize`.
  - Unmarshal flags: `UnmarshalDiscardUnknown`, `UnmarshalAliasBuffer`, `UnmarshalValidated`, `UnmarshalCheckRequired`, `UnmarshalNoLazyDecoding`.
  - Unmarshal output: `UnmarshalInitialized`.
  - Merge output: `MergeComplete`.
  - Most structs embed `pragma.NoUnkeyedLiterals` to discourage positional literals in internal API usage.
  - `UnmarshalInput.Resolver` requires extension lookup by name and number.

- **Dependencies**
  - `google.golang.org/protobuf/internal/pragma`
  - `google.golang.org/protobuf/reflect/protoreflect`

- **Integration role**
  - Core internal ABI-like contract between protobuf message implementations and higher-level `proto` operations.
  - Enables optimized per-message implementations while preserving shared call signatures/flags.

- **Risks**
  - Optional funcs in `Methods` may be nil; dispatch code must safely fall back.
  - Comments define strict semantic rules (e.g., unmarshal must merge, not reset; marshal must tolerate partial messages); violations can cause subtle data loss/compatibility bugs.
  - `UnmarshalAliasBuffer` introduces aliasing/lifetime hazards if callers mutate or drop backing buffers too early.
  - `MarshalUseCachedSize` correctness depends on cache freshness; stale cache yields wrong encoding behavior.

- **Study notes**
  - This package is explicitly internal-facing (“should only be imported by message implementations”).
  - Understand this file as interface/contract definitions only; actual behavior lives in generated/runtime method implementations and `proto` dispatch code.

