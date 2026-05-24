# Research: sources/virtualization-containers/podman/vendor/golang.org/x/crypto/scrypt/scrypt.go

Source group: `group-035811-af194cffef5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/scrypt/scrypt.go`

**Purpose**
Implements the scrypt KDF in pure Go (RFC/paper-style flow): PBKDF2-HMAC-SHA256 prehash -> memory-hard `smix` loops -> PBKDF2-HMAC-SHA256 final key expansion. This is the core password-to-key derivation primitive used when callers need brute-force resistance via CPU+RAM cost.

**Important symbols and configuration**
- `Key(password, salt []byte, N, r, p, keyLen int) ([]byte, error)`: public entry point.
- Parameter guards in `Key`:
  - `N` must be `>1` and power-of-two.
  - `r`, `p` must be `>0`.
  - overflow/sizing checks: `r*p < 2^30` plus `maxInt`-based bounds to prevent allocation/index overflow.
- Working buffers:
  - `xy := make([]uint32, 64*r)` scratch for two `R`-sized blocks.
  - `v := make([]uint32, 32*N*r)` large memory matrix enforcing memory hardness.
- Core internal pipeline:
  - `smix` does ROMix-like expansion and mixing.
  - `blockMix` + `salsaXOR` provide Salsa20/8-based block transform.
  - `integer` extracts 64-bit selector for indexed reads (`& (N-1)`), relying on power-of-two `N`.

**Dependencies**
- Stdlib: `crypto/sha256`, `encoding/binary`, `errors`, `math/bits`.
- External vendored package: `golang.org/x/crypto/pbkdf2`.
- No OS/syscall dependencies; deterministic CPU/memory algorithm.

**Integration role**
- Vendored crypto building block in Podman dependency tree; likely consumed indirectly by auth/credential/encryption-related code needing password KDF.
- This file is self-contained algorithm logic; upstream callers only interact through `Key(...)`.

**Risks and edge considerations**
- Resource exhaustion risk if callers choose high `N/r/p`; function validates bounds but still allows intentionally expensive settings.
- Commented “recommended parameters as of 2017” are stale guidance; operational security depends on caller choosing modern costs.
- Timing/throughput variability under heavy load can affect service latency if used on request path.
- `v` allocation size scales as `O(N*r)`; large inputs can trigger GC pressure or OOM.

**Study notes**
- The `smix` loop alternates between `x` and `y` buffers to reduce copying and match scrypt’s sequential memory-hard structure.
- `salsaXOR` is manually unrolled for performance and avoids extra allocations.
- Two PBKDF2 calls both use iteration count `1`; the hardness comes from `smix`, not PBKDF2 rounds.
- Power-of-two `N` is functionally required for fast masked indexing in the second `smix` phase.

