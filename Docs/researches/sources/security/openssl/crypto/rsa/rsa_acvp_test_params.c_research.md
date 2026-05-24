# Research: sources/security/openssl/crypto/rsa/rsa_acvp_test_params.c

Source group: `group-026914-0f5b7cf41ac1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/rsa/build.info`
- **Purpose:** Build manifest for RSA subsystem objects and conditional compilation.
- **Important symbols/config:** `$COMMON` shared sources; `SOURCE[../../libcrypto]` vs `SOURCE[../../providers/libfips.a]`; `deprecated-0.9.8`, `deprecated-3.0`, and `acvp-tests` feature gates.
- **Dependencies:** OpenSSL build system variable expansion and `disabled{...}` condition checks.
- **Integration role:** Splits legacy/libcrypto RSA code from FIPS provider RSA objects; ensures ACVP test helpers are FIPS-only when enabled.
- **Risks:** Mis-set build options can silently drop compatibility (`rsa_depr.c`, `rsa_x931g.c`) or ACVP test hooks.
- **Study notes:** Use this first to understand which source files actually participate in a given build profile.

### `sources/security/openssl/crypto/rsa/rsa_acvp_test_params.c`
- **Purpose:** Manage ACVP RSA test input/output params attached to `RSA` objects (FIPS ACVP workflows).
- **Important symbols/config:** `ossl_rsa_acvp_test_gen_params_new/free`, `ossl_rsa_acvp_test_set_params/get_params/free`; keys like `OSSL_PKEY_PARAM_RSA_TEST_XP*`, `XQ*`, and output `P1/P2/Q1/Q2`.
- **Dependencies:** `OSSL_PARAM` API, BIGNUM allocation/free, `RSA_ACVP_TEST` struct in `rsa_local.h`.
- **Integration role:** Bridges provider parameter passing with internal ACVP test state and generated intermediate values.
- **Risks:** Shallow/deep copy mix requires strict cleanup; partial allocation failures must unwind correctly.
- **Study notes:** Track ownership transitions of allocated `OSSL_PARAM.data` and `RSA_ACVP_TEST` BNs.

### `sources/security/openssl/crypto/rsa/rsa_ameth.c`
- **Purpose:** EVP ASN.1 method glue for RSA/RSA-PSS key encode/decode, print, sign/verify metadata, import/export bridge.
- **Important symbols/config:** `rsa_pub_encode/decode`, `rsa_priv_encode/decode`, `rsa_item_sign/verify`, `ossl_rsa_pss_to_ctx`, `ossl_rsa_pss_params_create`, `ossl_rsa_asn1_meths`, `ossl_rsa_pss_asn1_meth`.
- **Dependencies:** X509/ASN1 APIs, EVP_PKEY_CTX controls, RSA PSS param helpers from backend/asn1 modules.
- **Integration role:** Central compatibility layer between legacy ASN.1 key handling and provider-era parameterized operation.
- **Risks:** PSS parameter mismatch/validation errors, differing behavior between legacy and provider contexts, algorithm identifier construction complexity.
- **Study notes:** Follow PSS flow end-to-end: context settings -> ASN.1 params -> signature alg IDs -> verification context restore.

### `sources/security/openssl/crypto/rsa/rsa_asn1.c`
- **Purpose:** ASN.1 templates/callbacks for `RSAPrivateKey`, `RSAPublicKey`, `RSA_PSS_PARAMS`, `RSA_OAEP_PARAMS`.
- **Important symbols/config:** `rsa_cb`, `rsa_pss_cb`, `rsa_oaep_cb`, ASN1 sequence macros, `IMPLEMENT_ASN1_*`.
- **Dependencies:** OpenSSL ASN1 template engine; multi-prime helper `ossl_rsa_multip_calc_product`.
- **Integration role:** Defines canonical DER (de)serialization and lifecycle hooks for RSA structures.
- **Risks:** Callback mistakes can leak or double-free (`maskHash` special handling); multi-prime post-decode product recomputation must succeed.
- **Study notes:** The ASN1 callbacks are critical for ownership semantics not visible in template declarations alone.

