# Research: sources/security/openssl/crypto/ml_dsa/ml_dsa_key_compress.c

Source group: `group-026888-eda38fd8af38`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/crypto/ml_dsa/build.info`
- **Purpose:** Build wiring for ML-DSA objects into `libcrypto` and FIPS provider archive.
- **Important symbols/config:** `$COMMON` source list; `$ML_DSA_ASM_x86_64=ml_dsa_ntt-x86_64.s`; feature gates `!$disabled{asm}` and `!$disabled{'ml-dsa'}`.
- **Dependencies:** OpenSSL build system variables/conditionals; generated asm from `asm/ml_dsa_ntt-x86_64.pl`.
- **Integration role:** Ensures identical ML-DSA core sources are compiled for both general and FIPS builds, with optional arch-specific NTT acceleration.
- **Risks:** Arch mapping depends on `$target{asm_arch}` naming; missing match silently falls back to scalar C; feature-gating mistakes can exclude ML-DSA entirely.
- **Study notes:** Confirm expected source inclusion under different configure targets (`no-asm`, `no-ml-dsa`, x86_64 vs non-x86_64).

## FILE: `sources/security/openssl/crypto/ml_dsa/ml_dsa_encoders.c`
- **Purpose:** Implements FIPS 204 bit-pack/bit-unpack for ML-DSA public/private keys, signatures, `w1`, and hint vectors.
- **Important symbols/config:** `poly_encode_*`/`poly_decode_*` families for 4/6/10 bits and signed ranges (`eta`, `gamma1`, `2^12`); `hint_bits_encode/decode`; top-level APIs `ossl_ml_dsa_{pk,sk,sig}_encode/decode`, `ossl_ml_dsa_w1_encode`.
- **Dependencies:** `WPACKET`/`PACKET`, byteorder helpers, `ml_dsa_hash.h` (`shake_xof`), key/sign structs.
- **Integration role:** Serialization boundary between internal polynomial/vector form and externally stored/transmitted encodings; used by key import/export and sign/verify.
- **Risks:** Bit-packing code is correctness-sensitive; parameter mismatches (`eta/gamma1/gamma2`) break interoperability; some checks are strict and reject malformed input; `memcmp` for `tr` check is non-constant-time (likely acceptable in import path but worth reviewing).
- **Study notes:** Map each encoder to FIPS algorithm IDs in comments; verify encoded sizes against `params->{pk_len,sk_len,sig_len}` for each variant.

## FILE: `sources/security/openssl/crypto/ml_dsa/ml_dsa_hash.h`
- **Purpose:** Tiny inline wrappers around SHAKE XOF usage patterns (1/2/3 concatenated inputs).
- **Important symbols/config:** `shake_xof`, `shake_xof_2`, `shake_xof_3`.
- **Dependencies:** EVP digest API (`EVP_DigestInit_ex2`, `Update`, `Squeeze`).
- **Integration role:** Shared hashing primitive used across keygen, sampling, challenge derivation, and key hash caching.
- **Risks:** Caller must provide correct SHAKE MD and output lengths; no internal domain separation beyond caller input framing.
- **Study notes:** Track all callsites to confirm message framing exactly matches FIPS-required concatenations.

## FILE: `sources/security/openssl/crypto/ml_dsa/ml_dsa_key.c`
- **Purpose:** Key object lifecycle: creation, reset/free, duplication/equality, prekey staging, keygen, and public-from-private derivation.
- **Important symbols/config:** `ossl_ml_dsa_key_new/free/reset/dup/equal/has`; `keygen_internal`; `public_from_private`; digest fetch (`SHAKE-128/256`); secure allocations for secret material.
- **Dependencies:** params, matrix/vector ops, sampling, encoding, SHAKE wrappers, provider error reporting.
- **Integration role:** Central state manager connecting parameter set, raw/encoded key components, and deterministic derivation checks.
- **Risks:** Strict anti-mutation rules can reject reuse patterns; duplication only for fully materialized keys (not seed-only prekeys); correctness depends on `t0` consistency check and `tr` recomputation.
- **Study notes:** Follow flow `seed -> expand -> s1/s2 -> t1/t0 -> pk encode -> tr -> sk encode`; this is the core trust chain.

## FILE: `sources/security/openssl/crypto/ml_dsa/ml_dsa_key.h`
- **Purpose:** Defines `ml_dsa_key_st` internal layout.
- **Important symbols/config:** Stored seeds/hashes (`rho`, `K`, `tr`), encoded blobs (`pub_encoding`, `priv_encoding`, `seed`), vectors (`t1`, `t0`, `s1`, `s2`), `prov_flags`.
- **Dependencies:** local params/types and vector type.
- **Integration role:** Shared internal state contract across key, sign, encode, and provider keymgmt paths.
- **Risks:** Memory ownership is nuanced (`s1` allocation subsumes `s2/t0`); comment warns struct changes may require dup logic updates.
- **Study notes:** Keep allocation invariants in sync with `ossl_ml_dsa_key_priv_alloc/reset/dup`.

## FILE: `sources/security/openssl/crypto/ml_dsa/ml_dsa_key_compress.c`
- **Purpose:** Implements rounding/decomposition/high-low bits/hint math from FIPS 204.
- **Important symbols/config:** `power2_round`, `high_bits`, `decompose`, `low_bits`, `make_hint`, `use_hint`; constants `ML_DSA_D_BITS`, `gamma2` modes.
- **Dependencies:** modular helpers from `ml_dsa_local.h`, constant-time selects for sensitive paths.
- **Integration role:** Used by polynomial/vector helpers and signing/verification hint logic.
- **Risks:** Arithmetic edge cases around boundaries (`q`, `gamma2`, signed low part) are fragile; `use_hint` explicitly non-constant-time (expected for public verification context, but callsites matter).
- **Study notes:** Validate outputs against FIPS vectors, especially gamma2=(q-1)/32 vs (q-1)/88 branch behavior.

## FILE: `sources/security/openssl/crypto/ml_dsa/ml_dsa_local.h`
- **Purpose:** Internal constants, shared prototypes, and inline arithmetic utilities for ML-DSA.
- **Important symbols/config:** Core constants (`Q`, `D_BITS`, `eta/gamma1/gamma2` enums), `reduce_once`, `mod_sub`, abs/max helpers.
- **Dependencies:** OpenSSL constant-time/packet internals plus public `crypto/ml_dsa.h`.
- **Integration role:** Common low-level contract for all ML-DSA source files.
- **Risks:** “Special-case value” comments indicate extension fragility if new parameter values added; duplicate prototype of `ossl_ml_dsa_key_compress_decompose` suggests header hygiene issue.
- **Study notes:** Treat this file as the canonical parameter vocabulary and arithmetic semantics reference.

## FILE: `sources/security/openssl/crypto/ml_dsa/ml_dsa_matrix.c`
- **Purpose:** Matrix-vector multiply in NTT domain (`t = A * s`).
- **Important symbols/config:** `ossl_ml_dsa_matrix_mult_vector`.
- **Dependencies:** vector zero/add and polynomial NTT multiply.
- **Integration role:** Core operation for key generation and sign/verify equation evaluation.
- **Risks:** Performance-critical O(k*l*256) loop; correctness assumes all inputs are in expected NTT form.
- **Study notes:** Check callsites for consistent NTT/inverse-NTT staging before and after this function.

## FILE: `sources/security/openssl/crypto/ml_dsa/ml_dsa_matrix.h`
- **Purpose:** Matrix type definition plus lightweight inline wrappers.
- **Important symbols/config:** `struct matrix_st`, `matrix_init`, `matrix_mult_vector`, `matrix_expand_A`.
- **Dependencies:** local types and external implementations.
- **Integration role:** Thin abstraction layer for stack/arena-backed matrix views.
- **Risks:** Non-owning pointer model (`m_poly`) requires careful lifetime management by callers.
- **Study notes:** Useful for understanding memory layout in big temporary blobs (not heap-owning containers).

## FILE: `sources/security/openssl/crypto/ml_dsa/ml_dsa_ntt.c`
- **Purpose:** NTT, inverse NTT, and pointwise multiply implementations with runtime AVX2 dispatch.
- **Important symbols/config:** `zetas_montgomery` table; `reduce_montgomery`; function pointers initialized via `CRYPTO_THREAD_run_once`; optional asm wrappers.
- **Dependencies:** local modular helpers, polynomial type, OpenSSL thread-once API, optional x86_64 asm symbols.
- **Integration role:** Computational backbone for matrix/polynomial arithmetic across keygen/sign/verify.
- **Risks:** Any table/transform mismatch breaks cryptographic correctness; dispatch must remain thread-safe and ABI-consistent with asm.
- **Study notes:** Understand scalar path first, then verify AVX2 path equivalence and capability gating.

## FILE: `sources/security/openssl/crypto/ml_dsa/ml_dsa_params.c`
- **Purpose:** Defines ML-DSA-44/65/87 parameter sets and lookup by EVP type.
- **Important symbols/config:** `ml_dsa_params[]` fields (`tau`, `lambda`, `gamma1/2`, `k/l`, `eta`, `beta`, `omega`, sizes, security category).
- **Dependencies:** EVP key type constants; local macros.
- **Integration role:** Single source of truth for algorithm variant behavior and length checks.
- **Risks:** Any constant drift causes encode/decode/signature-length incompatibility.
- **Study notes:** Cross-check these values against FIPS 204 tables when auditing interoperability issues.

## FILE: `sources/security/openssl/crypto/ml_dsa/ml_dsa_poly.h`
- **Purpose:** Inline polynomial operations and wrappers to core ML-DSA primitives.
- **Important symbols/config:** `poly_add/sub/equal`, NTT wrapper, expand/sample wrappers, rounding/high-low/hint ops, max-abs scanners.
- **Dependencies:** local arithmetic + vector/compress/ntt/sample functions.
- **Integration role:** Core per-polynomial utility layer used by vector operations and higher-level sign/key paths.
- **Risks:** Inlined math assumes coefficient range invariants; duplicate `ML_DSA_NUM_POLY_COEFFICIENTS` define mirrors local header constant.
- **Study notes:** Track which functions expect standard vs NTT representation; this is a common source of misuse.

## FILE: `sources/security/openssl/crypto/ml_dsa/ml_dsa_sample.c`
- **Purpose:** Rejection-sampling and deterministic expansion for `A`, `s1/s2`, mask polynomials, and challenge-in-ball polynomial.
- **Important symbols/config:** `rej_ntt_poly`, `rej_bounded_poly`, `ossl_ml_dsa_matrix_expand_A`, `ossl_ml_dsa_vector_expand_S`, `ossl_ml_dsa_poly_expand_mask`, `ossl_ml_dsa_poly_sample_in_ball`; eta-dependent nibble converters.
- **Dependencies:** SHAKE wrappers and EVP squeeze, byteorder helpers, constant-time/declassify macros.
- **Integration role:** Produces all sampled polynomials needed in keygen/sign/verify.
- **Risks:** Rejection loops and indexed writes are intentionally data-dependent in specific public contexts; correctness relies on careful declassification boundaries and seed derivation framing.
- **Study notes:** Separate “public sampling” (matrix/challenge) vs “secret-derived sampling” paths when reasoning about side-channel posture.

## FILE: `sources/security/openssl/crypto/ml_dsa/ml_dsa_sign.c`
- **Purpose:** Mu computation, ML-DSA signing, and verification internals per FIPS algorithms.
- **Important symbols/config:** `ossl_ml_dsa_mu_*`, `ml_dsa_sign_internal`, `ml_dsa_verify_internal`, public APIs `ossl_ml_dsa_sign/verify`; rejection tests on `z`, `r0`, `ct0`, `omega`.
- **Dependencies:** key/material structs, matrix/vector/polynomial ops, sampling, encoding, SHAKE, constant-time taint/declassify infrastructure.
- **Integration role:** End-to-end orchestration of protocol equation checks and encoded signature production/validation.
- **Risks:** Most side-channel-sensitive module; acceptance/rejection leakage is intentional and documented; strict length checks and parameter consistency are critical.
- **Study notes:** Follow lifecycle of `rho_prime`, `c_tilde`, and declassification points to understand CT-validation design choices.

## FILE: `sources/security/openssl/crypto/ml_dsa/ml_dsa_sign.h`
- **Purpose:** Internal signature container type.
- **Important symbols/config:** `ml_dsa_sig_st` with `z`, `hint`, `c_tilde`, `c_tilde_len`.
- **Dependencies:** vector type.
- **Integration role:** Shared struct used by signature encode/decode and sign/verify internals.
- **Risks:** Non-owning pointers; caller must manage backing storage and lengths correctly.
- **Study notes:** Read together with `signature_init` in `ml_dsa_sign.c` for lifetime assumptions.

## FILE: `sources/security/openssl/crypto/ml_dsa/ml_dsa_vector.h`
- **Purpose:** Inline vector abstraction over polynomial arrays, including allocation, arithmetic, transforms, hint/rounding utilities, and bounds/count helpers.
- **Important symbols/config:** `vector_init/alloc/secure_alloc/free`, `vector_ntt/inverse`, `vector_mult_scalar`, `vector_expand_mask`, `vector_max`, `vector_count_ones`, `CONSTTIME_SECRET_VECTOR` macros.
- **Dependencies:** `ml_dsa_poly.h`, local constants, sampling/ntt/key-compress primitives.
- **Integration role:** Main convenience layer composing per-poly primitives into keygen/sign/verify vector-level operations.
- **Risks:** Many functions assume matching dimensions without runtime checks; `vector_expand_mask` ignores `poly_expand_mask` return value (error propagation gap).
- **Study notes:** Verify shape invariants (`k`, `l`) at callsites; this header encodes much of the algorithmic “glue logic.”

