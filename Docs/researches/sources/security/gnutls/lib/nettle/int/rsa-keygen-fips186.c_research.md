# Research: sources/security/gnutls/lib/nettle/int/rsa-keygen-fips186.c

Source group: `group-026666-7b1e4653bfaf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnutls/lib/nettle/int/drbg-aes-self-test.c`
- **Purpose:** Built-in known-answer/self-test for CTR_DRBG(AES-256), plus negative-path checks.
- **Important symbols/config:** `self_test_st` test vector layout, ACVP-derived vector (`tv[]`), `DRBG_AES_SEED_SIZE`, `MAX_DRBG_AES_GENERATE_SIZE`, `DRBG_AES_RESEED_TIME`.
- **Dependencies:** `drbg-aes.h` API, `gnutls_malloc/free`, `gnutls_assert`, `zeroize_key`, `memcmp/memcpy`.
- **Integration role:** Validates both algorithm correctness (expected 64-byte output) and API contract (success/failure semantics, reseed threshold behavior) for FIPS/startup health checks.
- **Risks:** Easy to misread return conventions (many APIs return `1` success, `0` failure); test coverage is strong for one vector but not broad across parameter space.
- **Study notes:** It explicitly tests invalid init/reseed sizes, generate-size limits, reseed-counter expiration, and memory zeroization behavior.

## `sources/security/gnutls/lib/nettle/int/drbg-aes.c`
- **Purpose:** CTR_DRBG AES-256 implementation (init, reseed, generate, wrapper random API).
- **Important symbols/config:** `drbg_aes_update` (state transition), `ctx->v` counter increment, `ctx->reseed_counter`, `MAX_DRBG_AES_GENERATE_SIZE`, `DRBG_AES_RESEED_TIME`.
- **Dependencies:** Nettle AES (`aes256_set_encrypt_key`, `aes256_encrypt`), `memxor`, `MIN`, GnuTLS assert-return helpers.
- **Integration role:** Core random generator primitive used by higher layers requiring deterministic SP800-90A-style DRBG behavior.
- **Risks:** Reseed policy is hard-fail once counter exceeds threshold; additional input is padded/truncated to seed size; wrapper splits long requests and relies on low-level bounds.
- **Study notes:** `drbg_aes_init` zeroes context and seeds via `drbg_aes_reseed`; `drbg_aes_generate` pre/post-updates internal state per DRBG design.

## `sources/security/gnutls/lib/nettle/int/drbg-aes.h`
- **Purpose:** Public internal interface/constants for CTR_DRBG AES-256.
- **Important symbols/config:** `INCREMENT` macro, `DRBG_AES_KEY_SIZE`, `DRBG_AES_SEED_SIZE`, `MAX_DRBG_AES_GENERATE_SIZE` (65536 bytes), `DRBG_AES_RESEED_TIME` (16777216), `struct drbg_aes_ctx`.
- **Dependencies:** `nettle/aes.h`, `config.h`.
- **Integration role:** Shared contract for DRBG implementation and tests.
- **Risks:** Macro-based counter increment relies on correct buffer size assumptions; misuse of size limits leads to hard failures.
- **Study notes:** Deinit is intentionally external (`zeroize_key()`), not a dedicated API call.

## `sources/security/gnutls/lib/nettle/int/dsa-compute-k.c`
- **Purpose:** Deterministic nonce (`k`) generation for DSA/ECDSA-style signing (RFC6979-style HMAC-DRBG flow).
- **Important symbols/config:** `_gnutls_dsa_compute_k`, `_gnutls_dsa_compute_k_finish`, `_gnutls_ecdsa_compute_k_finish`, `sec_zero_p`, `MAX_Q_BITS`, `MAX_HASH_SIZE`.
- **Dependencies:** GnuTLS HMAC APIs, GMP/mpn primitives, `mpn-base256` converters.
- **Integration role:** Produces signing nonce from private key + digest without external RNG dependence for nonce generation.
- **Risks:** Rejection loop is data-dependent; constant-time helpers exist for zero-check but full flow is not branchless.
- **Study notes:** `*_finish` differs for DSA vs ECDSA because DSA caller adds 1 later and this code compensates by subtracting 1.

## `sources/security/gnutls/lib/nettle/int/dsa-compute-k.h`
- **Purpose:** Declarations and bounds for deterministic DSA/ECDSA nonce computation helpers.
- **Important symbols/config:** `BITS_TO_LIMBS`, `MAX_Q_BITS` (521), `MAX_Q_SIZE`, `MAX_Q_LIMBS`, `DSA_COMPUTE_K_ITCH`.
- **Dependencies:** `gnutls/gnutls.h`, `nettle/bignum.h`.
- **Integration role:** Shared sizing/ABI contract for signing code.
- **Risks:** Tight max-size assumptions (up to 521-bit subgroup order) must stay aligned with supported curves/DSA params.
- **Study notes:** Buffer-sizing macros are central for avoiding stack overruns in mpn workspace code.

