# Research: sources/security/openssl/crypto/ec/ecdsa_ossl.c

Source group: `group-026858-048e26110628`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/ec/ec_key.c`
- **Purpose:** Core `EC_KEY` lifecycle and behavior: allocation, copy/refcount/free, key generation, key validation, key material setters/getters, and EC key serialization helpers.
- **Important symbols/config:** `EC_KEY_new*_ex`, `EC_KEY_free`, `EC_KEY_generate_key`, `ec_generate_key`, `ossl_ec_key_*_check*`, `EC_KEY_set_private_key`, `EC_KEY_set_public_key`; `dirty_cnt` increments on material changes; `#ifdef FIPS_MODULE` forces pairwise/PCT behavior.
- **Dependencies:** `EC_GROUP`/`EC_POINT` ops, BN secure APIs, `EC_KEY_METHOD` hooks, self-test APIs (`OSSL_SELF_TEST_*`), ECDSA sign/verify path for pairwise test.
- **Integration role:** Main bridge between abstract EC objects and method-specific implementations (`group->meth`, `key->meth`), plus provider-facing change tracking (`dirty_cnt`).
- **Risks:** Legacy/deprecated low-level API surface; many behavior branches via method pointers; deliberate legacy quirk (`EC_KEY_set_private_key(NULL)` returns `0`); correctness depends on caller setting valid group parameters.
- **Study notes:** Focus on constant-time handling in `EC_KEY_set_private_key` (flag + fixed-size expansion), SM2 range special case, and FIPS pairwise/KAT flow after keygen.

### `sources/security/openssl/crypto/ec/ec_kmeth.c`
- **Purpose:** Defines and manages `EC_KEY_METHOD` dispatch table (keygen/ECDH/ECDSA) and default method selection.
- **Important symbols/config:** `openssl_ec_key_method`, `default_ec_key_meth`, `EC_KEY_set_method`, `EC_KEY_METHOD_set_*`/`get_*`, `ECDH_compute_key`.
- **Dependencies:** `ec_local.h` method structs, ECDH/ECDSA internal implementations (`ossl_*`), refcount/ex_data creation in key constructor.
- **Integration role:** Central pluggability point for custom EC key behavior and legacy ENGINE-era method overrides.
- **Risks:** Global mutable default method can affect process-wide behavior; `EC_KEY_set_method` replaces behavior at runtime and depends on correct `finish/init`.
- **Study notes:** Track how this file connects to `EC_KEY_new_*` and wrapper APIs (`ecdsa_sign.c`, `ecdsa_vrf.c`) via `eckey->meth`.

### `sources/security/openssl/crypto/ec/ec_lib.c`
- **Purpose:** Generic EC object API layer for `EC_GROUP` and `EC_POINT`: create/free/copy/compare, parameter import/export, arithmetic dispatch, metadata.
- **Important symbols/config:** `ossl_ec_group_new_ex`, `EC_GROUP_set_generator`, `EC_GROUP_cmp`, `EC_POINT_*` wrappers, `EC_GROUP_new_from_params`, `EC_GROUP_to_params`, `ossl_ec_group_do_inverse_ord`.
- **Dependencies:** `EC_METHOD` callbacks, BN/BN_CTX, OSSL_PARAM framework, named-curve resolution helpers, wNAF fallback from `ec_mult.c`.
- **Integration role:** Core dispatch and validation layer used by ECDH/ECDSA/keygen code; also key interface between explicit and named curve representations.
- **Risks:** Subtle behavior around explicit-vs-named conversion; cofactor guessing can set unknown cofactor (`0`) when uncertain; many error returns rely on method implementations being complete/correct.
- **Study notes:** Study `EC_GROUP_new_from_params` path carefully (FIPS vs non-FIPS behavior), and `EC_POINT_mul` fallback logic.

### `sources/security/openssl/crypto/ec/ec_local.h`
- **Purpose:** Internal EC subsystem contract: private struct layouts, method vtables, flags, and internal function prototypes.
- **Important symbols/config:** `struct ec_method_st`, `struct ec_group_st`, `struct ec_key_st`, `struct ec_point_st`; flags `EC_FLAGS_DEFAULT_OCT`, `EC_FLAGS_CUSTOM_CURVE`, `EC_FLAGS_NO_SIGN`.
- **Dependencies:** BN, EC public headers, refcount internals, per-method implementation files (`ecp_*`, `ec_mult.c`, ECDH/ECDSA files).
- **Integration role:** Shared ABI for all internal EC modules; virtually every EC file depends on this.
- **Risks:** Method-pointer contract is large and easy to violate; compatibility checks (`ec_point_is_compat`) are critical for object safety; any struct change has broad blast radius.
- **Study notes:** Use this as the map first; then trace concrete method tables in `ecp_mont.c`/`ecp_nist.c`.

