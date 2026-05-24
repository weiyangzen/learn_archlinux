# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/internal/detrand/rand.go

Source group: `group-037750-f5849ab54317`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/internal/detrand/rand.go`

### Purpose
Implements a tiny deterministic pseudo-random utility for protobuf internals, where outputs are stable within one built binary but intended to differ across different builds.

### Important symbols / configuration
- `var randSeed = binaryHash()`
  - Package-global seed computed at init from the executable file contents/size.
- `Disable()`
  - Forces deterministic helpers to return zero-value behavior by setting `randSeed = 0`.
  - Explicitly not concurrency-safe; intended for init-time use only.
- `Bool() bool`
  - Returns `randSeed%2 == 1`.
- `Intn(n int) int`
  - Panics if `n <= 0`.
  - Returns `randSeed % uint64(n)`.
- `binaryHash() uint64`
  - Opens current executable (`os.Executable` + `os.Open`), then computes FNV-64 over:
    - binary size
    - 8 fixed-position 64-byte samples (`numSamples = 8`)
  - Any failure path returns `0`.

### Dependencies
- Standard library only:
  - `os` for executable path/file IO/stat
  - `hash/fnv` for 64-bit non-crypto hashing
  - `encoding/binary` for little-endian size encoding

### Integration role
- Internal helper under `google.golang.org/protobuf/internal`, likely used to introduce controlled variation in internal behavior/testing/order without runtime nondeterminism per process.
- Vendored inside skopeo’s dependency tree; local consumers should treat it as dependency internals, not public API.

### Risks / edge cases
- If executable lookup/read/stat/sample fails, seed becomes `0`, collapsing outputs (`Bool=false`, `Intn=0`).
- `Disable()` races if called after concurrent reads begin.
- `Intn` panic on non-positive input is strict and unguarded.
- Determinism is per-build approximation, not cryptographic randomness and not guaranteed unique across all binaries.

### Study notes
- Design goal is “build-unstable, run-stable” behavior with minimal cost.
- Sampling strategy avoids hashing full binary, trading precision for speed.
- Good file to reference when analyzing protobuf internal reproducibility controls or odd stable “random” branching behavior.

