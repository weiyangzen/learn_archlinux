# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/resolver/dns/internal/internal.go

Source group: `group-037725-2207db52d47c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## File: `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/resolver/dns/internal/internal.go`

### Purpose
Defines internal contracts, shared errors, and injectable runtime hooks for gRPC’s DNS resolver implementation.  
Mainly provides testability seams around `net.Resolver` and time/dial behavior.

### Important symbols / configuration
- `type NetResolver interface`
  - Minimal resolver surface used by DNS resolver:
  - `LookupHost`, `LookupSRV`, `LookupTXT`.
  - Decouples resolver logic from concrete `net.Resolver`, enabling test doubles.
- Error sentinels:
  - `ErrMissingAddr`: target name is empty.
  - `ErrEndsWithColon`: invalid host/port target ending with separator colon.
- Overridable package vars (explicitly noted as test-overridden):
  - `TimeAfterFunc`, `TimeNowFunc`, `TimeUntilFunc` (time control hooks).
  - `NewNetResolver` (resolver factory hook).
  - `AddressDialer` (custom DNS dial path hook based on target host).

### Dependencies
- Standard library only:
  - `context`, `errors`, `net`, `time`.

### Integration role
- Acts as a small “internal API” for `internal/resolver/dns` package components.
- Centralizes shared validation errors and runtime indirections used by resolver construction/re-resolution flows.
- In vendored context (`skopeo/vendor/...`), this is upstream gRPC behavior embedded into the project build.

### Risks
- Global mutable function variables can cause:
  - test cross-contamination if not restored,
  - race risk under parallel tests if mutated unsafely.
- If hooks are not initialized before use elsewhere, nil-function panic risk exists (initialization is expected in other files).
- Error matching likely depends on sentinel identity; wrapping/replacing inconsistently could break callers relying on `errors.Is`/direct comparison patterns.

### Study notes
- Next files to inspect for full behavior:
  - where these vars are initialized (likely `init()` in same package),
  - all call sites of `NewNetResolver` and `AddressDialer`,
  - target parsing path that emits `ErrMissingAddr` / `ErrEndsWithColon`,
  - tests that override/reset these globals to understand expected lifecycle.

