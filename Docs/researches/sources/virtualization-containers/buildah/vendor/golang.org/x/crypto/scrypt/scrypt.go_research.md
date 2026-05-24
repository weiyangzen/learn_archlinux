# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/scrypt/scrypt.go

Source group: `group-028081-d8b9a71fdfee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/scrypt/scrypt.go`

**Purpose**
- Implements the scrypt KDF (memory-hard password-based key derivation) per Percival’s paper.
- Exposes `Key(...)` as the public API to derive cryptographic keys from `password + salt + cost params`.

**Important symbols / configuration**
- `Key(password, salt []byte, N, r, p, keyLen int) ([]byte, error)`
  - Validates scrypt parameters:
    - `N` must be power-of-two and `> 1`.
    - `r`, `p` must be positive.
    - Overflow / size guards: `r*p < 2^30` and additional `maxInt`-based bounds.
  - Workflow:
    1. `pbkdf2.Key(..., iter=1, dkLen=p*128*r, sha256.New)` to initialize blocks.
    2. Runs `smix` per parallelization block (`p` times).
    3. Final `pbkdf2.Key(..., iter=1, dkLen=keyLen, sha256.New)` for output key.
- Core internal routines:
  - `smix`: ROMix-like memory-hard mixing loop.
  - `blockMix`: applies Salsa20/8-based mixing on 2r blocks.
  - `salsaXOR`: Salsa20/8 round function over 16 `uint32` words.
  - `integer`: extracts index material from block tail.
  - `blockCopy`, `blockXOR`: hot-path helpers.
- `maxInt` used to prevent int overflow in slice sizing / arithmetic.

**Dependencies**
- Stdlib: `crypto/sha256`, `encoding/binary`, `errors`, `math/bits`.
- External vendored dependency: `golang.org/x/crypto/pbkdf2`.

**Integration role**
- Vendored cryptographic primitive inside Buildah’s source tree; likely consumed indirectly by higher-level auth/secret handling code needing password-based key derivation.
- Self-contained implementation with one exported entrypoint (`Key`), making it easy for callers while isolating algorithm internals.

**Risks / caveats**
- Parameter misuse risk: weak `N/r/p` choices reduce security; this file only enforces validity, not policy strength.
- Resource exhaustion risk at high parameters (memory/time) is partly bounded by checks but still caller-controlled.
- Commented “recommended parameters as of 2017” may be stale for current hardware/security baselines.
- Side-channel hardening is not explicitly documented here; usage context should avoid exposing sensitive timing/error behavior.

**Study notes**
- Data layout is optimized for performance: `uint32` arrays, little-endian packing, in-place transforms.
- `smix` alternates between `x`/`y` buffers and stores full history in `v` (the memory-hard component).
- Two PBKDF2 invocations with iteration count `1` are intentional in scrypt design (not a typo).