### `sources/security/openssl/crypto/rsa/rsa_backend.c`
- **Purpose:** Shared backend conversion logic for RSA key import/export across legacy and providers.
- **Important symbols/config:** `ossl_rsa_fromdata`, `ossl_rsa_todata`, `ossl_rsa_pss_params_30_todata/fromdata`, `ossl_rsa_dup`, `ossl_rsa_param_decode`, `ossl_rsa_key_from_pkcs8`.
- **Dependencies:** `OSSL_PARAM`, EVP_MD fetch, multi-prime helpers, SP800-56B derive functions, FIPS guards.
- **Integration role:** Primary translation layer between structured params and internal `RSA` state, including PSS restrictions.
- **Risks:** Complex ownership of temporary BN stacks; derive-from-PQ path has strict required params; FIPS/non-FIPS behavior diverges.
- **Study notes:** Pay special attention to remaining-elements stack checks and error paths to understand memory safety guarantees.

### `sources/security/openssl/crypto/rsa/rsa_chk.c`
- **Purpose:** RSA key validation entry points (public/private/pairwise), with detailed non-FIPS multiprime consistency checks.
- **Important symbols/config:** `rsa_validate_keypair_multiprime`, `RSA_check_key_ex`, `ossl_rsa_validate_*`.
- **Dependencies:** BN primality/LCM/mod checks; SP800-56B validators in FIPS mode.
- **Integration role:** Used by high-level key checks and security gating before cryptographic use.
- **Risks:** Expensive checks; correctness depends on handling multi-prime invariants (`n`, CRT params, inverse relations).
- **Study notes:** Non-FIPS path is mathematically explicit; FIPS path delegates to SP800-56B module routines.

### `sources/security/openssl/crypto/rsa/rsa_crpt.c`
- **Purpose:** Core low-level RSA operation wrappers and blinding setup.
- **Important symbols/config:** `RSA_public_encrypt/private_decrypt/...`, `RSA_setup_blinding`, `RSA_bits`, `RSA_size`.
- **Dependencies:** `RSA_METHOD` dispatch, BN modular inverse, BN blinding APIs.
- **Integration role:** Stable public C API surface forwarding into selected RSA method implementation.
- **Risks:** Correctness/security depends on method callbacks; blinding setup uses derived `e` fallback and must avoid leaks.
- **Study notes:** This file is thin dispatch plus blinding prep, not the exponentiation logic itself.

### `sources/security/openssl/crypto/rsa/rsa_depr.c`
- **Purpose:** Deprecated compatibility wrapper for old `RSA_generate_key`.
- **Important symbols/config:** `RSA_generate_key` builds BN from `unsigned long e_value`, then calls `RSA_generate_key_ex`.
- **Dependencies:** BN APIs, callback compatibility (`BN_GENCB_set_old`).
- **Integration role:** Preserves legacy API behavior while routing to modern generator.
- **Risks:** Legacy callback semantics and `unsigned long` bit-width handling.
- **Study notes:** Useful for ABI compatibility analysis, not modern keygen flow design.

### `sources/security/openssl/crypto/rsa/rsa_err.c`
- **Purpose:** Registers RSA reason strings for OpenSSL error stack.
- **Important symbols/config:** `RSA_str_reasons[]`, `ossl_err_load_RSA_strings`.
- **Dependencies:** ERR framework (`ERR_PACK`, `ERR_load_strings_const`).
- **Integration role:** Human-readable diagnostics for RSA failures across module.
- **Risks:** Generated file; manual edits are overwritten.
- **Study notes:** Map raised reason codes in other files back to user-facing text here.

### `sources/security/openssl/crypto/rsa/rsa_gen.c`
- **Purpose:** RSA key generation (2-prime and multi-prime), derivation of CRT params, and pairwise consistency test.
- **Important symbols/config:** `RSA_generate_key_ex`, `RSA_generate_multi_prime_key`, `rsa_multiprime_keygen`, `ossl_rsa_multiprime_derive`, `rsa_keygen_pairwise_test`.
- **Dependencies:** BN prime generation/math, SP800-56B generator, self-test callbacks.
- **Integration role:** Main key creation engine; selects legacy vs SP800-56B path based on mode and key properties.
- **Risks:** Complex multiprime bookkeeping, retries/bit-length shaping loops, sensitive cleanup after failed pairwise test.
- **Study notes:** Decision branch for SP800-56B vs legacy multiprime path is important for compliance reasoning.

### `sources/security/openssl/crypto/rsa/rsa_lib.c`
- **Purpose:** Core RSA object lifecycle, getters/setters, security-bits computation, context controls, and parameter assembly utilities.
- **Important symbols/config:** `RSA_new/free/up_ref`, `RSA_set0_*`, `RSA_get0_*`, `RSA_security_bits`, `ossl_ifc_ffc_compute_security_bits`, `ossl_rsa_set0_all_params`, EVP_PKEY_CTX RSA control wrappers.
- **Dependencies:** refcount/locking, BN, EVP context APIs, multi-prime helpers.
- **Integration role:** Foundational state management API used by nearly all RSA modules.
- **Risks:** Ownership-transfer APIs (`set0`) are easy to misuse; multi-prime replacement frees old structures; legacy/provider control semantics differ.
- **Study notes:** Read this with `rsa_local.h` to understand struct invariants and `dirty_cnt` semantics.

