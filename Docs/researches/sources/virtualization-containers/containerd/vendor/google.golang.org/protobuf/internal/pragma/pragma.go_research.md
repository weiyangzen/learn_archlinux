# Research: sources/virtualization-containers/containerd/vendor/google.golang.org/protobuf/internal/pragma/pragma.go

Source group: `group-029285-6934cfb4075c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/google.golang.org/protobuf/internal/pragma/pragma.go`

### Purpose
Defines marker types/interfaces used as compile-time or tooling-time “pragmas” to enforce API and struct usage constraints in Go code (especially inside protobuf internals).

### Important symbols
- `type NoUnkeyedLiterals struct{}`
  - Embedded to discourage/forbid unkeyed struct literals.
- `type DoNotImplement interface{ ProtoInternal(DoNotImplement) }`
  - Interface pattern to block external/trivial implementations and preserve forward-compatibility for future protobuf changes.
- `type DoNotCompare [0]func()`
  - Zero-sized field type that makes containing structs non-comparable.
- `type DoNotCopy [0]sync.Mutex`
  - Marker recognized by `go vet` (`copylocks`) to flag unsafe shallow copies.

### Dependencies / configuration
- Only dependency: standard library `sync` (for `sync.Mutex` in `DoNotCopy`).
- No runtime config, flags, or environment coupling.
- Relies on Go language type-system behavior and vet tooling behavior.

### Integration role
- Lives under vendored protobuf internal package (`google.golang.org/protobuf/internal/pragma`).
- Intended for embedding in internal structs/interfaces across protobuf implementation to lock down API contracts and avoid accidental misuse.
- Since this is vendored in `containerd`, behavior tracks the vendored protobuf version, not upstream head.

### Risks / caveats
- `DoNotCopy` protection depends on running vet/static checks; not a runtime guarantee.
- `DoNotImplement` is an internal gate, but refactors that expose/alter method sets could weaken the barrier.
- Marker types can be misunderstood as no-op fields; removing them may silently re-enable unsafe patterns.
- Vendor drift: upstream protobuf may evolve pragma patterns; local vendored snapshot may lag fixes.

### Study notes
- These are “zero-cost-ish” constraint markers: mostly compile-time/tooling semantics with minimal runtime impact.
- Useful pattern reference for enforcing non-comparability, anti-copy semantics, and controlled interface extensibility in Go libraries.
- For deeper understanding, cross-check where these markers are embedded in protobuf internal message/reflection structs and interfaces.

