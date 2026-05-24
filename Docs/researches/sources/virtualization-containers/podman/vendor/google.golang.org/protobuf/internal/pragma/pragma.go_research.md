# Research: sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/internal/pragma/pragma.go

Source group: `group-036015-e26c28af07e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/internal/pragma/pragma.go`

### Purpose
Defines tiny marker types/interfaces used as embedded “pragmas” in protobuf internals to enforce compile-time or tooling-time constraints on API usage and struct behavior.

### Important symbols / configuration
- `type NoUnkeyedLiterals struct{}`
  - Embed in structs to discourage/forbid unkeyed composite literals, helping API evolution safety when fields change.
- `type DoNotImplement interface{ ProtoInternal(DoNotImplement) }`
  - Interface-sealing pattern: external packages cannot trivially satisfy it, preserving control over who implements sensitive protobuf interfaces.
- `type DoNotCompare [0]func()`
  - Embedding makes enclosing struct non-comparable (because function types are not comparable), blocking `==`/map-key usage.
- `type DoNotCopy [0]sync.Mutex`
  - Marker for `go vet` copylocks checks; embedding warns against shallow copying of types that should have identity/lifecycle semantics.

### Dependencies
- Standard library only: `sync` (for `sync.Mutex` marker in `DoNotCopy`).
- No runtime behavior dependencies; this file is mostly type-system/tooling metadata.

### Integration role
- Lives under vendored protobuf internals and is intended to be embedded in other internal types.
- Supports long-term compatibility and maintainability by constraining how internal protobuf structs/interfaces are instantiated, compared, copied, and implemented.

### Risks / caveats
- These are guardrails, not runtime enforcement in all cases (`DoNotCopy` depends on vet tooling adoption).
- Misunderstanding markers could lead to accidental API friction (e.g., unexpected non-comparability).
- Because this is vendored internal code, local edits risk divergence from upstream protobuf behavior.

### Study notes
- Classic Go “sealed interface” and “marker embedding” patterns.
- Worth tracing where each marker is embedded in protobuf internals to understand concrete constraints.
- Good reference for designing future-proof internal APIs in Go without adding runtime overhead.

