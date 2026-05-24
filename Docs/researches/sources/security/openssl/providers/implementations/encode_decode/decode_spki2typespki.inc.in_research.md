# Research: sources/security/openssl/providers/implementations/encode_decode/decode_spki2typespki.inc.in

Source group: `group-027046-ceb875996d87`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/openssl/providers/implementations/encode_decode/build.info`
- **Purpose:** Build manifest for provider encode/decode objects in `libdefault.a`, with per-goal grouping for encoder vs decoder code.
- **Important symbols/config:** `$ENCODER_GOAL`, `$DECODER_GOAL`; conditional `IF[{- !$disabled{...} -}]` gates for `ec`, `lms`, `ml-dsa`, `ml-kem`; object dependency `DEPEND[encode_key2any.o]=.../der_rsa.h`.
- **Dependencies:** Pulls in core decoder sources (`decode_der2key.c`, PEM/PVK/MSBLOB/SPKI translators) and codec helpers (`lms_codecs.c`, `ml_*_codecs.c`, `ml_common_codecs.c`).
- **Integration role:** Controls algorithm availability at build time and determines which provider dispatch tables exist at runtime.
- **Risks/study notes:** Feature-macro drift can create missing-symbol/runtime capability mismatches; `encode_key2blob.c` only built with EC enabled.

### FILE: `sources/security/openssl/providers/implementations/encode_decode/decode_der2key.c`
- **Purpose:** Main DER-to-key decoder framework for many key types and structures (`type-specific`, `PrivateKeyInfo`, `SubjectPublicKeyInfo`).
- **Important symbols/config:** `der2key_ctx_st`, `keytype_desc_st`, `der2key_decode()`, `der2key_export_object()`, `MAKE_DECODER(...)`, `DO_*` macros; per-key hooks (`check_key`, `adjust_key`, `free_key`).
- **Dependencies:** OpenSSL ASN.1/X509/PKCS8 APIs; provider keymgmt dispatch (`ossl_*_keymgmt_functions`); PQC/LMS codec helpers (`prov/ml_dsa_codecs.h`, `prov/ml_kem_codecs.h`, `prov/lms_codecs.h`).
- **Integration role:** Central adapter from serialized DER to provider key objects; exports via keymgmt `export` so downstream fetch/import pipelines can consume decoded keys.
- **Risks/study notes:** Heavy macro generation increases review complexity; selection-mask semantics (“level-like”) are subtle; error-mark handling intentionally treats many decode failures as non-fatal “empty-handed” outcomes.

### FILE: `sources/security/openssl/providers/implementations/encode_decode/decode_der2key.inc.in`
- **Purpose:** Template that generates DER decoder context-parameter parsing helpers.
- **Important symbols/config:** `produce_param_decoder('der2key_set_ctx_params', ...)` with `OSSL_DECODER_PARAM_PROPERTIES -> propq`.
- **Dependencies:** Perl build helper `OpenSSL::paramnames`.
- **Integration role:** Produces `decode_der2key.inc` consumed by `decode_der2key.c` (`der2key_set_ctx_params_decoder`, param list struct).
- **Risks/study notes:** Parameter schema changes must be synchronized with caller expectations in `set_ctx_params`.

### FILE: `sources/security/openssl/providers/implementations/encode_decode/decode_epki2pki.c`
- **Purpose:** Translates DER `EncryptedPrivateKeyInfo` to `PrivateKeyInfo` payload for further private-key decoding.
- **Important symbols/config:** `ossl_epki2pki_der_decode()`, `epki2pki_ctx_st`, passphrase callback flow, `PKCS12_pbe_crypt_ex` decryption path.
- **Dependencies:** ASN.1/X509 SIG parsing, PKCS8 parsing, provider BIO bridge, callback-based object handoff via `OSSL_PARAM`.
- **Integration role:** Bridge stage in decoder chains (e.g., PEM→DER→EPKI→PKI→key-specific decoder).
- **Risks/study notes:** Passphrase callback behavior is security-critical; incorrect decryption error handling can suppress actionable failure context.

### FILE: `sources/security/openssl/providers/implementations/encode_decode/decode_epki2pki.inc.in`
- **Purpose:** Generates ctx-param parser for EPKI decoder.
- **Important symbols/config:** Supports `OSSL_DECODER_PARAM_PROPERTIES` (`propq`).
- **Dependencies:** `OpenSSL::paramnames` generator.
- **Integration role:** Supplies `epki2pki_set_ctx_params_decoder` used by runtime decoder ctx setup.
- **Risks/study notes:** Minimal schema now; future parameters should preserve backward compatibility in generated struct layout.

### FILE: `sources/security/openssl/providers/implementations/encode_decode/decode_lmsxdr2key.c`
- **Purpose:** Decodes LMS XDR-ish public-key blob input into provider LMS key object.
- **Important symbols/config:** `lmsxdr2key_decode()`, header-first length derivation via `ossl_lms_pubkey_length`, public-key-only selection support.
- **Dependencies:** `crypto/lms.h`, provider BIO/keymgmt export plumbing.
- **Integration role:** Non-DER input path for LMS keys; exports decoded reference through keymgmt `export`.
- **Risks/study notes:** Length/header parsing is strict and fragile to format variants; only public key supported (selection checks enforce this).

### FILE: `sources/security/openssl/providers/implementations/encode_decode/decode_msblob2key.c`
- **Purpose:** Decodes Microsoft BLOB key formats for RSA/DSA into provider keys.
- **Important symbols/config:** `keytype_desc_st`, `ossl_do_blob_header`, `ossl_blob_length`, `IMPLEMENT_MSBLOB(...)`.
- **Dependencies:** PEM-internal blob helpers (`crypto/pem.h`), RSA/DSA low-level decode helpers, provider import/export.
- **Integration role:** Compatibility ingress for legacy MS key blobs into provider keymgmt world.
- **Risks/study notes:** Header/type checks are critical to prevent mis-decoding; selection plus `ispub` routing decides private/public path.

### FILE: `sources/security/openssl/providers/implementations/encode_decode/decode_pem2der.c`
- **Purpose:** First-stage PEM decoder that outputs DER object metadata/payload and dispatches special wrapped formats.
- **Important symbols/config:** `pem_name_map[]`, `pem2der_set_ctx_params` (`propq`, `data_structure`), encrypted-PEM header handling via `PEM_do_header`.
- **Dependencies:** PEM reader/decrypt APIs, bridge calls to `ossl_epki2pki_der_decode` and `ossl_spki2typespki_der_decode`.
- **Integration role:** Entry point for PEM objects; routes to downstream DER translators by structure and selection.
- **Risks/study notes:** Selection-aware dispatch avoids unnecessary password prompts; mapping table coverage directly affects object recognition.

### FILE: `sources/security/openssl/providers/implementations/encode_decode/decode_pem2der.inc.in`
- **Purpose:** Generates PEM decoder ctx-param parser.
- **Important symbols/config:** Parses `OSSL_ENCODER_PARAM_PROPERTIES` and `OSSL_OBJECT_PARAM_DATA_STRUCTURE`.
- **Dependencies:** Paramname generator.
- **Integration role:** Produces helpers used by `pem2der_set_ctx_params`.
- **Risks/study notes:** `data_structure` filtering influences decode chain behavior; mismatched strings can silently skip targeted paths.

### FILE: `sources/security/openssl/providers/implementations/encode_decode/decode_pvk2key.c`
- **Purpose:** Decodes Microsoft PVK private keys (RSA/DSA) with optional encryption.
- **Important symbols/config:** `pvk2key_ctx_st`, `keytype_desc_st`, `pvk2key_decode`, `IMPLEMENT_MS(...)`, PVK encrypt-level params via generated include.
- **Dependencies:** PVK read APIs (`b2i_*_PVK_bio_ex`), passphrase adaptor (`ossl_pw_pvk_password`), provider keymgmt export.
- **Integration role:** Legacy PVK compatibility decoder feeding provider-native key objects.
- **Risks/study notes:** Explicit pass-through for `BAD_PASSWORD_READ` / `BAD_DECRYPT` is intentional; other errors may be suppressed as non-fatal empty decode attempts.

### FILE: `sources/security/openssl/providers/implementations/encode_decode/decode_pvk2key.inc.in`
- **Purpose:** Generates ctx-param parser for PVK decoder.
- **Important symbols/config:** `OSSL_DECODER_PARAM_PROPERTIES` (`propq`) only.
- **Dependencies:** Paramname codegen.
- **Integration role:** Enables property query injection for fetch/decode operations.
- **Risks/study notes:** Simple but essential for provider fetch consistency.

### FILE: `sources/security/openssl/providers/implementations/encode_decode/decode_spki2typespki.c`
- **Purpose:** Converts generic SPKI DER into type-resolved SPKI metadata for downstream type-specific decoders.
- **Important symbols/config:** `ossl_spki2typespki_der_decode()`, OID-to-type resolution with SM2 special-case and `rsaesOaep`→RSA compatibility.
- **Dependencies:** Internal X509 pubkey decode (`ossl_d2i_X509_PUBKEY_INTERNAL`), provider callback plumbing.
- **Integration role:** Decouples OID parsing from concrete key decoders; standardizes `OSSL_OBJECT_PARAM_DATA_TYPE` for chain routing.
- **Risks/study notes:** OID mapping exceptions are security/interop sensitive; comments note sync requirement with core X509 code paths.

### FILE: `sources/security/openssl/providers/implementations/encode_decode/decode_spki2typespki.inc.in`
- **Purpose:** Generates SPKI translator ctx-param parser.
- **Important symbols/config:** `OSSL_DECODER_PARAM_PROPERTIES` support.
- **Dependencies:** Build-time param decoder generation.
- **Integration role:** Supplies `spki2typespki_set_ctx_params_decoder`.
- **Risks/study notes:** Minimal surface; mainly fetch-property propagation.

### FILE: `sources/security/openssl/providers/implementations/encode_decode/encode_key2any.c`
- **Purpose:** Core multi-format key encoder framework (DER/PEM, PKCS#8/SPKI/type-specific, many algorithms including PQC/LMS).
- **Important symbols/config:** `KEY2ANY_CTX`, `key2any_set_ctx_params` (`cipher`, `propq`, `save_parameters`, `output_formats`), `MAKE_ENCODER(...)`, `DO_*` structure macros.
- **Dependencies:** Extensive ASN.1/X509/PKCS8 APIs, algorithm-specific encoders (`ml_*`, `slh_dsa`, `lms`), provider import/free helpers.
- **Integration role:** Primary egress path from provider key objects to serialized formats; replaces many legacy `i2d_*/PEM_write_*` behaviors.
- **Risks/study notes:** Very large macro surface and algorithm matrix; parameterized PQC format selection introduces interoperability complexity but is explicitly managed.

### FILE: `sources/security/openssl/providers/implementations/encode_decode/encode_key2any.inc.in`
- **Purpose:** Generates encoder ctx-param parser for key2any.
- **Important symbols/config:** Parses cipher selection, properties, save-parameters flag, and PQC output format override.
- **Dependencies:** Paramname generator.
- **Integration role:** Drives runtime behavior of encryption and format policy in `encode_key2any.c`.
- **Risks/study notes:** Invalid/empty `output_formats` handling affects deterministic encoding choice.

### FILE: `sources/security/openssl/providers/implementations/encode_decode/encode_key2blob.c`
- **Purpose:** Encodes EC/SM2 public keys to raw “blob” form (`i2o_ECPublicKey` output bytes).
- **Important symbols/config:** `key2blob_encode`, `MAKE_BLOB_ENCODER`, selection gate via `EVP_PKEY_PUBLIC_KEY`.
- **Dependencies:** EC low-level encode, provider import/free path.
- **Integration role:** Niche format output for EC public key transport; only built when EC is enabled.
- **Risks/study notes:** Ignores abstract objects by design; no private-key support, so callers must pass compatible selection.

### FILE: `sources/security/openssl/providers/implementations/encode_decode/encode_key2ms.c`
- **Purpose:** Encodes RSA/DSA keys to Microsoft formats (`MSBLOB`, `PVK`).
- **Important symbols/config:** `key2ms_ctx_st`, `pvk_encr_level`, `MAKE_MS_ENCODER`, `key2pvk_set_ctx_params`.
- **Dependencies:** Legacy `i2b_*` serializers, passphrase adapter for PVK encryption, provider import/free.
- **Integration role:** Legacy-format export counterpart to `decode_msblob2key.c` / `decode_pvk2key.c`.
- **Risks/study notes:** PVK encryption policy (`enclvl`) is configurable; misconfiguration can reduce compatibility or security.

### FILE: `sources/security/openssl/providers/implementations/encode_decode/encode_key2ms.inc.in`
- **Purpose:** Generates PVK encoder ctx-param parser.
- **Important symbols/config:** `OSSL_ENCODER_PARAM_ENCRYPT_LEVEL` (`enclvl`).
- **Dependencies:** Paramname codegen.
- **Integration role:** Enables runtime PVK encryption-level control.
- **Risks/study notes:** Integer param bounds are not validated here; upstream callers should constrain values.

### FILE: `sources/security/openssl/providers/implementations/encode_decode/encode_key2text.c`
- **Purpose:** Text encoder implementations for many key types (DH/DSA/EC/ECX/RSA/PQC/LMS).
- **Important symbols/config:** per-type `*_to_text` functions, `MAKE_TEXT_ENCODER`, selection-driven output granularity.
- **Dependencies:** Algorithm internals (`crypto/*`), helper printers (`ossl_bio_print_labeled_*`), PQC/LMS key-to-text helpers.
- **Integration role:** Human-readable diagnostics/inspection output from provider keys.
- **Risks/study notes:** Output includes sensitive private-key material when private selection is requested; caller discipline is required.

### FILE: `sources/security/openssl/providers/implementations/encode_decode/endecoder_common.c`
- **Purpose:** Shared utilities for encoder/decoder modules.
- **Important symbols/config:** keymgmt dispatch extractors (`ossl_prov_get_keymgmt_*`), `ossl_prov_import_key`, `ossl_prov_free_key`, `ossl_read_der`.
- **Dependencies:** OSSL dispatch function tables, ASN.1 BIO reader, provider BIO bridge.
- **Integration role:** Common glue that standardizes key import/export and DER reads across many modules.
- **Risks/study notes:** Centralized utility failures ripple widely; dispatch-table expectations must match provider keymgmt implementations.

### FILE: `sources/security/openssl/providers/implementations/encode_decode/lms_codecs.c`
- **Purpose:** LMS codec helpers for SPKI-like parsing/serialization and textual rendering.
- **Important symbols/config:** fixed header formats (`HSS_LMS_HEADER`), `ossl_lms_d2i_PUBKEY`, `ossl_lms_i2d_pubkey`, `ossl_lms_key_to_text`.
- **Dependencies:** LMS key internals, packet encoder (`WPACKET`), labeled BIO printers.
- **Integration role:** Backend for LMS encode/decode paths in general DER/key/text modules.
- **Risks/study notes:** Header matching is strict; supports HSS-with-L=1 framing assumptions that must stay aligned with expected wire formats.

### FILE: `sources/security/openssl/providers/implementations/encode_decode/ml_common_codecs.c`
- **Purpose:** Shared format-preference ordering for ML-DSA/ML-KEM PKCS#8 variants.
- **Important symbols/config:** `ossl_ml_common_pkcs8_fmt_order`, `ML_COMMON_PKCS8_FMT_PREF`, `pref_cmp`.
- **Dependencies:** Generic OpenSSL memory/error APIs.
- **Integration role:** Decouples user/provider format-preference parsing from algorithm-specific codec code.
- **Risks/study notes:** If no requested formats match, explicit provider error is raised; duplicate token handling is first-match-wins.

### FILE: `sources/security/openssl/providers/implementations/encode_decode/ml_dsa_codecs.c`
- **Purpose:** ML-DSA variant-specific SPKI/PKCS#8 parse/encode and text output support.
- **Important symbols/config:** static format tables (`ml_dsa_*_spkifmt`, `ml_dsa_*_p8fmt`), `ossl_ml_dsa_d2i_PUBKEY`, `ossl_ml_dsa_d2i_PKCS8`, `ossl_ml_dsa_i2d_prvkey`.
- **Dependencies:** ML-DSA key/param APIs, common format-order helper, PKCS8/X509 parsing.
- **Integration role:** Implements PQC private/public codec logic used by main DER encoder/decoder pipeline.
- **Risks/study notes:** Multiple private-key container variants (seed-only, priv-only, oqskeypair, bare-*) increase interop/testing matrix; strict offset/magic checks prevent ambiguous parses.

### FILE: `sources/security/openssl/providers/implementations/encode_decode/ml_kem_codecs.c`
- **Purpose:** ML-KEM variant-specific SPKI/PKCS#8 parse/encode and text output support.
- **Important symbols/config:** per-variant tables (`ml_kem_*_spkifmt`, `ml_kem_*_p8fmt`), `ossl_ml_kem_d2i_PUBKEY`, `ossl_ml_kem_d2i_PKCS8`, `ossl_ml_kem_i2d_prvkey`.
- **Dependencies:** ML-KEM key internals (`prov/ml_kem.h`), common format-order helper, ASN.1 PKCS8 wrappers.
- **Integration role:** PQC KEM codec backend consumed by generic key DER/PEM encoder/decoder framework.
- **Risks/study notes:** Seed-retention flags and format preferences materially affect output form; strict checks on lengths/magic/offsets are key to avoiding malformed-key acceptance.

