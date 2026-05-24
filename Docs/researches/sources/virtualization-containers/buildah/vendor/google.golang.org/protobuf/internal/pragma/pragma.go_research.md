# Research: sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/internal/pragma/pragma.go

Source group: `group-028237-454365c73ec4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/internal/pragma/pragma.go`

### Purpose
Defines marker types/interfaces used via embedding to enforce compile-time or tooling-time constraints in protobuf internal structs/interfaces. This file is a small “language-guard” utility inside protobuf internals.

### Important symbols / configuration
- `NoUnkeyedLiterals struct{}`
  - Embed in structs to discourage/prevent unkeyed composite literals (helps API evolution safety when fields change).
- `DoNotImplement interface{ ProtoInternal(DoNotImplement) }`
  - Interface marker pattern that blocks trivial external implementations.
  - Forces a specific internal method signature for conformance.
- `DoNotCompare [0]func()`
  - Zero-sized field type that makes enclosing struct non-comparable (because function types are non-comparable).
- `DoNotCopy [0]sync.Mutex`
  - Vet-recognized pattern to flag accidental shallow copies.
  - Relies on `go vet` behavior, not strict compiler enforcement.

### Dependencies
- Standard library only: `sync` (used solely for `sync.Mutex` in `DoNotCopy`).

### Integration role
- Internal protobuf packages embed these markers in types/interfaces to protect invariants:
  - Control who can implement interfaces.
  - Prevent unsafe equality/comparison semantics.
  - Reduce accidental copying bugs.
  - Improve forward-compatibility of internal APIs.

### Risks / limitations
- `DoNotCopy` depends on static analysis (`go vet`); without vet checks in CI, protection weakens.
- Marker embedding is convention-heavy; misuse or omission removes safeguards.
- These are internal controls, not runtime safety mechanisms.

### Study notes
- Classic Go “pragma via embedding” patterns: small zero-sized types enforce semantic constraints indirectly.
- Useful to compare with similar patterns in `sync/noCopy` and other stdlib/internal packages.
- Key takeaway: protobuf uses type-system friction to keep internals evolvable and harder to misuse.