## `sources/security/gnutls/lib/nettle/int/dsa-fips.h`
- **Purpose:** FIPS-oriented DSA parameter/key generation and validation interface.
- **Important symbols/config:** `dss_params_validation_seeds`, `st_provable_prime`, `_dsa_generate_dss_*`, `_dsa_validate_dss_*`, `_dsa_check_qp_sizes`, inline `hash()` using SHA-384.
- **Dependencies:** Nettle DSA/SHA2/version, GMP types, `fips.h`.
- **Integration role:** Common header tying together DSA FIPS keygen, validation, and prime-generation modules.
- **Risks:** Many APIs assume caller-managed seed sizes/buffers; mistakes here can invalidate FIPS conformance.
- **Study notes:** Hash is fixed to SHA-384 for these constructions, with nettle-version compatibility handling.

## `sources/security/gnutls/lib/nettle/int/dsa-keygen-fips186.c`
- **Purpose:** FIPS 186-4 DSA domain parameter and keypair generation (`p,q,g,x,y`).
- **Important symbols/config:** `_dsa_check_qp_sizes` allowed `(L,N)` pairs, `_dsa_generate_dss_pq` (Shawe-Taylor path), `_dsa_generate_dss_g` (verifiable canonical g), `_dsa_generate_dss_xy`, `dsa_generate_dss_pqg`.
- **Dependencies:** `dsa-fips.h`, nettle bignum/DSA, random callback, progress callback.
- **Integration role:** Produces certifiable DSA/DH-style domain params and keypairs used by FIPS-capable paths.
- **Risks:** Heavy multi-precision loops and allocation (`storage`, `dseed`) can fail; strict seed-size and parameter-size constraints can reject caller input.
- **Study notes:** FIPS mode enforces exact seed sizing; non-FIPS path permits caller-supplied seed size.

## `sources/security/gnutls/lib/nettle/int/dsa-validate.c`
- **Purpose:** Re-validates DSA parameters against recorded seeds/counters and canonical generator derivation.
- **Important symbols/config:** `dsa_validate_dss_pqg`, `_dsa_validate_dss_pq`, `_dsa_validate_dss_g`.
- **Dependencies:** `dsa-fips.h`, nettle bignum/DSA.
- **Integration role:** Assurance path for imported/generated DSA domain parameters and associated validation certificate material.
- **Risks:** Validation replay is expensive; partial certificate fields (`length/counters == 0`) intentionally relax strict matching.
- **Study notes:** Checks include subgroup/order constraints, `g^q mod p == 1`, and deterministic regeneration equality checks.

## `sources/security/gnutls/lib/nettle/int/ecdsa-compute-k.c`
- **Purpose:** Maps supported ECC curves to subgroup order `q` for deterministic nonce generation reuse.
- **Important symbols/config:** `_gnutls_ecc_curve_to_dsa_q`, compile-time `ENABLE_NON_SUITEB_CURVES`.
- **Dependencies:** `ecdsa-compute-k.h`, `dsa-compute-k.h`, GnuTLS curve enums.
- **Integration role:** Bridge enabling common DSA nonce code for ECDSA by supplying correct curve order.
- **Risks:** Unsupported curves return `GNUTLS_E_UNSUPPORTED_SIGNATURE_ALGORITHM`; curve list must stay synced with broader ECC support.
- **Study notes:** Hardcoded canonical orders for secp192r1/224r1/256r1/384r1/521r1.

## `sources/security/gnutls/lib/nettle/int/ecdsa-compute-k.h`
- **Purpose:** Header for curve-to-order mapping helper.
- **Important symbols/config:** `_gnutls_ecc_curve_to_dsa_q`.
- **Dependencies:** GnuTLS ECC enum + GMP bignum types.
- **Integration role:** Minimal interface used by ECDSA signing path.
- **Risks:** None beyond curve coverage drift.
- **Study notes:** Small but critical for deterministic ECDSA nonce setup.

## `sources/security/gnutls/lib/nettle/int/mpn-base256.c`
- **Purpose:** Byte-array <-> GMP limb conversion helpers.
- **Important symbols/config:** `mpn_set_base256`, `mpn_get_base256`.
- **Dependencies:** `mpn-base256.h`, GMP limb macros (`GMP_NUMB_BITS`, `GMP_NUMB_MASK`), `mpn_zero`.
- **Integration role:** Utility layer used by deterministic nonce and prime-generation code for seed/digest packing.
- **Risks:** Bit/byte packing correctness is subtle; truncation behavior is intentional when input exceeds output limb capacity.
- **Study notes:** `mpn_set_base256` always writes exactly `rn` limbs and zero-fills remaining limbs.

## `sources/security/gnutls/lib/nettle/int/mpn-base256.h`
- **Purpose:** Declarations for base256/mpn conversion helpers.
- **Important symbols/config:** Function contracts documenting fixed-limb write semantics.
- **Dependencies:** `nettle/bignum.h`.
- **Integration role:** Shared utility API across multiple internal crypto modules.
- **Risks:** Caller must supply correctly sized buffers and understand truncation semantics.
- **Study notes:** Tiny header, high leverage for all seed/digest integer transforms.

