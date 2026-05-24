# Research: sources/virtualization-containers/containerd/vendor/google.golang.org/protobuf/internal/detrand/rand.go

Source group: `group-029269-378151a0acfa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/google.golang.org/protobuf/internal/detrand/rand.go`

### Purpose
Implements **deterministic pseudo-random helpers** (`Bool`, `Intn`) for protobuf internals, where values are stable during one program run/build but vary across different binary builds. It is explicitly not cryptographic randomness.

### Important Symbols / Configuration
- `randSeed` (package var): initialized once at load time via `binaryHash()`.
- `Disable()`: forces deterministic functions to return zero-values by setting `randSeed = 0`; documented as init-time only and not concurrency-safe.
- `Bool() bool`: returns `randSeed%2 == 1`.
- `Intn(n int) int`: returns `randSeed % n`, panics if `n <= 0`.
- `binaryHash() uint64`:
  - Reads current executable path (`os.Executable`), opens binary.
  - Hashes binary size plus 8 sampled 64-byte chunks across file offsets.
  - Uses `fnv.New64()` and little-endian encoding of size.
  - Returns `0` on any failure path.

### Dependencies
- Standard library only:
  - `os` for executable path, file open/stat/read.
  - `encoding/binary` for size encoding.
  - `hash/fnv` for deterministic non-cryptographic hash.
- No external runtime config/env flags in this file.

### Integration Role
- Lives under protobuf internal vendor path, so it supports protobuf-internal behaviors needing deterministic variation (e.g., controlled non-fixed choices) without true RNG.
- Seed tied to binary artifact means behavior can differ between builds while staying stable for all calls in one process image.

### Risks / Edge Cases
- `Disable()` is not thread-safe; misuse after concurrent access can race.
- `Intn` panics on non-positive input (caller contract required).
- Any `binaryHash()` error yields seed `0`, collapsing variability (`Bool` false, `Intn` 0).
- Sampling strategy is “best-effort”; collisions are possible and entropy is limited.
- Behavior depends on executable file accessibility; unusual runtime environments may reduce randomness to zero.

### Study Notes
- This is a **build-fingerprint-based deterministic selector**, not a PRNG stream.
- Useful pattern: deterministic variability for testing/internal balancing without nondeterministic flakes.
- If auditing call sites, verify:
  - `Intn` arguments are always `>0`.
  - `Disable()` is only used during initialization.
  - Callers tolerate all-zero fallback behavior.

