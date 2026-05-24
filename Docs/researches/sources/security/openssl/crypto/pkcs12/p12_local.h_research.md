# Research: sources/security/openssl/crypto/pkcs12/p12_local.h

Source group: `group-026900-804ea3cef71b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/pkcs12/build.info`
- **Purpose:** Build manifest for PKCS#12 implementation files within `libcrypto`.
- **Important symbols/configuration:** `LIBS=../../libcrypto`; `SOURCE[../../libcrypto]=...` lists all PKCS#12 source units.
- **Dependencies:** OpenSSL build system resolves this into `libcrypto` objects.
- **Integration role:** Defines the compilation boundary of the PKCS#12 subsystem.
- **Risks:** Missing/extra file entries here can silently omit functionality or break linkage.
- **Study notes:** Use this as the module index before tracing call paths across files.

### `sources/security/openssl/crypto/pkcs12/p12_add.c`
- **Purpose:** Pack/unpack PKCS#12 safebags and authsafes into/from PKCS7 containers; handle encrypted and plaintext safe content.
- **Important symbols/configuration:** `PKCS12_item_pack_safebag`, `PKCS12_pack_p7data`, `PKCS12_pack_p7encdata_ex`, `PKCS12_unpack_*`, `PKCS12_decrypt_skey_ex`, `PKCS12_pack_authsafes`, `PKCS12_unpack_authsafes`.
- **Dependencies:** ASN.1 pack/unpack APIs, PKCS7 internals/context APIs, PBE setup (`PKCS5_pbe*`), EVP cipher fetch.
- **Integration role:** Core serialization bridge between bag-level objects and outer PKCS12/PKCS7 envelope structures.
- **Risks:** Strict content-type checks reject malformed/alternate inputs; error-path ownership is delicate; encrypted path depends on algorithm/provider availability.
- **Study notes:** Track how `libctx/propq` is propagated (`ossl_pkcs7_ctx_propagate`) to understand provider-aware behavior.

### `sources/security/openssl/crypto/pkcs12/p12_asn.c`
- **Purpose:** ASN.1 schema definitions and encode/decode scaffolding for PKCS12 structures.
- **Important symbols/configuration:** ASN1 templates for `PKCS12`, `PKCS12_MAC_DATA`, `PKCS12_BAGS`, `PKCS12_SAFEBAG`, `PKCS12_SAFEBAGS`, `PKCS12_AUTHSAFES`; custom `PKCS12_free`.
- **Dependencies:** `asn1t` macros, PKCS7 type definitions, internal `p12_local.h` structure layout.
- **Integration role:** Canonical wire-format mapping for all higher-level create/parse code.
- **Risks:** ADB (algorithm-dependent body) dispatch depends on correct OID/type matching; `PKCS12_free` manages `authsafes->ctx.propq` manually.
- **Study notes:** Read this first to understand field unions and which bag OIDs map to which ASN.1 payload types.

### `sources/security/openssl/crypto/pkcs12/p12_attr.c`
- **Purpose:** Helpers to add/read safe bag and PKCS8 attributes (friendly name, local key id, CSP name, custom attrs).
- **Important symbols/configuration:** `PKCS12_add_localkeyid`, `PKCS12_add_friendlyname_*`, `PKCS8_add_keyusage`, `PKCS12_get_friendlyname`, `PKCS12_SAFEBAG_get0_attrs`, `PKCS12_SAFEBAG_set0_attrs`.
- **Dependencies:** X509 attribute stack APIs (`X509at_*`), PKCS8 attribute APIs, UTF/BMP conversion util.
- **Integration role:** Metadata layer used by create/parse routines to bind keys, cert labels, and vendor attributes.
- **Risks:** Encoding mismatch (BMP vs UTF8/ASCII) can make names unreadable or rejected; `set0` transfers ownership semantics.
- **Study notes:** FriendlyName retrieval is BMP-only in `PKCS12_get_friendlyname`, so mixed encodings need care.

