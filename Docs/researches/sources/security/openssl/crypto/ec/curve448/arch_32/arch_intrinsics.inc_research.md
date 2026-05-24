# Research: sources/security/openssl/crypto/ec/curve448/arch_32/arch_intrinsics.inc

Source group: `group-026865-2123d522b85d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/openssl/crypto/ec/curve448/arch_32/arch_intrinsics.inc`

**Purpose**
- Defines minimal 32-bit architecture intrinsics/helpers used by Curve448 field code when building non-`__int128` paths.
- Provides a consistent interface for word size, zero-test, and widened multiplication.

**Important symbols / configuration**
- `ARCH_WORD_BITS 32`: selects 32-bit limb assumptions.
- `word_is_zero(a)`: mapped to `constant_time_is_zero_32(a)` for constant-time zero checks.
- `widemul(uint32_t a, uint32_t b) -> uint64_t`: safe widened multiply primitive.
- Include guard: `OSSL_CRYPTO_EC_CURVE448_ARCH_32_INTRINSICS_H`.
- IWYU hint: private include intended via `word.h`.

**Dependencies**
- `internal/constant_time.h` for constant-time predicate.
- Relies on `ossl_inline` and integer typedefs being provided by surrounding OpenSSL headers.

**Integration role**
- This is a low-level portability shim consumed by Curve448 field arithmetic code (`arch_32` backend), so higher-level EC operations can use uniform macros/functions without architecture-specific branching at call sites.

**Risks / caveats**
- Correctness and side-channel properties depend on `constant_time_is_zero_32` behavior.
- Any mismatch between assumed limb width (32) and actual backend use would break arithmetic invariants.

**Study notes**
- This file is intentionally tiny: it is an adaptation layer, not an algorithmic implementation.
- `widemul` is central to avoiding overflow when multiplying 28-bit limbs stored in `uint32_t`.


### FILE: `sources/security/openssl/crypto/ec/curve448/arch_32/f_impl32.c`

**Purpose**
- Implements Curve448 finite-field multiplication routines for 32-bit targets **without** native 128-bit integer support.
- Provides `ossl_gf_mul`, `ossl_gf_mulw_unsigned`, and `ossl_gf_sqr` on limb arrays.

**Important symbols / configuration**
- Compile-time split:
  - `#ifdef UINT128_MAX`: no implementation here (`NON_EMPTY_TRANSLATION_UNIT`) because another path handles 128-bit-capable builds.
  - `#else`: activates this 32-bit fallback implementation.
- Field representation assumptions:
  - 16 limbs (`a[0..15]`, `b[0..15]`, `c[0..15]` effectively used via indices).
  - `mask = (1 << 28) - 1`, indicating 28-bit limb packing.
- Key functions:
  - `ossl_gf_mul(...)`: full field multiply with carry propagation and wrap-around fold between low/high halves.
  - `ossl_gf_mulw_unsigned(...)`: multiply field element by a single 28-bit word (`assert(b <= mask)`).
  - `ossl_gf_sqr(...)`: currently alias to `ossl_gf_mul(as, as)`.

**Dependencies**
- `internal/e_os.h`, `openssl/macros.h`, `internal/numbers.h` for portability/config.
- `../field.h` for `gf_s`, `gf`, `RESTRICT`, and API declarations.
- `widemul(...)` from arch intrinsics layer (indirect dependency).
- `assert(...)` used for scalar bound check.

**Integration role**
- Core arithmetic backend for Curve448 on constrained/legacy compilers/architectures.
- Supplies primitive operations used by higher-level ECC routines (point ops/scalar multiplication) through shared field API.

**Risks / caveats**
- Arithmetic is tightly index/carry dependent; off-by-one or sign/carry mistakes would silently corrupt cryptographic results.
- `ossl_gf_sqr` is functionally correct but potentially slower than a dedicated squaring routine (comment notes this).
- `assert(b <= mask)` is debug-only in many builds; release safety relies on callers honoring preconditions.
- Uses data-dependent loop bounds on public loop indices, but no obvious secret-dependent branching here; still requires whole-pipeline side-channel review.

**Study notes**
- The algorithm uses split accumulators (`accum0/1/2`) and precomputed sums (`aa`, `bb`) to reduce multiply count and manage cross terms.
- Final normalization folds carries across limb groups (`c[8]`/`c[0]`, then into `c[9]`/`c[1]`), reflecting modulus/representation-specific reduction strategy.


