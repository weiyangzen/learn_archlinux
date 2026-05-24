# Research: sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/runtime/protoiface/methods.go

Source group: `group-037198-c9cc54e0f6c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/runtime/protoiface/legacy.go`

**Purpose**
- Defines legacy protobuf v1 compatibility surface in `protoiface`.
- Provides minimal interface/type hooks used when bridging older generated message APIs.

**Important symbols / configuration**
- `MessageV1` interface:
  - `Reset()`
  - `String() string`
  - `ProtoMessage()`
- `ExtensionRangeV1`:
  - `Start, End int32` with both ends inclusive.

**Dependencies**
- No imports; pure type definitions.

**Integration role**
- Acts as a lightweight compatibility contract for code that still needs proto v1-style message behavior.
- `ExtensionRangeV1` likely feeds extension-range handling in legacy interop paths.

**Risks**
- Legacy interface is intentionally narrow; relying on it for modern features can be limiting.
- Inclusive `Start/End` semantics can cause off-by-one mistakes if callers assume half-open ranges.

**Study notes**
- Treat this file as compatibility glue, not the main runtime execution path.
- Compare with modern `protoreflect.Message` usage in newer interfaces when tracing behavior.

---

### FILE: `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/runtime/protoiface/methods.go`

**Purpose**
- Defines the low-level fast-path method contracts for protobuf message operations (size, marshal, unmarshal, merge, init-check, equality).
- Serves generated/runtime implementations; callers are expected to use higher-level `proto` APIs.

**Important symbols / configuration**
- `Methods` struct (type alias) bundles optional function pointers:
  - `Size`, `Marshal`, `Unmarshal`, `Merge`, `CheckInitialized`, `Equal`.
- `SupportFlags`:
  - `SupportMarshalDeterministic`
  - `SupportUnmarshalDiscardUnknown`
- Marshal path:
  - Inputs: `MarshalInput{Message, Buf, Flags}`
  - Flags: `MarshalDeterministic`, `MarshalUseCachedSize`
- Unmarshal path:
  - Inputs include `Resolver` for extension lookup and `Depth`.
  - Flags include discard unknown, alias-buffer, validated input, required-check intent, no-lazy-decoding.
  - Output flag: `UnmarshalInitialized`.
- Merge path:
  - `MergeInput{Source, Destination}`; output flag `MergeComplete`.
- Equality path:
  - `EqualInput{MessageA, MessageB}` -> `EqualOutput{Equal bool}`.
- Many structs embed `pragma.NoUnkeyedLiterals` to discourage unkeyed struct literals.

**Dependencies**
- `google.golang.org/protobuf/reflect/protoreflect` for message and extension reflection types.
- `google.golang.org/protobuf/internal/pragma` for compile-time/API-shape constraints.

**Integration role**
- Core ABI-like boundary between generated message-specific optimized code and shared protobuf runtime.
- Feature flags let runtime detect whether a fast-path implementation supports specific options before using it.
- Resolver hooks integrate extension resolution during unmarshal without hard-coding registry ownership.

**Risks**
- Contract-sensitive behavior:
  - `Marshal`/`Unmarshal` must not fail merely because message is partial.
  - `Unmarshal` must merge, not reset destination.
- Flag mismatches can silently degrade correctness/performance (e.g., deterministic encoding or unknown-field handling not honored).
- `UnmarshalAliasBuffer` introduces lifetime/immutability constraints; buffer mutation after parse can corrupt aliased fields.
- `UnmarshalInitialized` is tri-state-like in practice: unset does not prove uninitialized.
- Internal-warning in package docs: external direct use may break with runtime changes.

**Study notes**
- When tracing serialization bugs, verify both `SupportFlags` and per-call input flags.
- Check generated code for which `Methods` callbacks are actually populated vs nil (fallback path).
- Pay attention to extension resolver behavior and `Depth` handling in nested/untrusted input flows.