### `sources/security/openssl/crypto/pkcs12/p12_crpt.c`
- **Purpose:** Legacy PKCS#12 PBE key/IV derivation and cipher context initialization from ASN.1 PBEPARAM.
- **Important symbols/configuration:** `PKCS12_PBE_keyivgen_ex`, wrapper `PKCS12_PBE_keyivgen`.
- **Dependencies:** `PBEPARAM` ASN.1 decode, `PKCS12_key_gen_utf8_ex`, EVP cipher API, cleanse calls.
- **Integration role:** Supplies low-level decrypt/encrypt key schedule for PKCS12 PBE algorithms.
- **Risks:** Assumes valid digest/cipher inputs from caller; iteration/salt parsing errors fail hard.
- **Study notes:** Key and IV use different PKCS12 IDs (`PKCS12_KEY_ID`, `PKCS12_IV_ID`) derived from same password/salt.

### `sources/security/openssl/crypto/pkcs12/p12_crt.c`
- **Purpose:** High-level PKCS#12 construction (`PKCS12_create*`) from key/cert/CA inputs.
- **Important symbols/configuration:** `PKCS12_create_ex2`, `PKCS12_add_cert`, `PKCS12_add_key_ex`, `PKCS12_add_safe_ex`, `PKCS12_add_safes_ex`; defaults to AES-256-CBC and `PKCS12_DEFAULT_ITER`.
- **Dependencies:** X509/PKEY conversion and validation, safebag creators, PKCS7 safe packers, MAC setup.
- **Integration role:** Main assembly pipeline for generating complete `.p12` objects.
- **Risks:** Callback can remove or reject bags; ownership transitions (bag/p8/safe stacks) are error-prone; SHA-1 digest still used for derived keyid when key+cert provided.
- **Study notes:** The flow is cert bags -> encrypted cert safe -> key bag safe -> authsafe pack -> optional MAC.

### `sources/security/openssl/crypto/pkcs12/p12_decr.c`
- **Purpose:** Generic PKCS12 PBE encrypt/decrypt helpers for ASN.1 objects and raw buffers.
- **Important symbols/configuration:** `PKCS12_pbe_crypt_ex`, `PKCS12_item_decrypt_d2i_ex`, `PKCS12_item_i2d_encrypt_ex`.
- **Dependencies:** EVP PBE init/update/final APIs, ASN.1 i2d/d2i, optional tracing (`PKCS12_DECRYPT`), AEAD/MAC-capable cipher controls.
- **Integration role:** Shared cryptographic engine used by keybag decrypt/encrypt and encrypted safe processing.
- **Risks:** Integer-sized length math (`inlen + block + mac`) can be sensitive with huge inputs; wrong password path reports specific cipherfinal error text.
- **Study notes:** Handles ciphers with appended MAC tags (not only classic CBC PBE).

### `sources/security/openssl/crypto/pkcs12/p12_init.c`
- **Purpose:** Initialize outer PKCS12 container and bind PKCS7 context properties.
- **Important symbols/configuration:** `PKCS12_init_ex`, `PKCS12_init`, `ossl_pkcs12_get0_pkcs7ctx`; sets version `3`.
- **Dependencies:** `PKCS12_new`, PKCS7 context setters (`ossl_pkcs7_set0_libctx`, `ossl_pkcs7_set1_propq`).
- **Integration role:** Entry point for creating a blank, provider-context-aware PKCS12 object.
- **Risks:** Only `NID_pkcs7_data` authsafe mode is accepted; other modes return unsupported error.
- **Study notes:** Context is stored in `authsafes->ctx`, then reused by later decode/crypto operations.

