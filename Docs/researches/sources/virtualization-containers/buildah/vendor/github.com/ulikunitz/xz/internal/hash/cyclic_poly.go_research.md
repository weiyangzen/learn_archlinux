# Research: sources/virtualization-containers/buildah/vendor/github.com/ulikunitz/xz/internal/hash/cyclic_poly.go

Source group: `group-027849-f802eaf93f7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/github.com/ulikunitz/xz/internal/hash/cyclic_poly.go`

- **Purpose**: Implements a cyclic polynomial rolling hash over a fixed-size byte window.
- **Important symbols/configuration**:
  - `type CyclicPoly`: stateful roller with `h` (current hash), `p` (ring buffer of per-byte mapped values), `i` (ring index).
  - `NewCyclicPoly(n int)`: constructs fixed window size `n`; panics if `n < 1`.
  - `Len()`: returns configured window size (`cap(p)`).
  - `RollByte(x byte)`: updates hash for streaming byte input; handles warm-up and steady-state ring replacement.
  - `ror(x, s)`: 64-bit rotate-right helper.
  - `var hash [256]uint64`: static byte→64-bit random-like mapping table.
- **Dependencies**: Internal only; uses built-in integer ops and the local `hash` table. No external imports.
- **Integration role**: One concrete implementation of `Roller` for windowed substring hashing; intended for fast dictionary-position tracking in compression workflows.
- **Risks/edge cases**:
  - Constructor panics on invalid window length.
  - `RollByte` hash is not “full window valid” until at least `Len()` bytes consumed.
  - Stateful/non-thread-safe; shared instance across goroutines would race.
  - Quality/collision behavior depends on fixed table and rotation scheme.
- **Study notes**:
  - Steady-state update removes oldest contribution via rotated `p[i]`, then rotates whole hash and xors newest mapped value.
  - Ring buffer uses `cap(p)` as the invariant window length.

## `sources/virtualization-containers/buildah/vendor/github.com/ulikunitz/xz/internal/hash/doc.go`

- **Purpose**: Package-level documentation for `hash`.
- **Important symbols/configuration**:
  - Declares package intent: rolling hashes for maintaining positions of `n`-byte sequences in a dictionary buffer.
  - States two provided algorithms: Rabin-Karp and cyclic polynomial.
  - Mentions shared usage via `Hashes` helper.
- **Dependencies**: Documentation only.
- **Integration role**: Defines conceptual contract for how this package supports dictionary matching logic in compression paths.
- **Risks/edge cases**:
  - Comment typo: “Robin-Karp” appears elsewhere; algorithm is Rabin-Karp.
- **Study notes**:
  - Useful orientation: package is specifically about sliding-window hash streams, not general cryptographic hashing.

## `sources/virtualization-containers/buildah/vendor/github.com/ulikunitz/xz/internal/hash/rabin_karp.go`

- **Purpose**: Implements Rabin-Karp rolling hash for fixed-length byte windows.
- **Important symbols/configuration**:
  - `const A`: default multiplicative constant (`0x97b548add41d5da1`), described as random prime.
  - `type RabinKarp`: fields `A`, `aOldest` (`A^n`), `h`, byte ring `p`, index `i`.
  - `NewRabinKarp(n)` and `NewRabinKarpConst(n, a)`: constructors; panic if `n <= 0`; precompute `aOldest` in O(n).
  - `RollByte(x)`: rolling update:
    - Warm-up: `(h + x) * A`.
    - Steady-state: remove oldest (`p[i]*aOldest`), add new byte, multiply by `A`, replace ring slot.
- **Dependencies**: Internal arithmetic only; no imports.
- **Integration role**: Alternative `Roller` implementation for the same sliding-window hashing interface used by dictionary sequence indexing.
- **Risks/edge cases**:
  - Constructor panic on invalid `n`.
  - Overflow is intentional modulo `2^64`; behavior relies on unsigned wraparound.
  - Hash validity delayed until `Len()` bytes processed.
  - Non-thread-safe mutable state.
- **Study notes**:
  - Precomputing `A^n` enables O(1) removal of outgoing byte contribution in steady-state rolling.

## `sources/virtualization-containers/buildah/vendor/github.com/ulikunitz/xz/internal/hash/roller.go`

- **Purpose**: Defines shared rolling-hash interface and batch helper.
- **Important symbols/configuration**:
  - `type Roller interface { Len(); RollByte(byte) uint64 }`.
  - `Hashes(r Roller, p []byte) []uint64`: computes all window hashes over `p` for window size `r.Len()`.
- **Dependencies**: Depends on any type implementing `Roller` (e.g., `RabinKarp`, `CyclicPoly`).
- **Integration role**: Unifies algorithms behind one contract so higher-level code can switch hash strategy without changing call sites.
- **Risks/edge cases**:
  - Returns `nil` when input shorter than window.
  - Mutates roller state; caller must not assume `r` remains at initial state after call.
- **Study notes**:
  - Warm-up loop feeds first `n-1` bytes, then emits one hash per window; output length is `len(p)-n+1`.

