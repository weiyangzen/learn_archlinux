# Research: sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/crypto/scrypt/scrypt.go

Source group: `group-035012-a3ddd88ede08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/crypto/scrypt/scrypt.go`

**Purpose**
Implements the scrypt KDF (memory-hard password-based key derivation) in pure Go, following Percival’s design. Exposes a single public API, `Key(...)`, and internal primitives (`smix`, `blockMix`, `salsaXOR`) that perform the ROMix/Salsa20/8 core.

**Important symbols / configuration**
- `Key(password, salt []byte, N, r, p, keyLen int) ([]byte, error)`
  - Validates scrypt cost parameters.
  - Runs PBKDF2-SHA256 ერთხელ to expand input into blocks, applies `smix` per parallelization block, then PBKDF2-SHA256 again to produce final key.
- Parameter guards:
  - `N` must be power-of-two and `> 1`.
  - `r > 0`, `p > 0`.
  - Overflow/resource caps via checks like `uint64(r)*uint64(p) < 1<<30`, plus `maxInt`-based bounds.
- Internal core:
  - `smix` handles memory-hard mixing with arrays `v` and `xy`.
  - `blockMix` and `salsaXOR` implement Salsa20/8-based block transforms.
  - `integer` extracts the 64-bit index selector from the last block words.

**Dependencies**
- Stdlib: `crypto/sha256`, `encoding/binary`, `errors`, `math/bits`.
- External vendored package: `golang.org/x/crypto/pbkdf2`.

**Integration role**
This is a vendored cryptographic primitive under Podman test tooling dependencies. It provides deterministic scrypt derivation behavior without requiring external runtime libs, ensuring consistent key derivation semantics across environments.

**Risks / constraints**
- Security/performance sensitive: wrong `N/r/p` choices can make derivation too weak or too expensive.
- Large params can exhaust memory/CPU despite bounds; caller still controls practical workload.
- Side-channel hardening is not explicitly documented here; usage should avoid exposing secrets via higher-layer logic.
- Recommendation text is dated (“as of 2017”); operational parameter guidance should be revisited externally.

**Study notes**
- Data flow is: `PBKDF2(password,salt) -> p blocks -> smix each block -> PBKDF2(password,mixedBlocks)`.
- Memory hardness comes from repeatedly filling and indexing `v` (`32*N*r` `uint32`s).
- `salsaXOR` is hot-path arithmetic/rotation code; correctness depends on exact word ordering and little-endian conversion in `smix`.

