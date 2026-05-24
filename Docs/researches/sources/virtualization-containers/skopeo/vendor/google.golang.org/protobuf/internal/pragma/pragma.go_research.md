# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/internal/pragma/pragma.go

Source group: `group-037766-aeb347401d17`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/internal/pragma/pragma.go`

### Purpose
Defines marker types/interfaces used as embedded fields to enforce compile-time or tooling-level constraints in protobuf internal structs/interfaces.

### Important symbols
- `type NoUnkeyedLiterals struct{}`
  - Embed in structs to discourage unkeyed composite literals (API-evolution safety for struct fields).
- `type DoNotImplement interface{ ProtoInternal(DoNotImplement) }`
  - “Sealed interface” pattern: external packages cannot trivially implement it, preserving future extensibility.
- `type DoNotCompare [0]func()`
  - Embedding makes containing struct non-comparable (because `func` is non-comparable), preventing accidental `==` usage.
- `type DoNotCopy [0]sync.Mutex`
  - Marker recognized by `go vet` (`copylocks`) to flag shallow copies of types that should not be copied.

### Dependencies / configuration
- Imports only `sync` (for `sync.Mutex` marker type).
- No runtime behavior/config flags; purely type-level/tooling-level semantics.

### Integration role
- Located under `google.golang.org/protobuf/internal`, so intended for internal protobuf implementation hygiene.
- Provides reusable “pragma” markers consumed by many internal structs/interfaces to enforce invariants without runtime overhead.

### Risks / caveats
- `DoNotCopy` relies on vet/tooling conventions, not hard compile-time enforcement.
- These constraints are only effective if embedded consistently by maintainers.
- As an `internal` vendored file, local edits risk divergence from upstream protobuf behavior/policies.

### Study notes
- This file is idiomatic Go “marker type” design: zero-size arrays and method-signature tricks encode policy in types.
- Useful reference for API hardening patterns in Go libraries (sealing interfaces, forbidding comparison/copy, literal-safety).

