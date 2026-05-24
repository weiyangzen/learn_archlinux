# Research: sources/security/openssl/crypto/ec/curve448/curve448_tables.c

Source group: `group-026864-d1785f9001e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/ec/curve448/curve448.c`
- **Purpose:** Core Curve448/X448/Ed448 point arithmetic and encoding glue: point ops, fixed-base scalar mul, variable-time double-scalar mul (verify path), X448 ladder, and EdDSA/X448 conversion helpers.
- **Important symbols/configuration:** `COFACTOR=4`, `EDWARDS_D=-39081`, `TWISTED_D`, WNAF bits (`C448_WNAF_FIXED_TABLE_BITS=5`, `C448_WNAF_VAR_TABLE_BITS=3`), `precomputed_scalarmul_adjustment`, `ossl_curve448_point_identity`.
- **Dependencies:** `field.h`/`word.h` finite-field primitives, `point_448.h` types/APIs, `ed448.h` encoding constants, `curve448_tables.c` exported tables (`ossl_curve448_precomputed_base`, `ossl_curve448_wnaf_base`), OpenSSL cleanse/constant-time helpers.
- **Integration role:** Main engine behind public wrappers `ossl_x448`, `ossl_x448_public_from_private`, plus internal primitives used by Ed448 signing/verification and key conversion.
- **Risks:** Mixing constant-time and variable-time paths (`ossl_curve448_base_double_scalarmul_non_secret` is intentionally variable-time), subtle cofactor/ratio handling (`*_mul_by_ratio_*`), correctness sensitivity in isogeny transforms and conditional negation, and reliance on complete zeroization discipline.
- **Study notes:** Follow three flows: (1) RFC7748 ladder in `ossl_x448_int`, (2) fixed-base comb multiplication in `ossl_curve448_precomputed_scalarmul`, (3) wNAF recoding + double-scalar in verification helper.

## `sources/security/openssl/crypto/ec/curve448/curve448_local.h`
- **Purpose:** Minimal internal include bridge for Curve448 internals.
- **Important symbols/configuration:** Include guard only; includes `curve448utils.h`.
- **Dependencies:** `curve448utils.h`.
- **Integration role:** Centralizes internal include boundary for files in this submodule.
- **Risks:** Very low; mostly organizational.
- **Study notes:** Useful as a marker for “internal-only” curve448 compilation units.

## `sources/security/openssl/crypto/ec/curve448/curve448_tables.c`
- **Purpose:** Stores large precomputed constants for fast fixed-base scalar multiplication and base wNAF table.
- **Important symbols/configuration:** `curve448_precomputed_base_table`, `curve448_wnaf_base_table[32]`, exported pointers `ossl_curve448_precomputed_base`, `ossl_curve448_wnaf_base`.
- **Dependencies:** `field.h` (`FIELD_LITERAL` encoding), `point_448.h` table types.
- **Integration role:** Performance-critical data provider consumed by `ossl_curve448_precomputed_scalarmul` and `ossl_curve448_base_double_scalarmul_non_secret`.
- **Risks:** Any table corruption or generation mismatch breaks correctness/security; hard to review manually due to size.
- **Study notes:** Treat as generated/validated constants; focus review on table shape and indexing assumptions in consumers.

## `sources/security/openssl/crypto/ec/curve448/curve448utils.h`
- **Purpose:** Cross-platform core type/config selection for Curve448 word sizes and boolean/error conventions.
- **Important symbols/configuration:** `C448_WORD_BITS` auto-select (64 vs 32), `c448_word_t`/`c448_dword_t` families, `C448_TRUE`/`C448_FALSE`, `c448_error_t`, `c448_succeed_if`.
- **Dependencies:** `openssl/e_os2.h`, `internal/numbers.h`.
- **Integration role:** Foundational ABI/type contract shared by scalar/field/point code.
- **Risks:** Wrong word-size assumptions can break ABI/layout/perf; comments explicitly warn about dynamic-link compatibility concerns.
- **Study notes:** Distinguish `C448_WORD_BITS` from `ARCH_WORD_BITS`; many subtle macros depend on that split.

## `sources/security/openssl/crypto/ec/curve448/ed448.h`
- **Purpose:** Internal/public-facing declarations and constants for Ed448 keygen/sign/verify and Ed448<->X448 conversion helpers.
- **Important symbols/configuration:** sizes (`EDDSA_448_PUBLIC_BYTES=57`, signature=114), encode/decode ratios, APIs `ossl_c448_ed448_*`, point encode/decode helpers.
- **Dependencies:** `openssl/types.h`, `point_448.h`.
- **Integration role:** Interface contract between Ed448 implementation (`eddsa.c`) and curve math code (`curve448.c`).
- **Risks:** Misuse of prehash/context mode or ratio semantics can cause interoperability/signature failures.
- **Study notes:** Header comments document cofactor-clearing via encode/decode ratio; these notes explain why extra halving/multiplication appears in implementation.

