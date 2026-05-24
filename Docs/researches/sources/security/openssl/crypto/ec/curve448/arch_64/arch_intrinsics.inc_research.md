# Research: sources/security/openssl/crypto/ec/curve448/arch_64/arch_intrinsics.inc

Source group: `group-026866-47bf6d0de37d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/ec/curve448/arch_64/arch_intrinsics.inc`

**Purpose**
- Defines 64-bit architecture intrinsics/helpers used by Curve448 field arithmetic code.
- Provides a thin abstraction so higher-level field code can call `widemul()` and word tests without embedding compiler/arch details.

**Important symbols / configuration**
- `ARCH_WORD_BITS 64`: declares word size assumption for this backend.
- `word_is_zero(a)`: mapped to `constant_time_is_zero_64(a)` for constant-time zero check.
- `widemul(uint64_t a, uint64_t b) -> uint128_t`: performs full-width 64x64 multiply.

**Dependencies**
- `<stdint.h>` for fixed-width integer types.
- `"internal/constant_time.h"` for side-channel-safe zero checking.
- Relies on `uint128_t` and `ossl_inline` being defined by surrounding OpenSSL headers/platform setup.

**Integration role**
- Included by architecture-specific field implementation (`f_impl64.c` path family) via Curve448 internal headers.
- Centralizes primitive ops so arithmetic routines stay portable across OpenSSL’s internal arch backends.

**Risks / constraints**
- Hard requirement on 64-bit word model and working 128-bit intermediate type support in consumers.
- Misconfiguration of `uint128_t` on toolchains would break arithmetic correctness/performance.

**Study notes**
- This file is intentionally minimal: it is a backend contract layer, not algorithm logic.
- Constant-time primitive mapping here is security-relevant even though the file is small.

---

### `sources/security/openssl/crypto/ec/curve448/arch_64/f_impl64.c`

**Purpose**
- Implements core Curve448 finite-field arithmetic for 64-bit targets with 128-bit intermediates:
  - `ossl_gf_mul` (field multiply),
  - `ossl_gf_mulw_unsigned` (multiply by small unsigned word),
  - `ossl_gf_sqr` (field square).
- Uses limb-based arithmetic with carry propagation optimized for this backend.

**Important symbols / configuration**
- Build gate: `#ifndef UINT128_MAX ... NON_EMPTY_TRANSLATION_UNIT ... #else`  
  - If compiler lacks 128-bit integer support, this backend is effectively disabled.
- Limb/carry constants:
  - `mask = (1ULL << 56) - 1` indicates 56-bit limb packing.
- Internal temporaries:
  - `accum0/accum1/accum2` (`uint128_t`) hold wide partial sums and carries.
  - Local arrays `aa`, `bb`, `bbb` in multiply precompute limb sums to reduce repeated work (Karatsuba-like structure).

**Dependencies**
- `"internal/e_os.h"`, `<openssl/macros.h>`, `"internal/numbers.h"` for platform/compiler feature setup.
- `"../field.h"` for `gf`, `gf_s`, limb layout, and API contract.
- `widemul()` from arch intrinsics layer.

**Integration role**
- Backend implementation of field ops used by higher Curve448 point/scalar routines.
- Performance-critical and correctness-critical: this is on the hot path for ECC operations in OpenSSL.

**Risks / constraints**
- Correctness is sensitive to limb bounds/carry discipline; small changes can silently corrupt field math.
- Tight coupling to 56-bit limb representation and expected normalization behavior from surrounding code.
- Constant-time behavior depends on arithmetic/dataflow staying branchless with fixed memory access patterns.
- Portability risk: assumes efficient/valid `uint128_t` semantics and specific compiler behavior.

**Study notes**
- `ossl_gf_mul`: combines cross terms via split low/high halves (`a[0..3]`, `a[4..7]`) and post-folds carries into limbs `c[0..5]`.
- `ossl_gf_mulw_unsigned`: streamlined scalar multiply with dual accumulators for low/high halves.
- `ossl_gf_sqr`: manually expanded square exploiting symmetry (doubling mixed terms), with staged carry reductions (`>>55`, then `>>56`) for stability.
- Comment about clang vectorization hints that performance tuning was compiler-observed, not purely algebraic.

