# Research: sources/security/openssl/crypto/ec/ecp_nistp224.c

Source group: `group-026859-e7faca0680d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/openssl/crypto/ec/ecp_nistp224.c`

- **Purpose**
  - 64-bit specialized EC backend for NIST P-224: field arithmetic, Jacobian point ops, scalar multiplication, and OpenSSL `EC_METHOD` wiring.
  - Implements fast `points_mul` with generator precomputation and mixed multi-point multiplication.

- **Important symbols / configuration**
  - Types: `felem` (4x64 with 56-bit spacing), `widefelem` (7x128), `felem_bytearray[28]`.
  - Constants: `nistp224_curve_params`, static base table `gmul[2][16][3]`.
  - Core ops: `felem_reduce`, `felem_contract`, `felem_inv`, `point_double`, `point_add`, `batch_mul`, `select_point`.
  - OpenSSL hooks: `EC_GFp_nistp224_method`, `ossl_ec_GFp_nistp224_points_mul`, `ossl_ec_GFp_nistp224_precompute_mult`.
  - Build constraint: requires `INT128_MAX` (compiler 128-bit integer support).

- **Dependencies**
  - OpenSSL internals: `ec_local.h`, BIGNUM conversion APIs (`BN_bn2lebinpad`, `BN_lebin2bn`, `BN_nnmod`), error plumbing (`ERR_raise`), precomp macros (`SETPRECOMP`, `HAVEPRECOMP`), refcount APIs.
  - Uses `ossl_ec_GFp_nistp_recode_scalar_bits` and `ossl_ec_GFp_nistp_points_make_affine_internal`.

- **Integration role**
  - Plugs curve-specific arithmetic into generic EC framework through `EC_METHOD`.
  - Validates curve params before enabling this optimized path and sets `group->field_mod_func = BN_nist_mod_224`.
  - Supplies precompute lifecycle (`*_pre_comp_new/dup/free`, `*_precompute_mult`, `*_have_precompute_mult`).

- **Risks / caveats**
  - Not fully constant-time in `point_add` equality branch (documented as unreachable in normal single-scalar ECDH/ECDSA flow).
  - Little-endian and unaligned limb loads (`limb_aX`) are assumed.
  - “Unusual” scalar inputs (negative or oversized) go through modular reduction path explicitly noted as not guaranteed constant-time.
  - Arithmetic correctness relies on strict limb-bound invariants stated in comments.

- **Study notes**
  - Good reference for 56-bit-limb reduction strategy for pseudo-Mersenne-like prime `2^224 - 2^96 + 1`.
  - Notable nuance: `felem_is_zero()` returns `0/1` style truth, so equality mask logic differs from p256/p521 patterns.
  - `batch_mul` interleaves generator-window additions with signed-digit recoded additions for arbitrary points.

---

### FILE: `sources/security/openssl/crypto/ec/ecp_nistp256.c`

- **Purpose**
  - 64-bit optimized backend for NIST P-256 with custom field representation and high-performance scalar multiplication.
  - Provides curve-specific `EC_METHOD` plus precompute support for base-point acceleration.

- **Important symbols / configuration**
  - Field representations: `smallfelem` (4x64), `felem` (4x128 overlapping), `longfelem` (8x128).
  - Constants: `kPrime`, `nistp256_curve_params`, `gmul[2][16][3]`.
  - Core ops: `felem_shrink`, `felem_reduce`, `felem_contract`, `felem_inv`, `point_double`, `point_add`, `batch_mul`.
  - Hook entry points: `EC_GFp_nistp256_method`, `ossl_ec_GFp_nistp256_points_mul`, `ossl_ec_GFp_nistp256_precompute_mult`.
  - Build constraint: `#ifndef INT128_MAX` hard error.

- **Dependencies**
  - OpenSSL EC/BN internals and same support utilities as p224 (error handling, scalar recoding, affine batch inversion helper, precomp/refcount macros).
  - Uses `BN_nist_mod_256` via `group->field_mod_func`.

- **Integration role**
  - Registers P-256 optimized routines for scalar multiplication while leaving many generic point ops to `ossl_ec_GFp_simple_*`.
  - Verifies supplied `(p,a,b)` against hardcoded curve parameters before enabling backend.
  - Maintains custom precompute object (`NISTP256_PRE_COMP`) and allows fallback to built-in static `gmul`.

- **Risks / caveats**
  - Same documented non-constant-time equality branch in point addition.
  - Endianness-sensitive serialization helpers (`bin32_to_felem`, direct `u64*` casts).
  - Correctness depends on many range assumptions documented per function; refactors must preserve bounds.
  - Scalar fallback reduction path for out-of-range inputs is noted as not guaranteed constant-time.

- **Study notes**
  - Distinctive split between `smallfelem` and larger overlapping `felem` gives cheaper mul/square while controlling carry growth.
  - `batch_mul` structure mirrors p224 but with 256-bit schedule (extra generator windows at +32/+64/+96... offsets).
  - Useful comparison baseline for p384 redesign: p256 has denser custom carry logic (`felem_shrink/contract`) and more typed intermediate layers.

---

### FILE: `sources/security/openssl/crypto/ec/ecp_nistp384.c`

- **Purpose**
  - NIST P-384 backend using 56-bit limb layout (7 limbs), modeled after nistp224/nistp521 structure.
  - Implements field math, Jacobian point arithmetic, windowed scalar multiplication, and OpenSSL `EC_METHOD` integration.

- **Important symbols / configuration**
  - Types: `felem[7]` (64-bit limbs), `widefelem[13]` (128-bit limbs), `felem_bytearray[48]`.
  - Constants: `nistp384_curve_params`, base table `gmul[16][3]`, `bottom56bits`.
  - Arithmetic core: `felem_square_ref`, `felem_mul_ref`, `felem_reduce_ref`, `felem_contract`, `felem_inv`.
  - Optional asm path (`ECP_NISTP384_ASM`): function-pointer dispatch (`felem_square_p`, etc.), PPC capability selection in `felem_select`.
  - Main hooks: `ossl_ec_GFp_nistp384_method`, `ossl_ec_GFp_nistp384_points_mul`, `ossl_ec_GFp_nistp384_precompute_mult`.

- **Dependencies**
  - OpenSSL EC/BIGNUM internals, refcount/precomp macros, scalar recoding, and affine conversion helper.
  - Platform checks via `<openssl/e_os2.h>` and optional `arch/ppc_arch.h` when asm enabled.
  - Sets `group->field_mod_func = BN_nist_mod_384` after curve validation.

- **Integration role**
  - Supplies the P-384-specific multiply/precompute engine while reusing generic EC simple methods for many other ops.
  - Precompute object (`NISTP384_PRE_COMP`) stores 16 generator points (single table, unlike p224/p256 two-table layout).
  - Supports fallback from dynamic precompute to static `gmul` when generator is standard.

- **Risks / caveats**
  - Point-add equality branch is data-dependent and explicitly not constant-time (same rationale as other nistp files).
  - Serialization helpers assume little-endian memory layout and use unaligned reads/writes.
  - Extensive borrow/carry math and telescopic “add 0 mod p” constants are fragile to modification.
  - ASM dispatch mutates global function pointers at runtime; behavior is intended but worth thread-safety review during audits.

- **Study notes**
  - Reduction is well-documented in 3 elimination phases exploiting `p = 2^384 - 2^128 - 2^96 + 2^32 - 1`.
  - Generator scalar path uses 95-bit spacing windows (2^95/2^190/2^285), unlike p224/p256 dual-table strategy.
  - Good modern reference (2023+) for portable C + optional architecture acceleration pattern in OpenSSL EC backends.

