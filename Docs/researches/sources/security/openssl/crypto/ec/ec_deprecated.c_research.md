# Research: sources/security/openssl/crypto/ec/ec_deprecated.c

Source group: `group-026857-46d0d4faa947`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/ec/ec_ameth.c`
- **Purpose:** Legacy `EVP_PKEY_ASN1_METHOD` bridge for EC/SM2 key encode/decode, print, compare, key checks, and provider import/export handoff.
- **Important symbols/config:** `ossl_eckey_asn1_meth`, `ossl_sm2_asn1_meth`, `eckey_pub_encode/decode`, `eckey_priv_encode/decode_ex`, `ec_pkey_export_to`, `ec_pkey_import_from`, `ec_pkey_ctrl` (default digest: SM2→SM3 mandatory, EC→SHA-256 default), `EC_PKEY_NO_PARAMETERS`, `EC_FLAG_COFACTOR_ECDH`.
- **Dependencies:** X.509/PKCS#8 (`X509_PUBKEY`, `PKCS8_PRIV_KEY_INFO`), ASN.1 helpers, EC core (`EC_KEY`, `EC_GROUP`, `EC_POINT`), provider param APIs (`OSSL_PARAM_BLD`, `OSSL_PKEY_PARAM_*`), backend helpers in `ec_backend.c`.
- **Integration role:** Critical compatibility layer between legacy `EVP_PKEY` internals and provider keymgmt import/export path.
- **Risks:** Ownership rules are subtle (`set0` transfers), mixed legacy/provider paths can diverge, and point/parameter decode failures surface late. Private-key export padding is security-sensitive and must remain constant-length.
- **Study notes:** Trace `ec_pkey_export_to`/`ossl_ec_key_fromdata` together for constant-time private scalar handling.

## `sources/security/openssl/crypto/ec/ec_asn1.c`
- **Purpose:** ASN.1 schema + DER codec for EC parameters (`ECPKPARAMETERS`, explicit params) and SEC1 private keys, plus ECDSA signature DER encode/decode.
- **Important symbols/config:** ASN.1 templates (`ASN1_SEQUENCE/CHOICE`), `EC_GROUP_get_ecparameters`, `EC_GROUP_new_from_ecparameters`, `d2i/i2d_ECPKParameters`, `d2i/i2d_ECPrivateKey`, `i2o/o2i_ECPublicKey`, `ECDSA_SIG` encode/decode.
- **Dependencies:** ASN.1 framework, BIGNUM, `ec_local.h`, group/point constructors, named-curve lookup (`ossl_ec_curve_nid_from_params`), compile gates `FIPS_MODULE`, `OPENSSL_NO_EC2M`, `OPENSSL_NO_EC_EXPLICIT_CURVES`.
- **Integration role:** Canonical wire-format parser/emitter used by X.509/PKCS#8 and PEM/DER loaders.
- **Risks:** Explicit-parameter parsing is high-risk complexity (field/basis validation, Hasse bound checks, seed edge cases). Backward-compatibility accepts non-ideal historical encodings.
- **Study notes:** Focus on explicit->named curve normalization block; it hardens method selection and serialization behavior.

## `sources/security/openssl/crypto/ec/ec_backend.c`
- **Purpose:** Shared EC “backend” utilities for both legacy ASN.1 methods and provider keymgmt paths.
- **Important symbols/config:** Name↔ID maps for encoding/point-format/group-check; `ossl_ec_group_todata`, `ossl_ec_group_fromdata`, `ossl_ec_key_fromdata`, `ossl_ec_key_otherparams_fromdata`, `ossl_ec_set_ecdh_cofactor_mode`, `ossl_ec_key_dup`, X.509/PKCS#8 helpers (`ossl_ec_key_param_from_x509_algor`, `ossl_ec_key_from_pkcs8`).
- **Dependencies:** `OSSL_PARAM` APIs, EC/BN internals, X.509 (non-FIPS), property/libctx plumbing.
- **Integration role:** Main conversion boundary between structured provider params and `EC_KEY` internals.
- **Risks:** Param type handling (`UTF8_STRING` vs `UTF8_PTR`) is easy to misuse. Private-key import preallocation/consttime flags are security-critical. Optional-parameter semantics (`include_public`, cofactor mode) affect interoperability.
- **Study notes:** Compare `ossl_ec_group_todata` vs `ec_asn1` explicit encoding to understand dual serialization stacks.

## `sources/security/openssl/crypto/ec/ec_check.c`
- **Purpose:** Domain-parameter and group validation routines.
- **Important symbols/config:** `EC_GROUP_check_named_curve`, `EC_GROUP_check`; FIPS behavior restricts to named NIST curves (`nist_only=1` path).
- **Dependencies:** `ossl_ec_curve_nid_from_params`, BN context, point arithmetic.
- **Integration role:** Validation gate for key/parameter checks in higher EC APIs.
- **Risks:** Non-FIPS path treats `EC_FLAGS_CUSTOM_CURVE` as trusted; that is intentional but pushes responsibility to callers/providers.
- **Study notes:** Understand difference between “matches known curve” vs “mathematically valid custom curve.”

## `sources/security/openssl/crypto/ec/ec_curve.c`
- **Purpose:** Built-in curve registry and curve construction from static domain-parameter tables; includes NIST/SECG/X9.62/WTLS/brainpool/SM2 (subject to build flags).
- **Important symbols/config:** Massive static `EC_CURVE_DATA` blobs, `curve_list` (FIPS vs non-FIPS variants), `EC_GROUP_new_by_curve_name_ex`, `EC_get_builtin_curves`, `ossl_ec_curve_nid_from_params`.
- **Dependencies:** EC group/point constructors, BN, ASN.1 OID lookup for named-curve encoding decisions, optional arch-optimized methods (`nistp256`, `s390x`, etc.).
- **Integration role:** Authoritative source for named-curve metadata and data-driven group instantiation.
- **Risks:** Large compile-time matrix (`FIPS_MODULE`, `OPENSSL_NO_EC2M`, asm-method macros) changes available curves and methods. Any mismatch in table data or cofactor assumptions breaks validation/interop.
- **Study notes:** For maintenance, prioritize `curve_list` selection logic and `ossl_ec_curve_nid_from_params` matching criteria over the raw constants.

## `sources/security/openssl/crypto/ec/ec_cvt.c`
- **Purpose:** Convenience constructors for GF(p)/GF(2^m) groups that choose an EC method and set curve coefficients.
- **Important symbols/config:** `EC_GROUP_new_curve_GFp`, `EC_GROUP_new_curve_GF2m`; method selection uses BN/arch conditions (`OPENSSL_BN_ASM_MONT`, `BN_nist_mod_func`).
- **Dependencies:** `ec_local.h`, BN libctx extraction, EC methods (`EC_GFp_mont_method`, `EC_GFp_nist_method`, `EC_GF2m_simple_method`).
- **Integration role:** Entry point used by parsing/build paths when explicit field parameters are available.
- **Risks:** Performance/security characteristics depend on selected method; compile-time choices materially affect behavior.
- **Study notes:** Cross-check with `ec_curve.c` where named curves may bypass generic setup via specialized `group_full_init`.

## `sources/security/openssl/crypto/ec/ec_deprecated.c`
- **Purpose:** Compatibility wrappers for deprecated point↔BIGNUM conversion APIs.
- **Important symbols/config:** `EC_POINT_point2bn`, `EC_POINT_bn2point`; guarded by `OPENSSL_NO_DEPRECATED_3_0`.
- **Dependencies:** EC octet conversion APIs, BN conversion helpers, heap allocation.
- **Integration role:** Keeps old public API surface working while internally using modern point/octet routines.
- **Risks:** Legacy API encourages less explicit buffer handling; callers may miss point validation context if used carelessly.
- **Study notes:** Prefer `EC_POINT_point2oct`/`oct2point` in new code; this file is maintenance-only.

## `sources/security/openssl/crypto/ec/ec_err.c`
- **Purpose:** Generated EC error reason string table and loader.
- **Important symbols/config:** `EC_str_reasons[]`, `ossl_err_load_EC_strings`, guards `OPENSSL_NO_EC` / `OPENSSL_NO_ERR`.
- **Dependencies:** OpenSSL error subsystem (`ERR_*`).
- **Integration role:** Human-readable diagnostics for all EC modules.
- **Risks:** Generated file; manual edits will be lost and can desync reason codes from headers.
- **Study notes:** When adding new EC errors, update source definitions and regenerate via OpenSSL tooling (`util/mkerr.pl` flow).

