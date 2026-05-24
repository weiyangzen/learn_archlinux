# Research: sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/runtime/protoiface/methods.go

Source group: `group-034514-56efc621b345`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/runtime/protoiface/legacy.go`

### Purpose
Defines compatibility interfaces/types for legacy (v1) protobuf message behavior inside the newer protobuf runtime interface layer.

### Important symbols / configuration
- `type MessageV1 interface { Reset(); String() string; ProtoMessage() }`
  - Canonical old-style Go protobuf message contract.
- `type ExtensionRangeV1 struct { Start, End int32 }`
  - Inclusive extension-number range descriptor.

### Dependencies
- No imports; purely type declarations.

### Integration role
- Acts as an adapter boundary for code paths that still need v1 message semantics while interacting with the v2 runtime/protoiface layer.
- Likely consumed by bridge logic elsewhere in protobuf runtime (not shown in this snippet).

### Risks
- Legacy interface reliance can preserve old behavior constraints and complicate migration to full `protoreflect`-based APIs.
- Inclusive `Start/End` ranges are simple but error-prone if callers assume half-open intervals.

### Study notes
- Keep mental model: this file is compatibility scaffolding, not operation logic.
- Useful when tracing “old generated message type” interoperability issues.

---

## FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/runtime/protoiface/methods.go`

### Purpose
Defines the low-level fast-path method contract (`Methods`) and all input/output flag types used by protobuf message implementations for core operations (size, marshal, unmarshal, merge, init-check, equal).

### Important symbols / configuration
- `type Methods` (type alias to struct):
  - Optional function fields: `Size`, `Marshal`, `Unmarshal`, `Merge`, `CheckInitialized`, `Equal`.
  - `Flags SupportFlags` advertises optional feature support.
  - Contract notes are explicit:
    - custom `Size` implies `Marshal` should exist;
    - custom `Marshal` implies `Size` should exist;
    - marshal/unmarshal must tolerate partial messages.
- `SupportFlags`:
  - `SupportMarshalDeterministic`
  - `SupportUnmarshalDiscardUnknown`
- Marshal path:
  - `MarshalInput{Message, Buf, Flags}`
  - `MarshalInputFlags`: `MarshalDeterministic`, `MarshalUseCachedSize`
- Unmarshal path:
  - `UnmarshalInput{Message, Buf, Flags, Resolver, Depth}`
  - `Resolver` supports extension lookup by name/number.
  - `UnmarshalInputFlags`: `UnmarshalDiscardUnknown`, `UnmarshalAliasBuffer`, `UnmarshalValidated`, `UnmarshalCheckRequired`, `UnmarshalNoLazyDecoding`
  - `UnmarshalOutputFlags`: `UnmarshalInitialized`
- Merge path:
  - `MergeInput{Source, Destination}`
  - `MergeOutputFlags`: `MergeComplete`
- Init/equality:
  - `CheckInitializedInput/Output`
  - `EqualInput{MessageA, MessageB}` + `EqualOutput{Equal bool}`
- Widespread embedding of `pragma.NoUnkeyedLiterals` enforces safer keyed struct literal usage.

### Dependencies
- `google.golang.org/protobuf/internal/pragma`
- `google.golang.org/protobuf/reflect/protoreflect`

### Integration role
- Core ABI-like contract between protobuf runtime and generated/custom message implementations.
- Enables optimized per-message operations while preserving runtime feature negotiation through flags.
- Bridges high-level `proto.MarshalOptions` / `proto.UnmarshalOptions` behavior into compact internal flags.

### Risks
- Function-field optionality can cause silent fallback/perf regressions if methods are absent or flags misreported.
- Flag mismatches (claiming support but not implementing semantics) can produce correctness bugs (determinism, unknown field handling).
- `UnmarshalAliasBuffer` introduces lifetime/immutability hazards if callers mutate input buffers.
- `Depth` handling is critical for recursion safety; bad implementations risk stack/resource issues.
- `MergeComplete` contract requires no partial side effects when unset; violating this causes subtle state corruption.

### Study notes
- Treat this file as protocol contract documentation for implementers.
- When debugging protobuf behavior differences, verify:
  1. advertised `SupportFlags`,
  2. method presence consistency (`Size`/`Marshal` pairing),
  3. exact unmarshal flag handling and output flags.

