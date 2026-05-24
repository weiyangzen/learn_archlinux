# Research: sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/internal/detrand/rand.go

Source group: `group-034485-6c924b689568`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/internal/detrand/rand.go`

### Purpose
`detrand` provides **build-stable but rebuild-unstable pseudo-randomness** for internal protobuf behavior.  
Within one compiled program, outputs are deterministic; across different binary builds, outputs are expected to vary.

### Important Symbols / Configuration
- `var randSeed = binaryHash()`
  - Package-level seed initialized at load time.
- `Disable()`
  - Forces deterministic outputs to zero-values by setting `randSeed = 0`.
  - Explicitly not concurrency-safe; intended only during init.
- `Bool() bool`
  - Returns `randSeed%2 == 1`.
- `Intn(n int) int`
  - Panics if `n <= 0`.
  - Returns `randSeed % n`.
- `binaryHash() uint64`
  - Computes seed from the current executable:
    - Gets path via `os.Executable()`
    - Opens binary and stats size
    - FNV-64 hash over file size + 8 sampled 64-byte chunks at evenly spaced offsets
  - Any failure returns `0` (degrades to deterministic zero-seed behavior).

### Dependencies
- Stdlib only:
  - `encoding/binary` for little-endian size encoding.
  - `hash/fnv` for non-cryptographic stable hashing.
  - `os` for executable path/file access and stat/read operations.

### Integration Role
- Vendored under protobuf internal package; likely used where protobuf wants non-constant behavior that is still reproducible per process/build.
- Avoids global `math/rand` state and avoids true randomness, reducing test flakiness while preventing fixed behavior across all binaries.

### Risks / Edge Cases
- Seed quality is “best effort,” not strong randomness.
- If executable lookup/read fails (restricted runtime, unusual packaging), seed becomes `0`, collapsing variability.
- `Disable()` race risk if called after concurrent access begins.
- `Intn` panics on invalid input; callers must validate `n > 0`.
- FNV and sparse sampling may collide across similar binaries (acceptable for this use case, but weak entropy).

### Study Notes
- Design intent is controlled nondeterminism: reproducible within one run artifact, diversified across build artifacts.
- Useful pattern for fuzzing-like tie-breaking and map/order perturbation without introducing non-reproducible runtime randomness.
- Behavior is tightly coupled to executable file accessibility and binary content layout.

