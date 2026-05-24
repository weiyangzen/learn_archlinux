# Research: sources/virtualization-containers/podman/vendor/github.com/ulikunitz/xz/internal/hash/cyclic_poly.go

Source group: `group-035510-fa162d4da23a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/ulikunitz/xz/internal/hash/cyclic_poly.go`
- **Purpose**: Implements `CyclicPoly`, a byte-wise cyclic polynomial rolling hash over a fixed window size `n`.
- **Important symbols/config**:
  - `type CyclicPoly { h uint64; p []uint64; i int }`: state (`h` current hash, `p` ring buffer of per-byte mapped values, `i` eviction index).
  - `ror(x, s)`: 64-bit rotate-right primitive.
  - `NewCyclicPoly(n)`: requires `n >= 1`, otherwise panics.
  - `RollByte(x)`: warm-up path until buffer full, then true rolling path that removes oldest contribution via `ror(old, n-1)`.
  - `var hash [256]uint64`: fixed lookup mapping byte -> 64-bit value.
- **Dependencies**: Internal-only; depends on package-level `hash` lookup table and basic integer ops. No external imports.
- **Integration role**: One of the `Roller` implementations used by `Hashes(...)` and likely by LZ-style dictionary match indexing in xz/lzma internals.
- **Risks/edge cases**:
  - Constructor panic on invalid `n`.
  - Uses `uint(cap(r.p)-1)` as rotation count; safe because warm-up guarantees full buffer before this path.
  - Collisions are expected in rolling hashes; not cryptographic.
- **Study notes**: Update rule is effectively “rotate current hash, xor-in new symbol, xor-out rotated oldest symbol,” with ring-buffered symbol history.

---

### `sources/virtualization-containers/podman/vendor/github.com/ulikunitz/xz/internal/hash/doc.go`
- **Purpose**: Package-level documentation for `hash`.
- **Important symbols/config**: States package provides rolling hashes and currently includes Rabin-Karp and cyclic polynomial variants.
- **Dependencies**: None (doc-only).
- **Integration role**: Defines conceptual contract: rolling hashes maintain positions of `n`-byte sequences in dictionary buffers.
- **Risks/edge cases**: Minimal; comment text references “Hashes method” (implemented as package function `Hashes` in `roller.go`).
- **Study notes**: Confirms intended use is substring/window tracking for compression structures, not general hashing.

---

### `sources/virtualization-containers/podman/vendor/github.com/ulikunitz/xz/internal/hash/rabin_karp.go`
- **Purpose**: Implements `RabinKarp`, another fixed-window rolling hash.
- **Important symbols/config**:
  - `const A = 0x97b548add41d5da1`: default multiplier (“random prime” per comment).
  - `type RabinKarp { A, aOldest, h, p, i }`.
  - `NewRabinKarp(n)` / `NewRabinKarpConst(n, a)`: require `n > 0`, otherwise panic.
  - `aOldest = a^n` precomputed in O(n) loop for outgoing-byte removal.
  - `RollByte(x)`: update formula with subtraction of oldest weighted byte once window is full.
- **Dependencies**: No imports; arithmetic in `uint64` modulo `2^64` by overflow semantics.
- **Integration role**: Alternative `Roller` backend; interchangeable with `CyclicPoly` through interface usage.
- **Risks/edge cases**:
  - Panics on invalid window length.
  - Hash arithmetic overflows by design; portability relies on Go’s defined unsigned wraparound.
  - Collision behavior and parameter quality (`A`) affect match-distribution quality.
- **Study notes**: Formula aligns with polynomial rolling hash where each step multiplies by `A`; outgoing byte removal uses precomputed `A^n`.

---

### `sources/virtualization-containers/podman/vendor/github.com/ulikunitz/xz/internal/hash/roller.go`
- **Purpose**: Defines abstraction and helper to compute all rolling hashes over a byte slice.
- **Important symbols/config**:
  - `type Roller interface { Len(); RollByte(byte) }`.
  - `Hashes(r, p)`: returns `nil` when `len(p) < r.Len()`, else returns `len(p)-n+1` hashes.
  - Warm-up: feeds first `n-1` bytes before recording first hash.
- **Dependencies**: Depends only on `Roller` implementations (`RabinKarp`, `CyclicPoly`, or others).
- **Integration role**: Common adapter to run a rolling hash over full input stream/window sequence.
- **Risks/edge cases**:
  - **Stateful side effect**: mutates roller state; callers must reinitialize for independent runs.
  - Assumes `r.Len()` is stable and meaningful; malformed implementations could break behavior.
- **Study notes**: Clean separation of algorithm vs traversal logic; makes benchmarking/swapping hash strategies straightforward.

