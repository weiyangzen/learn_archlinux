# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/stringid/stringid.go

Source group: `group-037587-94bd5a276fac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/stringid/README.md`

**Purpose**
- States package intent only: helpers for string identifiers.

**Important symbols/configuration**
- None documented here.

**Dependencies**
- None listed in this file.

**Integration role**
- Acts as minimal package-level orientation for vendored `stringid` utilities.

**Risks**
- Documentation is extremely sparse; behavior/contracts must be inferred from code.

**Study notes**
- Treat this README as a pointer, not a spec. Use `stringid.go` as source of truth.

---

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/stringid/stringid.go`

**Purpose**
- Provides ID utilities for container/image-like identifiers:
  - format checks,
  - short-ID truncation,
  - random ID generation (crypto and non-crypto paths).

**Important symbols/configuration**
- `const shortLen = 12`: canonical short ID length.
- Regex validators (lazy-compiled via delayed regexp helper):
  - `validShortID`: `^[a-f0-9]{12}$`
  - `validHex`: `^[a-f0-9]{64}$`
- Core functions:
  - `IsShortID(id string) bool`: validates 12-char lowercase hex short IDs.
  - `TruncateID(id string) string`: strips prefix before `:` (e.g., transport/digest-like prefix) then truncates to 12 chars.
  - `GenerateRandomID() string`: cryptographically sourced 64-hex ID.
  - `GenerateNonCryptoID() string`: pseudo-random ID from package RNG (entropy-saving path).
  - `ValidateID(id string) error`: enforces full 64-char lowercase hex format.
- Internal generation guard:
  - `generateID(...)` rejects IDs whose truncated 12-char prefix is all numeric (avoids hostname issues; comment references issue #3869).
- RNG state:
  - package-global `rng *rand.Rand`, protected by `rngLock`.
  - seeded in `init()` from crypto RNG with time-based fallback.

**Dependencies**
- Standard library: `crypto/rand`, `encoding/hex`, `fmt`, `io`, `math`, `math/big`, `math/rand`, `strconv`, `strings`, `sync`, `time`.
- Internal vendored dependency: `go.podman.io/storage/pkg/regexp` (`Delayed` regex construction).

**Integration role**
- Shared low-level utility for storage/image ID handling across the vendored Podman storage stack.
- Ensures predictable ID format for validation/truncation and provides generation primitives for callers that need either secure randomness or lower-entropy-cost IDs.

**Risks**
- `GenerateNonCryptoID()` is not cryptographically secure; misuse in security-sensitive contexts is possible.
- `generateID` panics on `io.ReadFull` failure; acceptable for expected readers but still a hard-fail behavior.
- `TruncateID` collision risk is acknowledged; callers must handle ambiguous prefixes.
- Validators only accept lowercase hex; uppercase IDs will fail validation.

**Study notes**
- Distinguish semantics:
  - “looks like short ID” (`IsShortID`) vs “valid full image ID” (`ValidateID`).
- Numeric-short-prefix rejection is a subtle compatibility rule worth preserving in refactors.
- Locking around shared RNG is deliberate; avoid bypassing `rngLock` when extending non-crypto generation.