### `sources/security/openssl/crypto/pkcs12/p12_key.c`
- **Purpose:** PKCS12 key derivation helpers across ASCII/UTF-8/Unicode password forms.
- **Important symbols/configuration:** `PKCS12_key_gen_asc_ex`, `PKCS12_key_gen_utf8_ex`, `PKCS12_key_gen_uni_ex`; derives via provider KDF `"PKCS12KDF"` with params (`DIGEST`, `PASSWORD`, `SALT`, `PKCS12_ID`, `ITER`).
- **Dependencies:** EVP_KDF fetch/derive, conversion helpers `OPENSSL_asc2uni`/`OPENSSL_utf82uni`, trace hooks.
- **Integration role:** Fundamental primitive used by PBE and MAC code for PKCS#12-compatible key material.
- **Risks:** Requires available provider implementation and valid digest; conversion fallback behavior impacts compatibility/security expectations.
- **Study notes:** UTF-8 path is default for modern flows; output differs by `id` (key/iv/mac diversifier).

### `sources/security/openssl/crypto/pkcs12/p12_kiss.c`
- **Purpose:** “Simplified” parse API to extract private key, end-entity cert, and CA certs from PKCS12.
- **Important symbols/configuration:** `PKCS12_parse`, internal `parse_pk12`, `parse_bags`, `parse_bag`.
- **Dependencies:** MAC verification, safe unpackers, bag accessors/decryptors, X509 key match helpers.
- **Integration role:** User-facing import path used by applications to load `.p12` contents.
- **Risks:** Strict attr type checks can fail parse; only first matching private key is loaded; unsupported bag types are ignored.
- **Study notes:** Empty/NULL password handling intentionally tests both “no password” and “empty string” MAC semantics.

### `sources/security/openssl/crypto/pkcs12/p12_local.h`
- **Purpose:** Internal struct definitions for PKCS12, safebags, and bag unions.
- **Important symbols/configuration:** `PKCS12_MAC_DATA_st`, `PKCS12_st`, `PKCS12_SAFEBAG_st`, `pkcs12_bag_st`, `ossl_pkcs12_get0_pkcs7ctx`.
- **Dependencies:** ASN1, X509, PKCS7 headers.
- **Integration role:** Shared private layout contract across all PKCS12 C units.
- **Risks:** Any layout drift must stay synchronized with ASN.1 templates in `p12_asn.c`.
- **Study notes:** The union fields explain why callers must gate reads with bag OID/NID checks.

### `sources/security/openssl/crypto/pkcs12/p12_mutl.c`
- **Purpose:** MAC generation/verification/setup for PKCS12, including legacy MAC and PBMAC1/PBKDF2 paths.
- **Important symbols/configuration:** `PKCS12_verify_mac`, `PKCS12_set_mac`, `PKCS12_set_pbmac1_pbkdf2`, `PKCS12_gen_mac`, `PKCS12_setup_mac`, `PBMAC1_get1_pbkdf2_param`.
- **Dependencies:** EVP digest/mac APIs (`EVP_Q_mac`), PBKDF2, ASN.1 PBMAC1/PBKDF2 params, RNG, env check `LEGACY_GOST_PKCS12`.
- **Integration role:** Integrity layer for PKCS12 authsafe data.
- **Risks:** Complex algorithm branching (PBMAC1, GOST legacy, classic PKCS12 KDF) increases compatibility corner cases; strict PBMAC1 key length validation can reject malformed files.
- **Study notes:** MAC always computed over `authsafes->d.data`; context (`libctx/propq`) comes from embedded PKCS7 context.

### `sources/security/openssl/crypto/pkcs12/p12_npas.c`
- **Purpose:** Password rotation for existing PKCS12 objects.
- **Important symbols/configuration:** `PKCS12_newpass`, internals `newpass_p12`, `newpass_bag`, `alg_get`.
- **Dependencies:** Safe/bag unpack and repack, PKCS8 decrypt/re-encrypt, algorithm param parsing (`PBE2PARAM`, `PBKDF2PARAM`, `PBEPARAM`), MAC recompute.
- **Integration role:** In-place transformation tool preserving structure/alg characteristics while changing passphrase.
- **Risks:** Only handles certain algorithm parameter forms (e.g., PBKDF2 salt must be OCTET STRING); failure mid-way relies on rollback of `authsafes->d.data`.
- **Study notes:** It preserves per-safe encryption style (data vs encrypted) and mostly reuses existing iteration/salt-length profile.

