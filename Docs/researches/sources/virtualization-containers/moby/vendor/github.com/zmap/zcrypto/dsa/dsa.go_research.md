# Research: sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/dsa/dsa.go

Source group: `group-034065-77713b8b41d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/dsa/dsa.go`

**Purpose**
Implements legacy DSA primitives in Go: parameter generation, key generation, signing, and verification, aligned mostly with FIPS 186-3 behavior. This is vendored crypto code with explicit warnings that DSA is legacy and not constant-time.

**Important symbols / configuration**
- `type Parameters { P, Q, G *big.Int }`: shared DSA domain parameters.
- `type PublicKey { Parameters; Y *big.Int }`, `type PrivateKey { PublicKey; X *big.Int }`.
- `ErrInvalidPublicKey`: returned for structurally invalid/degenerate key material.
- `type ParameterSizes` and constants:
  - `L1024N160`, `L2048N224`, `L2048N256`, `L3072N256`.
- `numMRTests = 64`: Miller-Rabin rounds for primality checks (conservative FIPS-table choice).

**Core flow**
- `GenerateParameters(...)`:
  - Chooses `(L,N)` from `ParameterSizes`.
  - Randomly samples prime `q` (`N` bits), then finds prime `p` (`L` bits) with `p ≡ 1 (mod q)`.
  - Derives generator `g = h^((p-1)/q) mod p` with `h` incremented from 2 until `g != 1`.
- `GenerateKey(...)`:
  - Samples private `x` with `0 < x < q`.
  - Computes public `y = g^x mod p`.
- `Sign(...)`:
  - Validates positive key params and `Q` bitlen multiple of 8.
  - Samples per-signature nonce `k` in `(0, q)`, computes `k^{-1}` via `fermatInverse`.
  - Computes `r = (g^k mod p) mod q`, `s = k^{-1}(H(m)+xr) mod q`.
  - Retries up to 10 times if `r`/`s` become zero; then fails with `ErrInvalidPublicKey`.
- `Verify(...)`:
  - Checks ranges for `r,s`.
  - Computes `w = s^{-1} mod q`, `u1 = H(m)w mod q`, `u2 = rw mod q`.
  - Valid if `((g^u1 * y^u2) mod p mod q) == r`.

**Dependencies**
- Standard: `errors`, `io`, `math/big`.
- Internal: `github.com/zmap/zcrypto/internal/randutil` (`MaybeReadByte` entropy/read-side-channel hardening pattern used by Go crypto code).

**Integration role**
- Provides DSA support inside vendored `zcrypto` in the Moby tree, likely for parsing/validating/signing legacy certificates/keys in scanning or compatibility paths.
- Exposes pure-Go API surface similar to `crypto/dsa`, so higher layers can call it without cgo/external crypto libs.

**Risks / caveats**
- Not constant-time; unsuitable for high-assurance side-channel-sensitive contexts.
- DSA is deprecated/legacy; modern recommendation is Ed25519/ECDSA.
- `GenerateParameters` is expensive and may block for seconds.
- Caller must handle hash truncation to subgroup byte length; functions do not enforce it.
- Security critically depends on nonce randomness in `Sign`; weak RNG leaks `X`.
- Attacker-controlled malformed keys may induce heavy CPU work (`Sign` warning).

**Study notes**
- Good reference for textbook DSA math mapped to `math/big`.
- Pay attention to `Q`-bitlen multiple-of-8 checks; they gate byte-sampling assumptions.
- `fermatInverse` is used in `Sign`, while `Verify` uses `ModInverse`; this asymmetry is intentional per comments but still bounded by non-constant-time big-int internals.

