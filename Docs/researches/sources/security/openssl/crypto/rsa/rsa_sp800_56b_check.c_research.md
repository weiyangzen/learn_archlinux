# Research: sources/security/openssl/crypto/rsa/rsa_sp800_56b_check.c

Source group: `group-026915-af6cac4d9a18`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/rsa/rsa_sign.c`
- **Purpose**: Implements classic low-level RSA PKCS#1 v1.5 sign/verify flows (`RSA_sign`, `RSA_verify`, `ossl_rsa_verify`) and DigestInfo construction without generic ASN.1 machinery (important for FIPS provider constraints).
- **Important symbols/configuration**:
  - `ENCODE_DIGESTINFO_SHA` / `ENCODE_DIGESTINFO_MD`: compile-time DER prefixes for supported hash NIDs.
  - `ossl_rsa_digestinfo_encoding()`: maps digest NID to DER prefix bytes.
  - `digest_sz_from_nid()`: digest-size lookup used when recovering digest (`rm != NULL`).
  - Special legacy paths: `NID_md5_sha1` (`SSL_SIG_LENGTH=36`) and MDC2 OCTET STRING compatibility case.
  - Build gates: `FIPS_MODULE`, `OPENSSL_NO_*` digest feature macros.
- **Dependencies**:
  - RSA core ops: `RSA_private_encrypt`, `RSA_public_decrypt`, `RSA_size`.
  - OpenSSL error/reporting/memory: `ERR_raise`, `OPENSSL_malloc`, `OPENSSL_clear_free`.
  - NID/OID constants from `objects.h`.
- **Integration role**:
  - Serves internal/deprecated low-level API consumers and legacy protocol compatibility paths.
  - Bridges hash identifiers to PKCS#1 v1.5 encoded message representative before raw RSA operation.
- **Risks/edge cases**:
  - Verification uses plain `memcmp`, not constant-time compare; acceptable for public signature checks, but worth noting in side-channel reviews.
  - DigestInfo tables must stay in sync with supported digests/NIDs; mismatch breaks interoperability.
  - Legacy `md5_sha1` and MDC2 branches increase maintenance surface.
  - Correctness depends on `m_len` matching expected digest size for caller-selected `type`.
- **Study notes**:
  - Read with RFC 3447 EMSA-PKCS1-v1_5 step mapping.
  - Track how provider/FIPS restrictions drove precomputed ASN.1 strategy.
  - Compare this low-level path with EVP_PKEY-based signature stack for modern usage.

### `sources/security/openssl/crypto/rsa/rsa_sp800_56b_check.c`
- **Purpose**: SP800-56B/FIPS-oriented RSA key validation routines for public keys, private values, CRT parameters, and full keypair consistency.
- **Important symbols/configuration**:
  - `ossl_rsa_check_crt_components()`: validates `dmp1/dmq1/iqmp` bounds and modular identities.
  - `ossl_rsa_check_prime_factor_range()` / `ossl_rsa_check_prime_factor()`: prime and range/GCD checks.
  - `ossl_rsa_check_private_exponent()`: checks `d` bounds and modular inverse relation via LCM.
  - `ossl_rsa_check_public_exponent()`: stricter bitlength range under `FIPS_MODULE`; looser legacy rule otherwise.
  - `ossl_rsa_sp800_56b_check_public()` and `ossl_rsa_sp800_56b_check_keypair()` are top-level validators.
- **Dependencies**:
  - BN arithmetic/prime testing (`BN_check_prime`, `BN_gcd`, `BN_mod_mul`, `BN_div`, Miller-Rabin helper).
  - Shared constants/helpers: `ossl_bn_inv_sqrt_2`, `ossl_bn_get0_small_factors`, `ossl_rsa_get_lcm`.
  - Error signaling via `ERR_raise`.
- **Integration role**:
  - Enforces compliance and safety gates during key import/validation and FIPS operations.
  - Reused by generation code to verify derived material against SP800-56B conditions.
- **Risks/edge cases**:
  - Approximation note in `ossl_rsa_check_prime_factor_range()` can very rarely reject valid candidates.
  - Different acceptance behavior between FIPS/non-FIPS builds can surprise integrators.
  - Returns mix (`0`, `1`, and `-1` in some helpers like `ossl_rsa_check_pminusq_diff`) requires careful caller handling.
- **Study notes**:
  - Map each function to cited SP800-56Br1 step comments; comments are strong guide rails.
  - Follow BN_CTX lifecycle and const-time flag usage for sensitive intermediates.

### `sources/security/openssl/crypto/rsa/rsa_sp800_56b_gen.c`
- **Purpose**: SP800-56B/FIPS186-5 style RSA key generation and parameter derivation from generated primes.
- **Important symbols/configuration**:
  - Minimums: `RSA_FIPS186_5_MIN_KEYGEN_KEYSIZE=2048`, `RSA_FIPS186_5_MIN_KEYGEN_STRENGTH=112`.
  - `ossl_rsa_fips186_5_gen_prob_primes()`: generates `p,q` (and optional ACVP intermediates), enforces `|p-q|` and `|Xp-Xq|` distance.
  - `ossl_rsa_sp800_56b_derive_params_from_pq()`: computes `d,n,dmp1,dmq1,iqmp`; returns `0` when `d` too small (retry signal).
  - `ossl_rsa_sp800_56b_generate_key()`: orchestrates full loop and pairwise test.
  - `rsa_validate_rng_strength()`: FIPS-only RNG strength check path.
- **Dependencies**:
  - BN helpers and RSA local helpers (`ossl_bn_rsa_fips186_5_gen_prob_primes`, `ossl_rsa_get_lcm`, `ossl_ifc_ffc_compute_security_bits`).
  - RAND/EVP interfaces (`RAND_get0_private`, `EVP_RAND_get_strength`).
  - ACVP test hooks under `FIPS_MODULE && !OPENSSL_NO_ACVP_TESTS`.
- **Integration role**:
  - Primary standards-driven RSA keygen backend for compliant builds.
  - Feeds keys into pairwise consistency testing before acceptance.
- **Risks/edge cases**:
  - Keygen loop may iterate when `d` is too small; callers must tolerate variable generation time.
  - On derivation failure, cleanup clears multiple RSA fields; partial-state assumptions by callers are unsafe.
  - ACVP paths alter normal behavior (e.g., skip `p>q` swap) and should stay test-scoped.
- **Study notes**:
  - Track return contract carefully (`-1` error, `0` retry, `1` success) in derive function.
  - Review memory hygiene: secure BNs, `BN_clear*`, and object field reset strategy on failure.

### `sources/security/openssl/crypto/rsa/rsa_x931.c`
- **Purpose**: Implements RSA X9.31 padding encode/decode and hash trailer ID mapping.
- **Important symbols/configuration**:
  - `RSA_padding_add_X931()` builds `0x6B ... 0xBA ... hash+id ... 0xCC` (or compact `0x6A` form).
  - `RSA_padding_check_X931()` validates header/padding/trailer and extracts payload.
  - `RSA_X931_hash_id()` maps digest NIDs to one-byte X9.31 trailer IDs (SHA-1/256/384/512).
- **Dependencies**:
  - OpenSSL RSA error codes and core headers; minimal cryptographic dependency.
- **Integration role**:
  - Legacy signature formatting support for X9.31-mode operations.
  - Utility layer used by higher-level RSA X9.31 signing/verification paths.
- **Risks/edge cases**:
  - Strict structural checks can reject malformed/ambiguous encodings quickly.
  - Limited hash ID support; unsupported digests return `-1`.
  - This is legacy padding mode; interoperability-only deployments should isolate usage.
- **Study notes**:
  - Useful to compare with PKCS#1 v1.5 encoding differences (nibble-oriented framing + trailer byte semantics).

### `sources/security/openssl/crypto/rsa/rsa_x931g.c`
- **Purpose**: Legacy X9.31 RSA key derivation/generation (`RSA_X931_derive_ex`, `RSA_X931_generate_key_ex`).
- **Important symbols/configuration**:
  - `RSA_X931_derive_ex()`: can partially derive primes from provided `Xp/Xq` inputs, then computes `n,d,dmp1,dmq1,iqmp`.
  - `RSA_X931_generate_key_ex()`: generates `Xp/Xq`, derives primes, then delegates to derive function for remaining parameters.
  - Uses `BN_X931_*` helper family for prime/X values.
- **Dependencies**:
  - BN prime/gen APIs (`BN_X931_generate_Xpq`, `BN_X931_generate_prime_ex`, `BN_X931_derive_prime_ex`).
  - `rsa_local.h` and RSA object field management.
- **Integration role**:
  - Compatibility keygen path for X9.31-based workflows; distinct from SP800-56B keygen pipeline.
  - Supports test/program use cases where only subset of intermediates is desired.
- **Risks/edge cases**:
  - Uses non-secure `BN_new` in several places (legacy code style), unlike newer secure-BN-heavy paths.
  - Partial-parameter mode returns `2` when only some material can be derived; callers must handle this non-binary status.
  - No explicit modern compliance checks like SP800-56B strength gating.
- **Study notes**:
  - Treat as legacy/deprecated adjacent path; compare its parameter derivation sequence with `ossl_rsa_sp800_56b_derive_params_from_pq()` for modernization gaps.