### `sources/security/openssl/crypto/pkcs12/p12_p8d.c`
- **Purpose:** Decrypt `X509_SIG`-wrapped PKCS8 private key info.
- **Important symbols/configuration:** `PKCS8_decrypt_ex`, `PKCS8_decrypt`.
- **Dependencies:** `X509_SIG_get0`, generic `PKCS12_item_decrypt_d2i_ex`.
- **Integration role:** Thin adapter used by bag parsing and password-change flows.
- **Risks:** Relies on upstream algorithm/parameter correctness; no extra validation beyond generic decrypt/decode path.
- **Study notes:** Keeps provider context/pluggability through `_ex` variant.

### `sources/security/openssl/crypto/pkcs12/p12_p8e.c`
- **Purpose:** Encrypt PKCS8 private key info into `X509_SIG` form with PBE/PBES2 selection logic.
- **Important symbols/configuration:** `PKCS8_encrypt_ex`, `PKCS8_set0_pbe_ex`, plus non-`_ex` wrappers.
- **Dependencies:** PBE alg builders (`PKCS5_pbe_set_ex`, `PKCS5_pbe2_set_iv_ex`), PRF lookup (`EVP_PBE_find`), generic PKCS12 object encryption.
- **Integration role:** Key-shrouding backend for safebag creation and password updates.
- **Risks:** NID/cipher combination errors produce NULL; ownership handoff of `X509_ALGOR *pbe` is critical.
- **Study notes:** When `pbe_nid == -1`, caller must provide cipher; otherwise it may auto-switch to PBES2 for PRF-based NIDs.

### `sources/security/openssl/crypto/pkcs12/p12_sbag.c`
- **Purpose:** Safe bag accessor and constructor APIs (cert/crl/secret/key/shrouded-key/safeContents).
- **Important symbols/configuration:** `PKCS12_SAFEBAG_get*`, `PKCS12_SAFEBAG_create_*`, `PKCS12_SAFEBAG_create_pkcs8_encrypt_ex`.
- **Dependencies:** ASN.1 unpack APIs, X509 context setters, PKCS8 encryption APIs, EVP cipher fetch.
- **Integration role:** Common abstraction layer used by create/parse code to manipulate bag payloads safely by type.
- **Risks:** Many functions return NULL on type mismatch; callers must check NID before dereference.
- **Study notes:** `_get1_*_ex` functions attach `libctx/propq` to decoded X509/X509_CRL objects for provider consistency.

### `sources/security/openssl/crypto/pkcs12/p12_utl.c`
- **Purpose:** Utility conversions (ASCII/UTF-8 <-> BMPString/UTF-16BE) and PKCS12 BIO/FILE encode/decode helpers.
- **Important symbols/configuration:** `OPENSSL_asc2uni`, `OPENSSL_utf82uni`, `OPENSSL_uni2utf8`, `i2d_PKCS12_*`, `d2i_PKCS12_*`.
- **Dependencies:** UTF internal helpers (`ossl_utf8_getc_internal`, `ossl_utf8_putc_internal`), ASN.1 i/o APIs, PKCS7 context getters.
- **Integration role:** Supports password/name encoding compatibility and persistence I/O.
- **Risks:** UTF decode failure falls back to legacy ASCII conversion (compatibility-friendly but can hide encoding issues); length assumptions are strict.
- **Study notes:** `d2i_*_ex` propagates existing `libctx/propq` from `*p12` when provided, preserving provider selection during reloads.

### `sources/security/openssl/crypto/pkcs12/pk12err.c`
- **Purpose:** PKCS12 error reason string table and loader.
- **Important symbols/configuration:** `PKCS12_str_reasons[]`, `ossl_err_load_PKCS12_strings`.
- **Dependencies:** OpenSSL ERR subsystem, generated headers (`pkcs12err.h`).
- **Integration role:** Maps numeric reason codes to readable diagnostics across the PKCS12 module.
- **Risks:** Generated file; manual edits will be overwritten and can desync with reason codes.
- **Study notes:** Useful for correlating raised errors in the above files with runtime messages.