### `sources/security/openssl/crypto/rsa/rsa_local.h`
- **Purpose:** Internal RSA private header: structs, constants, and cross-file function declarations.
- **Important symbols/config:** `RSA_MAX_PRIME_NUM`, `RSA_PRIME_INFO`, internal `struct rsa_st`, `struct rsa_meth_st`, ACVP test struct, PSS helper prototypes.
- **Dependencies:** Internal `crypto/rsa.h`, BN/EVP internals.
- **Integration role:** Contract layer tying RSA implementation files together.
- **Risks:** Changes here ripple widely; FIPS/non-FIPS conditional fields alter layout/available features.
- **Study notes:** Best starting point for understanding data model and module boundaries.

### `sources/security/openssl/crypto/rsa/rsa_meth.c`
- **Purpose:** Accessors/mutators for customizable `RSA_METHOD` objects.
- **Important symbols/config:** `RSA_meth_new/dup/free`, `RSA_meth_set_*` and `RSA_meth_get_*` for operation callbacks.
- **Dependencies:** `rsa_local.h`, OpenSSL alloc/err infra.
- **Integration role:** Enables pluggable RSA backends/engines in legacy architecture.
- **Risks:** Function-pointer misconfiguration can break security-critical operations.
- **Study notes:** Mostly mechanical API layer; behavior comes from callback targets.

### `sources/security/openssl/crypto/rsa/rsa_mp.c`
- **Purpose:** Multi-prime RSA helper object allocation/free and prime-product recomputation.
- **Important symbols/config:** `ossl_rsa_multip_info_new/free`, `ossl_rsa_multip_calc_product`, `ossl_rsa_multip_cap`.
- **Dependencies:** BN math and secure BN allocation.
- **Integration role:** Supports multiprime keygen/import/validation paths.
- **Risks:** Incorrect `pp` products break CRT recombination; cap logic constrains accepted prime counts by key size.
- **Study notes:** `ossl_rsa_multip_cap()` is a key policy function used in validation/keygen checks.

### `sources/security/openssl/crypto/rsa/rsa_mp_names.c`
- **Purpose:** Static name tables for multi-prime RSA parameter keys used in OSSL_PARAM conversion.
- **Important symbols/config:** `ossl_rsa_mp_factor_names`, `ossl_rsa_mp_exp_names`, `ossl_rsa_mp_coeff_names`.
- **Dependencies:** `openssl/core_names.h`.
- **Integration role:** Shared canonical key-name mapping for import/export builders.
- **Risks:** FIPS guards remove higher-index names; callers must handle truncated availability.
- **Study notes:** Keeps param naming centralized, reducing string mismatch bugs.

### `sources/security/openssl/crypto/rsa/rsa_none.c`
- **Purpose:** No-padding encode/decode helpers.
- **Important symbols/config:** `RSA_padding_add_none`, `RSA_padding_check_none`.
- **Dependencies:** error raising and memory ops.
- **Integration role:** Used when raw RSA operations (`RSA_NO_PADDING`) are requested.
- **Risks:** No semantic security; strict size requirements can cause easy misuse.
- **Study notes:** Minimal logic but security-sensitive because callers may expose raw RSA oracle behavior.

### `sources/security/openssl/crypto/rsa/rsa_oaep.c`
- **Purpose:** OAEP encode/decode and MGF1 implementation with constant-time decode behavior.
- **Important symbols/config:** `ossl_rsa_padding_add_PKCS1_OAEP_mgf1_ex`, `RSA_padding_check_PKCS1_OAEP_mgf1`, `PKCS1_MGF1`.
- **Dependencies:** EVP digest API, RNG, constant-time helpers, FIPS digest restrictions.
- **Integration role:** Implements RSAES-OAEP padding transform for encryption/decryption paths.
- **Risks:** Side-channel resistance depends on constant-time decode path; digest selection constraints differ in FIPS mode.
- **Study notes:** Decode path explicitly handles error-oracle hardening (Manger/Bleichenbacher context).

