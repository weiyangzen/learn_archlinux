# Research: sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/internal/detrand/rand.go

Source group: `group-028221-1d30f97e6212`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/internal/detrand/rand.go`

**Purpose**
- Provides *deterministic pseudo-random* helpers (`Bool`, `Intn`) for protobuf internals.
- Seed is derived from the running binary, so values are stable within one program execution/build, but expected to differ across different binaries/builds.

**Important symbols / configuration**
- `var randSeed = binaryHash()`: package-level seed computed at init.
- `Disable()`: forces `randSeed = 0`; effectively disables randomness (all outputs become zero-value behavior). Explicitly marked non-concurrent-safe and intended for init-time use.
- `Bool() bool`: returns `randSeed%2 == 1`.
- `Intn(n int) int`: returns `randSeed % n`; panics if `n <= 0`.
- `binaryHash() uint64`:
  - Finds executable path via `os.Executable()`.
  - Opens binary and hashes:
    - file size (`fi.Size()`) encoded little-endian
    - 8 fixed-position 64-byte samples (`ReadAt` over proportional offsets)
  - Uses FNV-1 64-bit (`fnv.New64()`).
  - On any error, returns `0`.

**Dependencies**
- Standard library only: `encoding/binary`, `hash/fnv`, `os`.
- No external/runtime config knobs besides calling `Disable()`.

**Integration role**
- Internal vendored protobuf utility (`internal/detrand`), likely used to introduce deterministic-but-build-variant behavior without global nondeterminism.
- Fits reproducibility-sensitive code paths where full randomness is undesirable but static constants are too predictable.

**Risks / caveats**
- Error fallback to `0` collapses entropy entirely (`Bool` false, `Intn` always 0), potentially masking intended variance.
- `Disable()` is not thread-safe; late calls can race with reads.
- `Intn` panics on non-positive input; callers must validate.
- Sampling strategy is “best-effort approximate hash,” not cryptographic and not guaranteed unique across binaries.

**Study notes**
- Key design tradeoff: deterministic per binary, unstable across builds.
- Behavior depends on executable readability and stable `os.Executable()` semantics in runtime environment.
- Good file to trace if protobuf behavior appears build-dependent or unexpectedly constant.