### `sources/security/openssl/crypto/ec/ec_mult.c`
- **Purpose:** Scalar and multi-scalar multiplication engines: constant-time Montgomery ladder path and wNAF interleaving/precomputation path.
- **Important symbols/config:** `ossl_ec_scalar_mul_ladder`, `ossl_ec_wNAF_mul`, `ossl_ec_wNAF_precompute_mult`, `EC_PRE_COMP`, `EC_window_bits_for_scalar_size`.
- **Dependencies:** BN constant-time helpers, `EC_POINT` arithmetic callbacks, optional coordinate blinding (`ossl_ec_point_blind_coordinates`).
- **Integration role:** Performance and side-channel core for ECDH/ECDSA/keygen multiplications when method-specific `mul` is absent.
- **Risks:** Very sensitive side-channel surface; correctness and timing depend on fixed-top handling, conditional swaps, and input scalar range assumptions.
- **Study notes:** Separate mental model into two paths: secret-scalar ladder shortcuts vs generic wNAF batch multiplication.

### `sources/security/openssl/crypto/ec/ec_oct.c`
- **Purpose:** Point encoding/decoding and compressed-coordinate helpers.
- **Important symbols/config:** `EC_POINT_point2oct`, `EC_POINT_oct2point`, `EC_POINT_set_compressed_coordinates`, `EC_POINT_point2buf`; default-oct fallback via `EC_FLAGS_DEFAULT_OCT`.
- **Dependencies:** Method callbacks plus simple GFp/GF2m helpers in `ecp_smpl`/`ec2_smpl`.
- **Integration role:** Serialization boundary for point transport and key import/export paths.
- **Risks:** Compatibility and format handling errors can reject valid inputs; GF2m support is compile-time gated.
- **Study notes:** Note dispatch precedence: custom method callbacks vs default simple codecs.

### `sources/security/openssl/crypto/ec/ec_print.c`
- **Purpose:** Hex conversion helpers for EC points.
- **Important symbols/config:** `EC_POINT_point2hex`, `EC_POINT_hex2point`.
- **Dependencies:** `EC_POINT_point2buf`/`oct2point`, `OPENSSL_hexstr2buf_ex`, allocation/clear-free helpers.
- **Integration role:** Utility/debug formatting layer, not core cryptographic computation.
- **Risks:** Input hex parsing failures; memory handling around temporary octet buffer.
- **Study notes:** Straight adapter file; useful for tooling/tests rather than runtime crypto logic.

### `sources/security/openssl/crypto/ec/ecdh_kdf.c`
- **Purpose:** X9.63 ECDH KDF adapter via provider KDF framework.
- **Important symbols/config:** `ossl_ecdh_kdf_X9_63`, deprecated alias `ECDH_KDF_X9_62`; fetches `OSSL_KDF_NAME_X963KDF`, sets digest/key/info params.
- **Dependencies:** `EVP_KDF_fetch`, `EVP_KDF_CTX`, `OSSL_PARAM`, digest naming.
- **Integration role:** Post-ECDH shared-secret expansion step for legacy and internal call sites.
- **Risks:** Depends on provider availability/property query; null/invalid digest handling upstream is critical.
- **Study notes:** This file is mostly provider-plumbing; algorithmic behavior delegated to KDF provider.

### `sources/security/openssl/crypto/ec/ecdh_ossl.c`
- **Purpose:** ECDH shared-secret computation (method dispatch + simple fallback implementation).
- **Important symbols/config:** `ossl_ecdh_compute_key`, `ossl_ecdh_simple_compute_key`; optional `EC_FLAG_COFACTOR_ECDH`.
- **Dependencies:** EC scalar multiplication (`EC_POINT_mul`), affine extraction, BN formatting to fixed field length.
- **Integration role:** Core ECDH primitive used by higher-level APIs/method tables.
- **Risks:** Correct peer public key validation must happen at higher layers; infinity/arithmetic failures must be handled strictly.
- **Study notes:** SP800-56A step comments are embedded; implementation returns x-coordinate byte string padded to field size.

