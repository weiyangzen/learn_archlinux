# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/digests/digests.go

Source group: `group-037482-33deca08b3cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/digests/digests.go`

**Purpose**
- Defines an internal policy object (`Options`) for selecting which digest algorithm to use in different runtime situations.
- Enforces safe construction and invariant checks so callers cannot accidentally use zero-value/uninitialized options.
- Encapsulates algorithm choice precedence in one method (`Choose`).

**Important symbols / configuration**
- `type Options`:
  - `initialized bool`: guard to force use of constructors.
  - `mustUse digest.Algorithm`: hard requirement when set.
  - `prefer digest.Algorithm`: soft preference when possible.
  - `defaultAlgo digest.Algorithm`: fallback when no stronger signal exists.
- Constructors / mutators:
  - `CanonicalDefault() Options`: initialized options with implicit fallback to `digest.Canonical`.
  - `MustUse(algo) (Options, error)`: creates strict policy; validates `algo.Available()`.
  - `WithPreferred(algo)`, `WithDefault(algo)`: single-assignment style setters on copies; reject double configuration.
- Validation helper:
  - `ensureInitialized() error`: blocks use of uninitialized zero-value.
- `type Situation`:
  - `Preexisting digest.Digest`: existing digest, often cheaper to keep.
  - `CannotChangeAlgorithmReason string`: if non-empty, algorithm must match `Preexisting`.
- Core decision logic:
  - `Choose(s Situation) (digest.Algorithm, error)` precedence:
    1. `mustUse`
    2. forced preexisting (`CannotChangeAlgorithmReason`)
    3. `prefer`
    4. available preexisting algorithm
    5. `defaultAlgo`
    6. `digest.Canonical`
  - Post-check ensures forced-preexisting constraints are not violated.
- `MustUseSet() digest.Algorithm`: introspection helper for strict mode.

**Dependencies**
- Standard library: `errors`, `fmt`.
- External: `github.com/opencontainers/go-digest` for `Digest`, `Algorithm`, `Available()`, and `Canonical`.

**Integration role**
- Acts as a reusable decision component for image-related code that needs deterministic digest-algorithm selection while balancing:
  - caller policy (`mustUse`/`prefer`/`default`),
  - existing data constraints (`Preexisting`),
  - implementation support (`Available()`).

**Risks / edge cases**
- Zero-value `Options` is intentionally invalid; bypassing constructors yields runtime errors.
- Assumes `digest.Canonical` is always available (commented assumption, not dynamically checked).
- If `CannotChangeAlgorithmReason` is set without `Preexisting`, returns internal-error-style failure.
- Unavailable algorithm in forced-preexisting path triggers error (`existing digest uses unimplemented algorithm`).
- API is internal and marked as potentially not final; external consumers should not treat behavior as stable contract.

**Study notes**
- Pattern of immutable-ish config (value copy + `WithX`) keeps call sites explicit and side-effect-light.
- Single-assignment checks (`prefer`/`default` only once) reduce ambiguous override behavior.
- Good example of policy + context separation: `Options` (user intent) vs `Situation` (runtime constraints).

