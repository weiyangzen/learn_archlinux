# Research: sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/runtime/protoiface/methods.go

Source group: `group-036025-9fc1a6fe583f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/runtime/protoiface/legacy.go`

**Purpose**
- Defines compatibility types for older protobuf message APIs (v1-style contracts) within the v2 runtime interface package.

**Important symbols / configuration**
- `MessageV1` interface:
  - Requires `Reset()`, `String() string`, `ProtoMessage()`.
  - Represents legacy generated message behavior expected by older protobuf tooling.
- `ExtensionRangeV1` struct:
  - Fields: `Start, End int32` (inclusive range).
  - Encodes legacy extension number ranges.

**Dependencies**
- No imports; this file is self-contained type/interface definitions.

**Integration role**
- Serves as a bridge layer so runtime code can refer to legacy message shape and extension range semantics without directly binding to older module internals.

**Risks**
- Legacy interfaces can mask differences between v1 and v2 semantics (e.g., reset/string behavior expectations).
- Inclusive `Start/End` may cause off-by-one mistakes if callers assume half-open ranges.

**Study notes**
- Track where `MessageV1` is adapted to `protoreflect.Message` to understand interop boundaries.
- Verify extension handling code respects inclusive range interpretation consistently.

---

### FILE: `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/runtime/protoiface/methods.go`

**Purpose**
- Declares the protobuf runtime “fast-path” method contract: optional function hooks for size, marshal, unmarshal, merge, initialization checks, and equality.

**Important symbols / configuration**
- `Methods` struct (type alias):
  - Optional function fields: `Size`, `Marshal`, `Unmarshal`, `Merge`, `CheckInitialized`, `Equal`.
  - `Flags SupportFlags` advertises feature support for options behavior.
- `SupportFlags`:
  - `SupportMarshalDeterministic`
  - `SupportUnmarshalDiscardUnknown`
- Marshal-related types/flags:
  - `SizeInput/Output`, `MarshalInput/Output`
  - `MarshalInputFlags`: `MarshalDeterministic`, `MarshalUseCachedSize`
- Unmarshal-related types/flags:
  - `UnmarshalInput/Output`
  - Resolver interface for extension lookup by name/number.
  - `UnmarshalInputFlags`: discard unknown, alias buffer, validated input, check required, no lazy decoding.
  - `UnmarshalOutputFlags`: `UnmarshalInitialized`
- Merge types/flags:
  - `MergeInput/Output`, `MergeComplete`
- Init/equality types:
  - `CheckInitializedInput/Output`
  - `EqualInput/Output` with boolean result.
- `pragma.NoUnkeyedLiterals` embedded throughout:
  - Enforces keyed struct literal usage for forward-compat safety.

**Dependencies**
- `google.golang.org/protobuf/internal/pragma`
- `google.golang.org/protobuf/reflect/protoreflect`
- Uses `protoreflect.Message`, names, field numbers, and extension types.

**Integration role**
- Core internal ABI between generated message implementations and higher-level `proto` APIs.
- Lets generated/runtime code opt into optimized behavior while preserving fallback behavior when hooks are absent.
- Encodes option propagation via bit flags instead of public option structs.

**Risks**
- Contract mismatches can cause subtle correctness bugs:
  - `Marshal`/`Size` consistency requirement.
  - `Unmarshal` must merge (not reset) and tolerate partial messages.
- Flag misreporting in `SupportFlags` can lead to options silently ignored or misapplied.
- `UnmarshalAliasBuffer` can introduce lifetime/aliasing hazards if callers mutate buffers.
- Extension resolution failures depend on resolver quality and error handling.
- Depth handling (`Depth int`) implies recursion/stack safety concerns if not respected by implementations.

**Study notes**
- Follow call sites where `Methods` is fetched/selected to see fallback behavior when hooks are nil.
- Compare generated message implementations to this contract, especially around required-field initialization signaling.
- Inspect how `MarshalUseCachedSize` and `UnmarshalValidated` are trusted to avoid stale-size/validation bypass issues.

