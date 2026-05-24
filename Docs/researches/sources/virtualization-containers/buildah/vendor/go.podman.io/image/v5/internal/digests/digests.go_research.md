# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/digests/digests.go

Source group: `group-027951-b6d0c5b20418`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/digests/digests.go`

### Purpose
Implements an internal policy object for selecting digest algorithms in image workflows. It encapsulates user/config preferences and runtime constraints, then resolves a final `digest.Algorithm` deterministically.

### Important symbols / configuration
- `type Options`
  - Value-type policy container with guarded construction.
  - `initialized` sentinel prevents zero-value misuse.
  - Fields:
    - `mustUse`: hard requirement.
    - `prefer`: soft preference.
    - `defaultAlgo`: fallback preference.
- Constructors / mutators
  - `CanonicalDefault()`: initialized baseline; implicit fallback to `digest.Canonical`.
  - `MustUse(algo)`: creates strict policy; validates `algo.Available()`.
  - `WithPreferred(algo)`, `WithDefault(algo)`: one-time setters, return modified copies, validate availability.
- Validation
  - `ensureInitialized()`: enforces constructor-only usage.
- `type Situation`
  - `Preexisting digest.Digest`: existing digest context.
  - `CannotChangeAlgorithmReason string`: marks preexisting algorithm as immutable.
- Selection logic
  - `Options.Choose(s Situation)`: core resolver.
  - Precedence:
    1. `mustUse`
    2. immutable preexisting (`CannotChangeAlgorithmReason`)
    3. `prefer`
    4. available preexisting algorithm
    5. `defaultAlgo`
    6. `digest.Canonical`
  - Includes consistency checks for impossible constraints.
- `MustUseSet()`: introspection helper for strict mode.

### Dependencies
- Standard library: `errors`, `fmt`.
- External: `github.com/opencontainers/go-digest` (`digest.Algorithm`, `digest.Digest`, `digest.Canonical`, `.Available()`).

### Integration role
Used by higher-level image code (inside `go.podman.io/image` internals) to centralize digest-algorithm decisions. It keeps algorithm policy consistent across write/update paths while honoring existing immutable digest constraints.

### Risks / edge cases
- Zero-value `Options{}` is invalid by design; callers must use constructors.
- `WithPreferred`/`WithDefault` are single-use; repeated calls error.
- If immutable preexisting digest uses an unavailable algorithm, `Choose` fails.
- Conflicting constraints (`mustUse` vs immutable preexisting algorithm) produce explicit errors.
- Assumes `digest.Canonical` is always available (commented assumption).

### Study notes
- Good example of “value object + functional-style setters” in Go.
- `initialized` is a deliberate API guard to preserve invariant: configured algorithms are always available.
- `Choose` is effectively a policy decision table; useful to map into tests by precedence branch and conflict scenarios.

