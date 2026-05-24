# Research: sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/math/integer.go

Source group: `group-033091-e6013cf14106`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/math/integer.go`

### Purpose
Utility for power-of-two normalization: compute the smallest `2^k >= n`, returning both `N` and `k`.

### Important Symbols / Behavior
- `NextPow2(n uint) (N uint, k uint)`
  - Fast path when `n` is already a power of two (`bits.OnesCount(n) == 1`): returns `N=n`, `k=TrailingZeros(n)`.
  - Otherwise uses `k=bits.Len(n)` and `N=1<<k`.

### Dependencies
- Standard library `math/bits` only.

### Integration Role
- Likely used by crypto/math code that needs radix sizing, table lengths, or chunk widths aligned to powers of two.

### Risks / Edge Cases
- `n=0` is not handled specially; current logic returns `N=1, k=0` (may or may not match caller expectations).
- `uint` width is platform-dependent; shift behavior assumes `k` within word size.
- Comment says “greater than n,” but implementation is actually “greater than or equal to n.”

### Study Notes
- Good example of branch-on-popcount optimization.
- Check downstream callers for `n==0` assumptions and strict `>` vs `>=` semantics.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/math/primes.go`

### Purpose
Safe-prime testing and generation helpers for cryptographic parameter construction.

### Important Symbols / Behavior
- `IsSafePrime(p *big.Int) bool`
  - Tests `p` and `q=(p>>1)` via `ProbablyPrime(20)`.
  - Intended for candidate validation, not adversarially crafted numbers (explicitly documented).
- `SafePrime(random io.Reader, bits int) (*big.Int, error)`
  - Repeatedly samples `q` as `(bits-1)`-bit prime using `rand.Prime`.
  - Forms `p=2q+1`, accepts if `p.ProbablyPrime(20)`.

### Dependencies
- `crypto/rand` (for prime sampling),
- `io` (entropy source abstraction),
- `math/big`.

### Integration Role
- Supplies safe-prime material for protocols/groups where `p=2q+1` is required (e.g., finite-field constructions, subgroup-safe settings).

### Risks / Edge Cases
- No explicit input guard for `bits < 2` in code; relies on `rand.Prime` error path (matches comment intent but indirectly).
- `ProbablyPrime(20)` is probabilistic; acceptable for normal crypto generation, not proof-level primality.
- Loop is unbounded until success; expected but can be slow for large sizes or weak RNG source.

### Study Notes
- Entropy source is injectable (`io.Reader`), which is useful for deterministic tests and custom RNG plumbing.
- Review callers for required certainty level and whether adversarial primality resistance is needed.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/math/wnaf.go`

### Purpose
Implements signed recodings of big integers for efficient exponentiation/scalar multiplication (windowed signed-digit and windowed NAF forms).

### Important Symbols / Behavior
- `SignedDigit(n *big.Int, w, l uint) []int32`
  - Preconditions enforced by `panic`:
    - `n` must be positive odd,
    - `1 < w < 32`,
    - `bitlen(n) <= l`.
  - Produces digits over stride `(w-1)` with odd signed values in bounded range.
  - Output length is `ceil(l/(w-1)) + 1` (extra carry slot).
- `OmegaNAF(n *big.Int, w uint) []int32`
  - Preconditions via `panic`: `n >= 0`, `1 < w < 32`.
  - Produces width-`w` NAF digits such that `n = Σ L[i]·2^i`.
  - Nonzero digits are sparse and odd, reducing additions in scalar ops.

### Dependencies
- Standard `math/big` only.

### Integration Role
- Core helper for ECC/finite-group arithmetic pipelines that use window methods to reduce operation count and improve regularity/performance.

### Risks / Edge Cases
- Panic-based contract violations: unsafe for untrusted/direct external inputs unless callers sanitize first.
- Accesses `k.Bits()[0]`; safe under maintained invariants (positive odd when used), but tightly coupled to loop logic.
- `w < 32` likely chosen to keep digit packing in `int32`; changing this would require type/range redesign.
- Side-channel posture depends on callers/usage; recoding itself includes data-dependent branches.

### Study Notes
- References in comments map directly to known recoding algorithms; useful for validating correctness against literature.
- Compare `SignedDigit` vs `OmegaNAF` usage sites: first uses block stride `(w-1)`, second bit-by-bit NAF with sparse nonzeros.

