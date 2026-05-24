# Research: sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/internal/hash/cyclic_poly.go

Source group: `group-037424-06000674e959`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/internal/hash/cyclic_poly.go`
- **Purpose:** Implements a cyclic polynomial rolling hash over a fixed-size byte window.
- **Important symbols/config:**
  - `type CyclicPoly struct { h, p, i }`: current hash, ring buffer of per-byte hash contributions, and ring index.
  - `NewCyclicPoly(n int)`: requires `n >= 1`, panics otherwise; window length is stored as `cap(p)`.
  - `ror(x, s)`: 64-bit rotate-right primitive used for rolling update.
  - `RollByte(x byte)`: updates hash incrementally; startup path fills window, steady-state path removes oldest rotated contribution and inserts new one.
  - `var hash [256]uint64`: fixed substitution table mapping each byte to a 64-bit value.
- **Dependencies:** No external imports; relies on package-local `hash` table and basic integer operations.
- **Integration role:** One of the package’s `Roller` implementations, usable via shared helper `Hashes(...)` for sliding-window fingerprint generation.
- **Risks/edge cases:**
  - Constructor panics on invalid `n`.
  - Stateful and not concurrency-safe.
  - Correctness depends on exact rotation/removal math; subtle off-by-one or rotate-width mistakes would silently degrade matching.
- **Study notes:**
  - Window length is tracked via slice capacity, not length.
  - During steady state, outgoing byte contribution is removed as `ror(old, n-1)` before rotating/adding new input.

### `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/internal/hash/doc.go`
- **Purpose:** Package-level documentation for `internal/hash`.
- **Important symbols/config:** Documents two rolling hash families provided: Rabin-Karp and cyclic polynomial; mentions common use through `Hashes`.
- **Dependencies:** None; pure doc comment.
- **Integration role:** Explains this package supports maintaining positions of `n`-byte sequences in dictionary buffers (compression match-finding context).
- **Risks/edge cases:** Doc is high-level; does not describe stateful behavior or reset expectations.
- **Study notes:** Confirms intended abstraction: interchangeable rollers behind a shared interface/workflow.

### `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/internal/hash/rabin_karp.go`
- **Purpose:** Implements Rabin-Karp rolling hash for fixed-size byte windows.
- **Important symbols/config:**
  - `const A = 0x97b548add41d5da1`: default multiplier (comment says random prime).
  - `type RabinKarp struct`: holds multiplier `A`, precomputed `aOldest = A^n`, current hash `h`, byte ring buffer `p`, index `i`.
  - `NewRabinKarp(n)` / `NewRabinKarpConst(n,a)`: constructors; panic if `n <= 0`; precompute `aOldest` in O(n).
  - `RollByte(x byte)`: startup fills window; steady-state subtracts outgoing term `old*aOldest`, adds new byte, multiplies by `A`.
- **Dependencies:** No external imports; standalone arithmetic and slice/ring-buffer logic.
- **Integration role:** Alternative `Roller` implementation for same downstream consumers as `CyclicPoly`.
- **Risks/edge cases:**
  - Constructor panics on invalid `n`.
  - Arithmetic intentionally wraps `uint64`; collisions are possible (normal for rolling hashes).
  - Stateful object; reuse without reset can contaminate subsequent runs.
- **Study notes:**
  - Comment typo: “Robin-Karp” in constant comment, while type/function names use `RabinKarp`.
  - The recurrence multiplies after add/subtract, so hash sequence depends on exact operation order.

### `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/internal/hash/roller.go`
- **Purpose:** Defines shared rolling-hash interface and helper to compute all window hashes for a byte slice.
- **Important symbols/config:**
  - `type Roller interface { Len(); RollByte(byte) uint64 }`.
  - `Hashes(r Roller, p []byte) []uint64`: returns one hash per length-`Len()` window; returns `nil` when input shorter than window.
- **Dependencies:** Depends on any concrete type implementing `Roller` (e.g., Rabin-Karp, CyclicPoly).
- **Integration role:** Normalizes consumption of different rolling-hash algorithms by callers, likely in match-finding/indexing paths.
- **Risks/edge cases:**
  - Explicitly mutates `r` state; caller must not assume purity/reusability.
  - Not safe for concurrent use of the same roller instance.
- **Study notes:**
  - Warm-up step runs `n-1` bytes before first emitted hash.
  - Output length is `len(p)-n+1`, matching standard sliding-window count.

