# Research: sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/runtime/protoiface/methods.go

Source group: `group-028247-3fa164f5a05c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/runtime/protoiface/legacy.go`

**Purpose**
- Defines compatibility shims for legacy protobuf v1 message patterns used by older generated Go protobuf code.

**Important symbols / configuration**
- `MessageV1` interface:
  - `Reset()`
  - `String() string`
  - `ProtoMessage()`
- `ExtensionRangeV1` struct:
  - `Start, End int32` (inclusive bounds for extension field numbers)

**Dependencies**
- No imports; purely type/interface declarations.

**Integration role**
- Acts as a bridge type surface for code paths that still need to recognize pre-v2 protobuf message semantics.
- Likely consumed by runtime/adapters that must interoperate across protobuf API generations.

**Risks**
- Legacy interface constraints can limit optimization and type safety versus newer reflective APIs.
- Inclusive `Start/End` range semantics are easy to misuse if callers assume half-open intervals.

**Study notes**
- Treat this file as compatibility-only; behavior is defined elsewhere.
- Useful when tracing old/new protobuf interop boundaries in vendored runtime code.

---

### FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/runtime/protoiface/methods.go`

**Purpose**
- Defines the protobuf runtime fast-path contract (`Methods`) and all request/response flag types for marshal/unmarshal/merge/init-check/equality operations.

**Important symbols / configuration**
- `Methods` struct (optional function hooks):
  - `Flags SupportFlags`
  - `Size`, `Marshal`, `Unmarshal`, `Merge`, `CheckInitialized`, `Equal`
- `SupportFlags`:
  - `SupportMarshalDeterministic`
  - `SupportUnmarshalDiscardUnknown`
- Marshal path:
  - `SizeInput/Output`, `MarshalInput/Output`
  - `MarshalInputFlags`: `MarshalDeterministic`, `MarshalUseCachedSize`
- Unmarshal path:
  - `UnmarshalInput/Output`
  - Resolver contract for extension lookup by name/number
  - `UnmarshalInputFlags`: `UnmarshalDiscardUnknown`, `UnmarshalAliasBuffer`, `UnmarshalValidated`, `UnmarshalCheckRequired`, `UnmarshalNoLazyDecoding`
  - `UnmarshalOutputFlags`: `UnmarshalInitialized`
- Merge path:
  - `MergeInput/Output`, `MergeOutputFlags`: `MergeComplete`
- Init/equality:
  - `CheckInitializedInput/Output`
  - `EqualInput/Output` (`Equal bool`)
- Many structs embed `pragma.NoUnkeyedLiterals` to enforce keyed literal construction patterns in internal/runtime code.

**Dependencies**
- `google.golang.org/protobuf/internal/pragma`
- `google.golang.org/protobuf/reflect/protoreflect`
- Strong reliance on `protoreflect.Message` abstractions and extension type lookup interfaces.

**Integration role**
- Core internal ABI between generated message implementations and high-level `proto` operations.
- Enables pluggable optimized implementations while keeping fallback behavior possible when hooks are absent.
- Encodes capability negotiation through flags so callers can safely request optional behavior.

**Risks**
- Hook contract violations can cause subtle correctness bugs:
  - `Marshal`/`Unmarshal` must tolerate partial messages per comments.
  - `Merge` must not mutate destination if `MergeComplete` is unset.
- Flag mismatch (caller asks for unsupported option) can silently degrade behavior if not checked upstream.
- `UnmarshalAliasBuffer` can introduce aliasing/lifetime hazards if buffers are mutated after parse.
- `Depth`/resolver behavior affects extension handling and recursion safety; incorrect handling can impact security/perf.

**Study notes**
- This file is interface/schema, not implementation: important for understanding runtime expectations and invariants.
- When auditing protobuf behavior, verify each fast-path implementation against these method/flag contracts first.
- Pay attention to comments: they define non-obvious correctness requirements more than the type signatures do.