## `sources/security/openssl/crypto/ec/curve448/eddsa.c`
- **Purpose:** Ed448 implementation: key derivation, signing, verification, prehash variants, and Ed448 private->X448 private conversion.
- **Important symbols/configuration:** SHAKE256-based `oneshot_hash`, `clamp`, domain separation in `hash_init_with_dom` (`"SigEd448"` + flags/context), response `< order` check in verify.
- **Dependencies:** OpenSSL EVP digest API, curve scalar/point ops from Curve448 module, constants from `ed448.h` and `ecx.h`.
- **Integration role:** High-level Ed448 algorithm layer that orchestrates hashing + scalar math + point operations; exported wrapper functions map to provider/ecx usage.
- **Risks:** Digest fetch/init failures must propagate correctly; strictness of canonical-s check and point decoding correctness are security critical; verification path uses variable-time double-scalar mul but only with public data.
- **Study notes:** Signature equation path is clear: compute nonce point `R`, challenge `c=H(dom||R||A||M)`, output `(R, s=r+c*a)`; verify reconstructs `R` via `sG - cA`.

## `sources/security/openssl/crypto/ec/curve448/f_generic.c`
- **Purpose:** Generic finite-field operations over Curve448 prime field: serialization, deserialization, reduction, equality, inverse-square-root helper.
- **Important symbols/configuration:** `MODULUS`, `gf_serialize`, `gf_deserialize`, `gf_strong_reduce`, `gf_isr`.
- **Dependencies:** `field.h` arithmetic primitives and limb macros.
- **Integration role:** Core arithmetic backend used by all point operations and coordinate conversions.
- **Risks:** Canonicalization and carry logic are fragile; deserialize acceptance rules (`with_hibit`, masks, modulus bound) directly affect input validation security.
- **Study notes:** `gf_isr` is a hardcoded exponentiation chain; useful to verify against field exponent derivation.

## `sources/security/openssl/crypto/ec/curve448/field.h`
- **Purpose:** Field type/macro layer and inline helpers for platform-specific limb arithmetic (32-bit and 64-bit backends).
- **Important symbols/configuration:** `NLIMBS`, `SER_BYTES`, `gf_s`, `LIMB_PLACE_VALUE`, `GF_HEADROOM`, `FIELD_LITERAL`, conditional swap/select/neg helpers, `X_PRIVATE_BITS=448`.
- **Dependencies:** `word.h`, OpenSSL constant-time helpers.
- **Integration role:** Defines ABI and inline building blocks used by `f_generic.c`, point ops, and tables.
- **Risks:** Architecture-specific macro branches can diverge behavior/performance; constant-time primitives must remain compiler-safe.
- **Study notes:** Read 32-bit and 64-bit branches separately; reductions and bias rules differ materially.

## `sources/security/openssl/crypto/ec/curve448/point_448.h`
- **Purpose:** Primary API/types for Curve448 points/scalars/precomputed tables and high-level operations.
- **Important symbols/configuration:** comb params (`COMBS_N/T/S`), scalar sizes (`C448_SCALAR_BITS=446`), coordinate/table types (`curve448_point_t`, `niels_t`, `pniels_t`), function declarations for X448 and scalar/point ops.
- **Dependencies:** `curve448utils.h`, `field.h`.
- **Integration role:** Shared contract across `curve448.c`, `scalar.c`, `curve448_tables.c`, `eddsa.c`.
- **Risks:** Misunderstanding warning labels (for example, non-secret variable-time API) can cause side-channel misuse.
- **Study notes:** This header is the best map of module boundaries and intended constant-time vs non-constant-time usage.

## `sources/security/openssl/crypto/ec/curve448/scalar.c`
- **Purpose:** Scalar-field arithmetic modulo Curve448 group order: decode/encode, add/sub/mul, halve, and zeroization.
- **Important symbols/configuration:** modulus `sc_p`, Montgomery constants `MONTGOMERY_FACTOR` and `sc_r2`, `sc_montmul`, `ossl_curve448_scalar_decode_long`.
- **Dependencies:** `word.h`, `point_448.h`, OpenSSL cleanse.
- **Integration role:** Supplies scalar operations used by Ed448 and Curve448 point multiplication logic.
- **Risks:** Montgomery reduction correctness is critical; decode paths intentionally reduce oversized inputs (must match protocol expectations); endian and limb-size assumptions are subtle.
- **Study notes:** Understand two decode modes: strict-ish `decode` (with success flag) versus always-reducing `decode_long` for hashed/extended inputs.

## `sources/security/openssl/crypto/ec/curve448/word.h`
- **Purpose:** Low-level word/mask/dword type abstraction and small conversion helpers bridging API booleans and internal masks.
- **Important symbols/configuration:** `word_t`, `mask_t`, `dword_t`, `SC_LIMB`, `value_barrier_c448`, `mask_to_bool`, `bool_to_mask`.
- **Dependencies:** `curve448utils.h`, `internal/constant_time.h`, arch intrinsics includes (`arch_64/...` or `arch_32/...`).
- **Integration role:** Base portability layer for all arithmetic and constant-time masking logic.
- **Risks:** Wrong type width or barrier behavior can break constant-time guarantees and arithmetic correctness.
- **Study notes:** Keep the distinction clear between API boolean width (`c448_bool_t`) and arithmetic mask width (`mask_t`); this file is where conversions are normalized.

