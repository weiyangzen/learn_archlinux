# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/scrypt/scrypt.go

Source group: `group-037609-8556f059abc9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/scrypt/scrypt.go`

**Purpose**
- Implements the `scrypt` KDF (memory-hard password-based key derivation) per Percival’s design.
- Exposes one public API: `Key(password, salt, N, r, p, keyLen)`.

**Important Symbols / Configuration**
- `Key(...)`:
  - Validates `N` (`>1`, power of 2), `r>0`, `p>0`.
  - Enforces overflow/safety bounds: `r*p < 2^30` plus `maxInt`-based checks to avoid allocation/index overflow.
  - Workflow:
    1. `B = PBKDF2-SHA256(password, salt, iter=1, len=p*128*r)`
    2. Run `smix` on each parallel block (`p` times)
    3. Final `PBKDF2-SHA256(password, B, iter=1, len=keyLen)`
- Core internals:
  - `salsaXOR`: Salsa20/8 core rounds (`bits.RotateLeft32`), updates chaining state.
  - `blockMix`: ROMix block transform over `2r` blocks.
  - `smix`: memory-hard loop using large array `v` and scratch `xy`.
  - `integer`: extracts 64-bit selector from tail block for `v` indexing.
- Memory sizing:
  - `xy := make([]uint32, 64*r)`
  - `v := make([]uint32, 32*N*r)` (dominant memory cost).

**Dependencies**
- Stdlib: `crypto/sha256`, `encoding/binary`, `errors`, `math/bits`.
- External vendored dependency: `golang.org/x/crypto/pbkdf2`.

**Integration Role**
- Vendored crypto primitive likely used by higher-level auth/secret-handling code in Skopeo/container tooling.
- This file is low-level and deterministic; callers are responsible for choosing safe `N/r/p`, salt generation, and key usage/storage policy.

**Risks / Gotchas**
- Parameter misuse risk:
  - Too-small `N/r/p` weakens brute-force resistance.
  - Very large values can cause high latency/memory pressure or DoS if user-controlled.
- Commented “recommended parameters as of 2017” is historically useful but not current guidance.
- `pbkdf2` iteration count is `1` by design in scrypt construction; should not be “optimized” without understanding spec.
- Large allocations (`v`) can be expensive in constrained runtimes.

**Study Notes**
- Read flow as: `Key -> smix -> blockMix -> salsaXOR`.
- Map variables to scrypt paper terms:
  - `N` = CPU/memory cost
  - `r` = block size
  - `p` = parallelization
- The two-phase `smix` loop (fill `v`, then randomly mix from `v`) is the core memory-hard property.

