# Research: sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/internal/pragma/pragma.go

Source group: `group-034502-4747cbe9e835`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/internal/pragma/pragma.go`

### Purpose
Defines small “marker” types/interfaces used by protobuf internals to enforce compile-time or tooling-time constraints on other structs/interfaces (e.g., forbid unkeyed literals, discourage copying, block external interface implementations).

### Important symbols / configuration
- `type NoUnkeyedLiterals struct{}`
  - Embed in structs to make unkeyed composite literals fail (forces keyed field initialization).
- `type DoNotImplement interface{ ProtoInternal(DoNotImplement) }`
  - Interface pattern that makes external trivial implementations difficult; used to reserve extension space.
- `type DoNotCompare [0]func()`
  - Embedding this makes parent struct non-comparable (since function types are not comparable).
- `type DoNotCopy [0]sync.Mutex`
  - Embedding this triggers `go vet` copylock warnings for shallow copies; relies on vet behavior, not strict language prohibition.

### Dependencies
- Standard library only: `sync` (for `sync.Mutex` in `DoNotCopy`).
- No runtime behavior; zero-sized marker patterns dominate this file.

### Integration role
- Located under protobuf internal vendored code in Moby; acts as a shared internal contract utility.
- Other protobuf internal types can embed these markers to enforce API/maintenance guarantees without extra runtime cost.

### Risks / limitations
- `DoNotCopy` enforcement is tooling-dependent (`go vet`), so protection varies by CI/tooling rigor.
- `DoNotImplement` is a deterrent pattern, not absolute security boundary.
- Marker-based constraints can be opaque to unfamiliar contributors if not documented at embedding sites.

### Study notes
- This is idiomatic Go “pragma-by-type” design: zero-size embedding + type system/tooling side effects.
- Useful to track where these markers are embedded in vendored protobuf code to understand API stability and invariants.

