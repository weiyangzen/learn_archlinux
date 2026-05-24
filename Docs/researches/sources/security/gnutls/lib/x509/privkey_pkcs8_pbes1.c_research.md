# Research: sources/security/gnutls/lib/x509/privkey_pkcs8_pbes1.c

Source group: `group-026681-ed8cba468194`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/lib/x509/pkcs7.c`
- **Purpose:** Full PKCS#7 SignedData lifecycle: init/import/export, certificate/CRL add/remove/read, signature metadata extraction, signing, and verification (direct cert and trust-list based).
- **Important symbols/config:** `ATTR_MESSAGE_DIGEST`, `ATTR_SIGNING_TIME`, `ATTR_CONTENT_TYPE`; `SIGNED_DATA_OID`, `DATA_OID`, `DIGESTED_DATA_OID`; flags like `GNUTLS_PKCS7_EMBED_DATA`, `GNUTLS_PKCS7_INCLUDE_TIME`, `GNUTLS_PKCS7_INCLUDE_CERT`, `GNUTLS_PKCS7_WRITE_SPKI`.
- **Dependencies:** Heavy `libtasn1` node manipulation; internal X.509 helpers (`_gnutls_x509_*`), digest/signature mapping, trust-list verification APIs, private-key signing.
- **Integration role:** Central glue between PKCS#7 container encoding and GnuTLS certificate/signature verification engine.
- **Risks:** Complex fallback parsing for non-standard encapsulated content (including Microsoft CTL style raw extraction); many manual ASN.1 path operations; signer discovery/chain building logic is intricate and error-prone if assumptions shift.
- **Study notes:** Trace key flows: `gnutls_pkcs7_import` → `_decode_pkcs7_signed_data`; `gnutls_pkcs7_verify`/`verify_direct`; `gnutls_pkcs7_sign`; and `reencode` before export.

### `sources/security/gnutls/lib/x509/pkcs7_int.h`
- **Purpose:** Internal PKCS#7/PKCS#8 crypto schema definitions and decrypt/encrypt helper declarations.
- **Important symbols/config:** OID macros (`DATA_OID`, `SIGNED_DATA_OID`, `DIGESTED_DATA_OID`); `schema_id` enum; `pkcs_cipher_schema_st`; `pbe_enc_params`.
- **Dependencies:** Shared with PKCS#8 code paths, PBKDF/parsing helpers, raw PKCS encrypt/decrypt routines.
- **Integration role:** Contract/header layer used by PKCS#8 import/export and PKCS#7 encrypted-data support.
- **Risks:** Schema/OID mapping consistency is critical; wrong enum-to-schema mapping can break interoperability.
- **Study notes:** Cross-read with `privkey_pkcs8*.c` to understand how schema flags map to concrete ciphers/KDFs.

### `sources/security/gnutls/lib/x509/privkey.c`
- **Purpose:** Main X.509 private-key object implementation: init/deinit/copy/import/export/generate/sign/verify helpers across RSA/DSA/EC/EdDSA/X25519/X448/GOST/ML-DSA.
- **Important symbols/config:** `gnutls_x509_privkey_t` state (`params`, `key`, `expanded`, `flags`, `pin`); PEM header constants; generation flags (`GNUTLS_PRIVKEY_FLAG_PROVABLE`, CA/export-compat flags).
- **Dependencies:** ASN.1 parsers, MPI/ECC/PK modules, PKCS#8 and OpenSSL import helpers, PKCS#12 parser, pin callback infra.
- **Integration role:** Core private-key entry point for higher-level GnuTLS APIs and signing operations.
- **Risks:** Multi-format import fallback chain can be hard to reason about; sensitive material lifecycle must stay zeroized; algorithm-specific edge behavior differs (e.g., keys with `key->key == NULL` using PKCS#8-only export).
- **Study notes:** Follow `gnutls_x509_privkey_import2` decision tree, then `generate2` path for SPKI/provable-key behavior.

### `sources/security/gnutls/lib/x509/privkey_openssl.c`
- **Purpose:** Compatibility loader for legacy OpenSSL PEM-encrypted private keys (`DEK-Info` format).
- **Important symbols/config:** `openssl_hash_password` (EVP_BytesToKey-like MD5 chain), `pem_ciphers[]` supported CBC ciphers, `gnutls_x509_privkey_import_openssl`.
- **Dependencies:** Base64/hex decode, cipher API, UTF-8 password normalization, fallback call into generic DER key import.
- **Integration role:** Last-resort compatibility path in `gnutls_x509_privkey_import2`.
- **Risks:** Legacy cryptography (MD5-based KDF) intentionally retained for interoperability; parsing relies on PEM textual markers and padding sanity checks.
- **Study notes:** Useful to compare against PKCS#8 decrypt path to separate “legacy PEM envelope” handling from modern encrypted-key handling.

### `sources/security/gnutls/lib/x509/privkey_pkcs8.c`
- **Purpose:** PKCS#8 import/export (plain and encrypted), including algorithm-specific private-key encoding/decoding and encryption schema plumbing.
- **Important symbols/config:** `PEM_PKCS8`, `PEM_UNENCRYPTED_PKCS8`; `encode_to_private_key_info`; `pkcs8_key_decode`; ML-DSA format flags (`GNUTLS_PKCS_MLDSA_*`).
- **Dependencies:** `pkcs7_int.h` schema functions, ASN.1 PKIX/GNUTLS templates, provable seed attribute codec, keygen/fixup.
- **Integration role:** Canonical cross-algorithm serialization format for private keys.
- **Risks:** Many compatibility branches (RSA-PSS/OAEP params, ECC curve placement quirks, ML-DSA multiple encodings); decryption-error normalization can mask root causes by design.
- **Study notes:** Study in two halves: export pipeline (`_encode_privkey` → `encode_to_private_key_info` → optional encryption) and import pipeline (`pkcs8_key_decode`/`decode_private_key_info`).

### `sources/security/gnutls/lib/x509/privkey_pkcs8_pbes1.c`
- **Purpose:** PBES1 DES-based PKCS#8 decryption support (compatibility only).
- **Important symbols/config:** `_gnutls_read_pbkdf1_params`, `pbkdf1`, `_gnutls_decrypt_pbes1_des_md5_data`, `_gnutls_decrypt_pbes1_des_sha1_data`.
- **Dependencies:** ASN.1 PBES params parser, hash/cipher APIs, PKDF/cipher parameter structs.
- **Integration role:** Legacy decrypt backend selected by PKCS schema parsing.
- **Risks:** Obsolete algorithms; strict parameter checks (8-byte salt, iteration limits) are safety-critical; FIPS state is explicitly marked non-approved for this path.
- **Study notes:** Small, isolated file; easiest place to understand PBES1 behavior and policy stance.

### `sources/security/gnutls/lib/x509/prov-seed.c`
- **Purpose:** Encode/decode RFC8479 “provable seed” private-key attribute.
- **Important symbols/config:** `_x509_encode_provable_seed`, `_x509_decode_provable_seed`; `OID_ATTR_PROV_SEED` consumed elsewhere.
- **Dependencies:** ASN.1 templates (`GNUTLS.ProvableSeed`), digest OID conversion, key parameter storage.
- **Integration role:** Bridges provable key generation metadata into PKCS#8 attributes.
- **Risks:** Oversized seed is ignored (logged) rather than hard-fail; callers must still verify semantic consistency.
- **Study notes:** Pair with `gnutls_x509_privkey_generate2`, `gnutls_x509_privkey_get_seed`, and PKCS#8 attribute encode/decode in `privkey_pkcs8.c`.

### `sources/security/gnutls/lib/x509/prov-seed.h`
- **Purpose:** Internal interface for provable-seed attribute codec.
- **Important symbols/config:** `_x509_encode_provable_seed`, `_x509_decode_provable_seed`.
- **Dependencies:** `gnutls_x509_privkey_t`, `gnutls_datum_t`.
- **Integration role:** Shared declaration boundary between key serialization and seed codec implementation.
- **Risks:** Minimal; correctness depends on matching implementation semantics.
- **Study notes:** Tiny header; main value is discoverability of seed feature linkage.

### `sources/security/gnutls/lib/x509/sign.c`
- **Purpose:** Generic PKIX signing helper for cert/CRL-like ASN.1 objects.
- **Important symbols/config:** `_gnutls_x509_pkix_sign`, `_gnutls_x509_get_tbs`, `_gnutls_x509_crt_get_spki_params`.
- **Dependencies:** ASN.1 node copy/write, SPKI parameter reconciliation, signature entry selection, private-key sign routines.
- **Integration role:** Core signing backend used by X.509 object constructors.
- **Risks:** Parameter mismatch handling (notably RSA-PSS constraints) is security-sensitive; both inner and outer algorithm identifiers must stay consistent.
- **Study notes:** Read with `FIX_SIGN_PARAMS` behavior to understand pre-hashed vs raw-signing branches.

### `sources/security/gnutls/lib/x509/spki.c`
- **Purpose:** SubjectPublicKeyInfo helper object lifecycle and RSA-PSS/RSA-OAEP parameter setters/getters.
- **Important symbols/config:** `gnutls_x509_spki_init/deinit`; `_gnutls_x509_spki_copy/clear`; `gnutls_x509_spki_set/get_rsa_pss_params`; `..._rsa_oaep_params`.
- **Dependencies:** Internal datum copy/free helpers.
- **Integration role:** Parameter carrier used by cert/private-key/signing paths.
- **Risks:** Caller must use algorithm-appropriate getters/setters; OAEP label ownership/copy semantics matter.
- **Study notes:** Small API surface; useful prerequisite for understanding RSA-PSS/OAEP handling in key generation and signing.

### `sources/security/gnutls/lib/x509/supported_exts.gperf`
- **Purpose:** Source list for generated fast lookup of supported certificate extension OIDs.
- **Important symbols/config:** gperf directives set function names `is_ext_oid_supported`, `x509_ext_hash`; includes OIDs like SKID, KU, SAN, EKU, AIA, TLSFEATURES, policies.
- **Dependencies:** gperf code generation during build.
- **Integration role:** Central allowlist reference for extension-support checks.
- **Risks:** Omission/addition here changes what the library treats as “supported”; comments indicate deliberate policy choices (e.g., no specific-policy verification).
- **Study notes:** Check generated output in build artifacts when debugging extension recognition behavior.

### `sources/security/gnutls/lib/x509/time.c`
- **Purpose:** X.509 time parsing/formatting between ASN.1 UTCTime/GeneralizedTime and `time_t`, plus raw DER time emission.
- **Important symbols/config:** `_gnutls_utcTime2gtime`, `_gnutls_x509_generalTime2gtime`, `_gnutls_x509_get_time`, `_gnutls_x509_set_time`, `_gnutls_x509_set_raw_time`.
- **Dependencies:** `libtasn1`, libc time functions (`gmtime_r`, `strftime`) and internal string helpers.
- **Integration role:** Shared utility for cert/CRL validity and signature-time processing.
- **Risks:** 32-bit `time_t` handling clamps far-future dates; parsing has strictness differences (UTCTime optional strict-digit path vs GeneralizedTime checks).
- **Study notes:** Important for debugging date-validation edge cases and interoperability with unusual encodings.

### `sources/security/gnutls/lib/x509/tls_features.c`
- **Purpose:** TLS Features (RFC7633) extension object management and certificate get/set/check helpers.
- **Important symbols/config:** `gnutls_x509_tlsfeatures_init/deinit/get`; `gnutls_x509_crt_get/set_tlsfeatures`; `gnutls_x509_tlsfeatures_check_crt`.
- **Dependencies:** X.509 extension import/export helpers, extension OID lookup (`GNUTLS_X509EXT_OID_TLSFEATURES`).
- **Integration role:** Implements must-staple-like feature propagation and issuer/cert feature-set compatibility checking.
- **Risks:** Superset check is simple linear search and assumes manageable feature counts; behavior depends on extension parsing correctness.
- **Study notes:** `gnutls_x509_tlsfeatures_check_crt` is the policy core: issuer feature set must be subset of certificate feature set.

