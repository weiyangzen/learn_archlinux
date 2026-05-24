# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/digests/digests.go

Source group: `group-035672-1a9ce5cd6c1b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/digests/digests.go`

**Purpose**
- Implements an internal policy object for digest algorithm selection.
- Encodes user intent (strict, preferred, default) plus runtime constraints (preexisting digest, immutability reason).
- Enforces safe construction so configured algorithms are guaranteed to be available.

**Important symbols / configuration**
- `type Options`:
  - Guard field: `initialized` (prevents zero-value misuse).
  - Policy fields: `mustUse`, `prefer`, `defaultAlgo` (`digest.Algorithm`).
- Constructors/mutators:
  - `CanonicalDefault()` initializes flexible options; implicit fallback to `digest.Canonical`.
  - `MustUse(algo)` creates strict policy (always use one algorithm).
  - `WithPreferred(algo)` sets one-time preferred algorithm.
  - `WithDefault(algo)` sets one-time default algorithm.
  - `ensureInitialized()` rejects uninitialized instances.
- Context input:
  - `type Situation` with `Preexisting digest.Digest` and `CannotChangeAlgorithmReason string`.
- Decision engine:
  - `Choose(s Situation)` returns selected algorithm + validation errors.
  - Selection precedence:
    1. `mustUse`
    2. forced preexisting (`CannotChangeAlgorithmReason`)
    3. `prefer`
    4. available preexisting algorithm
    5. `defaultAlgo`
    6. `digest.Canonical`
- Helper:
  - `MustUseSet()` exposes whether strict mode is active.

**Dependencies**
- Standard: `errors`, `fmt`.
- External: `github.com/opencontainers/go-digest` (`digest.Algorithm`, `digest.Digest`, `digest.Canonical`, `.Available()`, `.Algorithm()`).

**Integration role**
- Centralizes digest-algorithm choice logic for image-related flows (likely manifest/layer/config digest handling) in vendored Podman image stack.
- Shields callers from reimplementing precedence/conflict handling and algorithm-availability checks.
- Internal package boundary suggests this is shared utility logic, not stable public API.

**Risks / edge cases**
- Zero-value `Options` is invalid by design; callers must use constructors.
- `WithPreferred`/`WithDefault` are single-assignment; repeated calls error.
- Inconsistent `Situation` (`CannotChangeAlgorithmReason` set but no `Preexisting`) triggers internal-error return.
- Forced preexisting with unavailable algorithm fails.
- `mustUse` can conflict with immutable preexisting algorithm and returns explicit error.
- Assumes `digest.Canonical` is always available.

**Study notes**
- This is a small policy/state machine; good candidate for table-driven tests around `Choose` precedence and failure paths.
- `mustUse` intentionally has no fluent setter to avoid ambiguous configurations.
- Comments indicate potential future public API, but current ergonomics and invariants are still internal-facing.

