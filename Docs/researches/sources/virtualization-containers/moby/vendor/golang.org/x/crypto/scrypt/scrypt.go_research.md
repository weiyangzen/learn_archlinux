# Research: sources/virtualization-containers/moby/vendor/golang.org/x/crypto/scrypt/scrypt.go

Source group: `group-034254-f5506b2c86e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/scrypt/scrypt.go`

**Purpose**
- Implements the `scrypt` KDF in Go (Percival paper), producing memory-hard derived keys from `password + salt`.
- Exposes a single public API: `Key(password, salt []byte, N, r, p, keyLen int) ([]byte, error)`.

**Important symbols / configuration**
- `Key(...)`: validates parameters, runs initial PBKDF2 expansion, applies `smix` `p` times, then final PBKDF2 to `keyLen`.
- Cost parameters:
- `N`: CPU/memory cost, must be power of two and `>1`.
- `r`: block size parameter.
- `p`: parallelization parameter.
- Bounds checks prevent overflow and unsafe allocation (`r*p < 2^30`, plus `maxInt`-based guards).
- Core internals:
- `salsaXOR`: Salsa20/8 core round function over 16 `uint32` words.
- `blockMix`, `smix`: ROMix-style mixing and memory-hard loop.
- `integer`: extracts selector word for indexed lookup in `V`.
- Scratch/state:
- `xy := make([]uint32, 64*r)`, `v := make([]uint32, 32*N*r)`, showing dominant memory pressure from `v`.

**Dependencies**
- Standard library: `crypto/sha256`, `encoding/binary`, `errors`, `math/bits`.
- External vendored dependency: `golang.org/x/crypto/pbkdf2`.
- Uses PBKDF2-HMAC-SHA256 with iteration count `1` (as per scrypt construction stage, not for standalone PBKDF2 hardening).

**Integration role**
- Vendored under Moby’s `vendor/` tree, so callers elsewhere in repo can derive password-based keys using a well-known memory-hard KDF without external runtime dependency resolution.
- Likely used for credential/key wrapping flows that need stronger GPU/ASIC resistance than plain PBKDF2.

**Risks / caveats**
- Parameter misuse risk: low `N/r/p` weakens security; comments include old “as of 2017” guidance that may be stale.
- Resource exhaustion risk: large valid parameters still allocate large `v`/`xy` buffers; caller should enforce policy limits.
- Timing/perf sensitivity: `p` loop is serial in this implementation; “parallelization parameter” is algorithmic, not goroutine-parallel execution here.
- Side-channel hardening is not explicit in this file; relies on algorithm design and Go implementation properties.

**Study notes**
- Good file to trace scrypt flow end-to-end: `PBKDF2 -> smix(ROMix with Salsa20/8) -> PBKDF2`.
- Indexing math (`R := 32*r`, 128-byte blocks) is central to understanding memory layout correctness.
- Overflow guards in `Key` are security-critical defensive coding, not just input hygiene.