### `sources/security/openssl/crypto/ec/ecdsa_ossl.c`
- **Purpose:** Full ECDSA implementation: setup, sign, deterministic sign support, DER-safe verify, low-level verify math.
- **Important symbols/config:** `ecdsa_sign_setup`, `ossl_ecdsa_simple_sign_sig`, `ossl_ecdsa_simple_verify_sig`, deterministic nonce options (`RFC6979` and fixed-top nonce path), retry cap `MAX_ECDSA_SIGN_RETRIES`.
- **Dependencies:** EC multiplication, modular inverse modulo group order, Montgomery order arithmetic (`group->mont_data`), deterministic nonce helpers.
- **Integration role:** Main ECDSA engine wired into `EC_KEY_METHOD` default table.
- **Risks:** Nonce generation path is critical; any failure can leak private key in signatures; assumptions on group order and `mont_data` validity are security-sensitive.
- **Study notes:** Verify path enforces DER canonicalization in `ossl_ecdsa_verify`; signing path handles digest truncation to order bits.

### `sources/security/openssl/crypto/ec/ecdsa_sign.c`
- **Purpose:** Thin public/deprecated API wrappers for ECDSA signing operations.
- **Important symbols/config:** `ECDSA_do_sign(_ex)`, `ECDSA_sign(_ex)`, `ECDSA_sign_setup`; all dispatch via `eckey->meth`.
- **Dependencies:** `EC_KEY_METHOD` hooks and error reporting.
- **Integration role:** Legacy API façade above `ecdsa_ossl.c` or alternate method implementations.
- **Risks:** Behavior fully depends on method table correctness; null/missing method gives operation-not-supported errors.
- **Study notes:** Minimal logic here; real crypto is elsewhere.

### `sources/security/openssl/crypto/ec/ecdsa_vrf.c`
- **Purpose:** Thin public/deprecated API wrappers for ECDSA verify operations.
- **Important symbols/config:** `ECDSA_do_verify`, `ECDSA_verify` via `eckey->meth->verify_sig/verify`.
- **Dependencies:** Method table dispatch and error raising.
- **Integration role:** Legacy verify façade paired with `ecdsa_sign.c`.
- **Risks:** Same dispatch dependency risks as sign wrappers.
- **Study notes:** Keep in mind return semantics (`1` valid, `0` invalid, `-1` error).

### `sources/security/openssl/crypto/ec/eck_prn.c`
- **Purpose:** Human-readable printing of EC parameters/keys (BIO/FILE variants), mostly deprecated compatibility.
- **Important symbols/config:** `ECPKParameters_print*`, `EC_KEY_print_fp`, `ECParameters_print_fp`, explicit/named curve output logic.
- **Dependencies:** BIO, ASN1 BN printing, EC group/point getters, point-to-oct conversion.
- **Integration role:** Diagnostics and interoperability tooling output.
- **Risks:** Mainly formatting/memory errors; no cryptographic core logic.
- **Study notes:** Interesting for understanding parameter representation differences (OID named curve vs explicit fields).

### `sources/security/openssl/crypto/ec/ecp_mont.c`
- **Purpose:** Prime-field EC method using Montgomery field arithmetic backend.
- **Important symbols/config:** `EC_GFp_mont_method` table, `ossl_ec_GFp_mont_group_set_curve`, `*_field_mul/sqr/inv/encode/decode/set_to_one`.
- **Dependencies:** `ossl_ec_GFp_simple_*` point/group ops, BN Montgomery context APIs.
- **Integration role:** Method implementation selected for compatible curves/groups; provides efficient modular arithmetic primitives used by generic point ops.
- **Risks:** Requires proper initialization of `field_data1/field_data2`; inversion relies on FLT exponentiation and must reject non-invertible zero.
- **Study notes:** Good example of mixing generic EC point formulas with specialized field ops via method table.

### `sources/security/openssl/crypto/ec/ecp_nist.c`
- **Purpose:** Prime-field EC method optimized for NIST primes via specialized reduction functions.
- **Important symbols/config:** `EC_GFp_nist_method`, `ossl_ec_GFp_nist_group_set_curve`, `ossl_ec_GFp_nist_field_mul/sqr`, `group->field_mod_func`.
- **Dependencies:** BN NIST prime constants/mod reducers (`BN_nist_mod_*`), simple GFp method ops.
- **Integration role:** Alternative method backend improving performance on recognized NIST prime fields.
- **Risks:** Rejects non-NIST primes (`EC_R_NOT_A_NIST_PRIME`); wrong method selection can affect performance and potentially hardening profile.
- **Study notes:** Method keeps point arithmetic generic; only modular reduction path is specialized.