### `sources/security/openssl/crypto/rsa/rsa_ossl.c`
- **Purpose:** Default software RSA_METHOD implementation: encrypt/decrypt/sign/verify primitives, CRT exponentiation, blinding, default-method registration.
- **Important symbols/config:** `rsa_pkcs1_ossl_meth`, `rsa_ossl_public_encrypt`, `rsa_ossl_private_decrypt`, `rsa_ossl_mod_exp`, per-thread blinding sparse array helpers.
- **Dependencies:** BN modexp/Montgomery, padding modules, HMAC/SHA for implicit rejection KDK, thread/lock infra.
- **Integration role:** Core execution backend for legacy RSA operations and default method returned by `RSA_get_default_method`.
- **Risks:** Extremely security-critical and complex; CRT verification fallback path prevents fault leakage; blinding/thread cache correctness is essential.
- **Study notes:** For attack-surface study, focus on private decrypt path, implicit rejection handling, and CRT recombination + verification.

### `sources/security/openssl/crypto/rsa/rsa_pk1.c`
- **Purpose:** PKCS#1 v1.5 padding add/check (type 1 and 2), implicit-rejection variant, TLS premaster handling.
- **Important symbols/config:** `RSA_padding_add/check_PKCS1_type_1`, `ossl_rsa_padding_add_PKCS1_type_2_ex`, `ossl_rsa_padding_check_PKCS1_type_2`, `_TLS` variant.
- **Dependencies:** constant-time helpers, RNG, HMAC/SHA PRF for synthetic plaintext generation.
- **Integration role:** Used by RSA private/public operations for classic PKCS#1 modes and TLS compatibility behavior.
- **Risks:** Padding-oracle hardening is delicate; synthetic plaintext path must stay constant-time and deterministic from KDK.
- **Study notes:** Distinguish classic check API (can fail) from implicit-reject API (returns synthetic message).

### `sources/security/openssl/crypto/rsa/rsa_prn.c`
- **Purpose:** RSA key printing wrappers.
- **Important symbols/config:** `RSA_print_fp`, `RSA_print` via temporary `EVP_PKEY`.
- **Dependencies:** BIO, EVP print routines.
- **Integration role:** Diagnostic output bridge from low-level RSA to EVP printing stack.
- **Risks:** Mainly I/O failure handling; limited security relevance.
- **Study notes:** Confirms printing path is EVP-based, not standalone formatting logic.

### `sources/security/openssl/crypto/rsa/rsa_pss.c`
- **Purpose:** RSASSA-PSS encode/verify operations plus modern internal `RSA_PSS_PARAMS_30` default/restriction helpers.
- **Important symbols/config:** `RSA_verify_PKCS1_PSS_mgf1`, `ossl_rsa_padding_add_PKCS1_PSS_mgf1`, `ossl_rsa_pss_params_30_*`.
- **Dependencies:** EVP digest/RNG, PKCS1_MGF1, BN bit logic.
- **Integration role:** Implements PSS cryptographic transform and shared PSS parameter policy state.
- **Risks:** Salt-length special values are nuanced; incorrect handling can break interoperability or compliance.
- **Study notes:** Negative `sLen` values are semantic control codes; verify/sign treat some values differently.

### `sources/security/openssl/crypto/rsa/rsa_saos.c`
- **Purpose:** Sign/verify arbitrary ASN.1 OCTET STRING using RSA PKCS#1 v1.5 primitives.
- **Important symbols/config:** `RSA_sign_ASN1_OCTET_STRING`, `RSA_verify_ASN1_OCTET_STRING`.
- **Dependencies:** ASN.1 OCTET STRING DER encode/decode, RSA private/public primitive calls.
- **Integration role:** Legacy utility API for non-digest-specific RSA signing formats.
- **Risks:** Legacy scheme; strict signature length and PKCS#1 v1.5 security caveats.
- **Study notes:** Mostly wrapper glue around DER packaging + low-level RSA.

### `sources/security/openssl/crypto/rsa/rsa_schemes.c`
- **Purpose:** Map OAEP/PSS digest/mask schemes between method names and NIDs.
- **Important symbols/config:** `ossl_rsa_oaeppss_md2nid`, `ossl_rsa_oaeppss_nid2name`, `ossl_rsa_mgf_nid2name`; RFC 8017-aligned whitelist.
- **Dependencies:** EVP_MD `is_a`, core name constants, OSSL_ITEM tables.
- **Integration role:** Shared translation utility for parameter import/export and restriction enforcement.
- **Risks:** Limited algorithm table means unsupported names resolve to `NID_undef`.
- **Study notes:** This is policy encoding for permitted OAEP/PSS digest identifiers, not cryptographic computation.