## `sources/security/gnutls/lib/nettle/int/provable-prime.c`
- **Purpose:** Shawe-Taylor provable-prime generation (small and large variants) used in FIPS keygen flows.
- **Important symbols/config:** giant `primes[]` table for trial division, `small_prime_check`, `st_provable_prime_small`, `st_provable_prime`, `mpz_seed_sizeinbase_256_u`.
- **Dependencies:** Nettle bignum/memxor/macros, `dsa-fips.h` hash helper, GnuTLS allocators.
- **Integration role:** Foundational primitive for DSA and RSA FIPS key generation.
- **Risks:** Complex control flow with many failure paths; variable-time by nature; large static table increases code/data footprint.
- **Study notes:** Handles both short-bit primes (<33) and recursive large-prime generation with bounded counters and replayable seeds.

## `sources/security/gnutls/lib/nettle/int/rsa-fips.h`
- **Purpose:** Internal interface for FIPS 186-4 RSA keypair generation.
- **Important symbols/config:** `_rsa_generate_fips186_4_keypair`, `rsa_generate_fips186_4_keypair`.
- **Dependencies:** `nettle/rsa.h`.
- **Integration role:** Entry points for deterministic-seed and random-seed RSA FIPS key generation.
- **Risks:** API expects strict modulus-size/seed-size pairing enforced in implementation.
- **Study notes:** Split between low-level seeded API and convenience random-seeded wrapper.

## `sources/security/gnutls/lib/nettle/int/rsa-keygen-fips186.c`
- **Purpose:** FIPS 186-4 (B.3.2.2-style) RSA key generation with provable-prime construction.
- **Important symbols/config:** `rsa_provable_prime`, `seed_length_for_modulus_size`, `_rsa_generate_fips186_4_keypair`, `rsa_generate_fips186_4_keypair`.
- **Dependencies:** `dsa-fips.h` (prime/hash helpers), `rsa-fips.h`, nettle RSA/bignum, progress/random callbacks.
- **Integration role:** Generates FIPS-constrained RSA keys, including CRT parameters and seed export for validation/audit.
- **Risks:** Strict constraints on `e`, modulus size, and seed length; repeated prime search loops can be expensive; correctness depends on many mpz arithmetic checks.
- **Study notes:** Enforces `|p-q| > 2^(l-100)`, exact modulus bitlength, invertibility checks, and minimum private exponent size bound.

## `sources/security/gnutls/lib/nettle/int/rsa-pad.c`
- **Purpose:** Internal helpers to build RSA PKCS#1 v1.5 / PSS encoded message blocks before raw private-key operation.
- **Important symbols/config:** `_gnutls_rsa_pkcs1_sign_pad`, `_gnutls_rsa_pss_sign_pad`, `params->rsa_pss_dig`, `params->salt_size`.
- **Dependencies:** Nettle `pkcs1`/`pss`/SHA2, GnuTLS RNG and error codes.
- **Integration role:** Compatibility path for backends lacking native TLS-oriented RSA padding (example noted: TPM2).
- **Risks:** Caller must provide correct hash digest size and output buffer size; PSS relies on RNG quality for salt.
- **Study notes:** PSS uses `emBits = key_bits - 1` per standard and exports encoded integer as fixed-size big-endian bytes.

## `sources/security/gnutls/lib/nettle/int/tls1-prf.c`
- **Purpose:** TLS PRF implementations: TLS 1.0 (`MD5 xor SHA1`) and TLS 1.2 (`P_hash` with caller-selected MAC).
- **Important symbols/config:** `P_hash`, `tls10_prf`, `tls12_prf`, `MAX_PRF_BYTES`, `"master secret"` label check for FIPS state.
- **Dependencies:** Nettle HMAC/MD5/SHA1/memxor, `fips.h`, GnuTLS internal state-switch API.
- **Integration role:** Core key-derivation primitive for TLS internals and raw PRF API users.
- **Risks:** TLS1.0 PRF is legacy by design; output capped to 200 bytes; FIPS approval state depends on label semantics (non-EMS master-secret usage marked non-approved).
- **Study notes:** TLS1.0 secret split uses overlapping middle byte when secret length is odd, matching RFC behavior.

## `sources/security/gnutls/lib/nettle/int/tls1-prf.h`
- **Purpose:** Header for TLS PRF functions plus internal namespace mangling.
- **Important symbols/config:** `MAX_PRF_BYTES 200`, `#define tls10_prf nettle_tls10_prf`, `#define tls12_prf nettle_tls12_prf`.
- **Dependencies:** `nettle/nettle-meta.h`.
- **Integration role:** Public internal contract for PRF call sites and symbol-name isolation.
- **Risks:** Hard byte cap may surprise callers expecting larger arbitrary expansion.
- **Study notes:** Simple header, but mangling defines matter for avoiding symbol collisions across linkage contexts.

