# Research: sources/security/openssl/crypto/cms/cms_local.h

Source group: `group-026845-3c92569881fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/cms/build.info`
- **Purpose:** Declares which CMS source files are compiled into `../../libcrypto`.
- **Important symbols/config:** `LIBS=../../libcrypto`; `SOURCE[../../libcrypto]=...` includes core CMS logic plus recipient modes (`rsa`, `dh`, `ec`, `kem`, `kemri`, `pwri`, etc.).
- **Dependencies:** OpenSSL build system metadata; no runtime logic.
- **Integration role:** Build-time composition point that ensures all CMS submodules are linked.
- **Risks:** Missing/extra file entries can silently drop or duplicate functionality at link time.
- **Study notes:** Use this as the module inventory and entry map for CMS internals.

## `sources/security/openssl/crypto/cms/cms_asn1.c`
- **Purpose:** Defines ASN.1 templates, CHOICE/SEQUENCE mappings, and callbacks for nearly all CMS structures.
- **Important symbols/config:** `ASN1_SEQUENCE/CHOICE` blocks for `CMS_ContentInfo`, `CMS_SignedData`, `CMS_EnvelopedData`, `CMS_RecipientInfo`, `CMS_KEMRecipientInfo`; callbacks `cms_si_cb`, `cms_ri_cb`, `cms_kari_cb`, `cms_kemri_cb`, `cms_cb`; encoding helpers `CMS_SharedInfo_encode`, `CMS_CMSORIforKEMOtherInfo_encode`.
- **Dependencies:** OpenSSL ASN.1 framework, X509/EVP objects, `cms_local.h`, and streaming APIs (`CMS_stream`, `CMS_dataInit`, `CMS_dataFinal`).
- **Integration role:** Canonical serialization/deserialization boundary for CMS wire format and object lifetime hooks.
- **Risks:** Complex callback-managed ownership (`OPENSSL_clear_free`, freeing nested ctx/key objects) is easy to break; ADB dispatch by OID affects runtime type mapping (notably ORI/KEM).
- **Study notes:** Understand this file first for structure layout and type dispatch; then read operation files (`cms_env.c`, `cms_kari.c`, etc.) for behavior.

## `sources/security/openssl/crypto/cms/cms_att.c`
- **Purpose:** Signed/unsigned attribute accessors and signer attribute policy validation.
- **Important symbols/config:** Flag model (`CMS_ATTR_F_*`), policy table `cms_attribute_properties[]`, validator `ossl_cms_si_check_attributes`.
- **Dependencies:** X509 attribute stack helpers (`X509at_*`, `ossl_x509at_*`), CMS error reporting.
- **Integration role:** Enforces RFC-style attribute constraints during signing/verification paths.
- **Risks:** Policy table is static and selective; unsupported/custom attrs are not fully policy-driven here.
- **Study notes:** Key correctness point is conditional required attrs (`contentType`, `messageDigest`) when signed attrs exist.

## `sources/security/openssl/crypto/cms/cms_cd.c`
- **Purpose:** `CompressedData` creation and BIO initialization (zlib path).
- **Important symbols/config:** `ossl_cms_CompressedData_create`, `ossl_cms_CompressedData_init_bio`; accepts only `NID_zlib_compression`.
- **Dependencies:** `BIO_f_zlib`, ASN.1 CMS constructors.
- **Integration role:** Provides compressed content mode used by generic CMS data pipeline.
- **Risks:** Hardcoded algorithm support; unavailable when `OPENSSL_NO_ZLIB`.
- **Study notes:** Straightforward module; main branch/guard behavior is compile-time feature gating.

## `sources/security/openssl/crypto/cms/cms_dd.c`
- **Purpose:** `DigestedData` create/init/finalize (hash generation and verification).
- **Important symbols/config:** `ossl_cms_DigestedData_create`, `ossl_cms_DigestedData_init_bio`, `ossl_cms_DigestedData_do_final`.
- **Dependencies:** EVP digest context, `ossl_cms_DigestAlgorithm_*` helpers.
- **Integration role:** Implements CMS digest-only content type in common CMS finalization flow.
- **Risks:** Uses direct `memcmp` for digest compare; mismatch/length checks are explicit but simple.
- **Study notes:** Good example of BIO chain digest context lookup and finalization pattern used elsewhere.

## `sources/security/openssl/crypto/cms/cms_dh.c`
- **Purpose:** DH/DHX key agreement handling for CMS key agreement recipient flows.
- **Important symbols/config:** `dh_cms_set_peerkey`, `dh_cms_set_shared_info`, `dh_cms_encrypt/decrypt`, dispatcher `ossl_cms_dh_envelope`.
- **Dependencies:** EVP_PKEY derive APIs, DH KDF controls (`X9.42`, SHA-1), wrap cipher ASN.1 parameters.
- **Integration role:** Algorithm-specific backend for `ossl_cms_env_asn1_ctrl(..., cmd)` when recipient key is DH/DHX.
- **Risks:** Strict assumptions (OID `id-smime-alg-ESDH`, SHA-1, wrap mode), parameter parsing fragility, legacy algorithm constraints.
- **Study notes:** Compare with `cms_ec.c` to see shared pattern with different KDF parameterization.

## `sources/security/openssl/crypto/cms/cms_ec.c`
- **Purpose:** ECDH key agreement support for CMS KARI encryption/decryption.
- **Important symbols/config:** `pkey_type2param`, `ecdh_cms_set_peerkey`, `ecdh_cms_set_kdf_param`, `ecdh_cms_set_shared_info`, `ossl_cms_ecdh_envelope`.
- **Dependencies:** EVP/decoder APIs, ECDH KDF controls, `CMS_SharedInfo_encode`.
- **Integration role:** EC-specific `env_asn1_ctrl` backend; sets key agreement + wrap params.
- **Risks:** KDF handling is restrictive (current logic effectively expects specific mode/digest defaults), decode path depends on ASN.1 parameter forms.
- **Study notes:** Track how KDF/cofactor OIDs are converted with `OBJ_find_sigid_*`; this controls interoperability.

## `sources/security/openssl/crypto/cms/cms_enc.c`
- **Purpose:** Core encrypted-content BIO/key setup for `EncryptedData`, `EnvelopedData`, and `AuthEnvelopedData`.
- **Important symbols/config:** `ossl_cms_EncryptedContent_init_bio`, `ossl_cms_EncryptedContent_init`, `CMS_EncryptedData_set1_key`, `ossl_cms_EncryptedData_init_bio`.
- **Dependencies:** EVP cipher fetch/init, RAND IV generation, ASN.1 cipher parameter conversion, AEAD tag handling.
- **Integration role:** Central CEK/cipher lifecycle used by higher-level envelope/auth-envelope modules.
- **Risks:** Ownership and key retention are subtle (`keep_key`, fallback random key for MMA resistance), AEAD allowed only in auth modes.
- **Study notes:** Important for understanding CMS side-channel hardening behavior around wrong key lengths and decryption failure handling.

## `sources/security/openssl/crypto/cms/cms_env.c`
- **Purpose:** High-level `EnvelopedData` and `AuthEnvelopedData` orchestration and recipient operations.
- **Important symbols/config:** type selectors (`cms_get_enveloped_type*`), `ossl_cms_env_asn1_ctrl`, recipient add/init paths (`CMS_add1_recipient`), recipient encrypt/decrypt dispatch, version setters, finalizers.
- **Dependencies:** `cms_enc.c`, recipient-specific modules (`rsa/dh/ec/kari/kem/pwri`), EVP key capabilities.
- **Integration role:** Main control plane for envelope creation/decryption, recipient selection, and content-key wrapping.
- **Risks:** Many recipient branches and version rules; context propagation (`libctx/propq`) must remain consistent; fallback RI detection heuristics may surprise provider behavior.
- **Study notes:** Treat this as the operational hub; pair with `cms_local.h` for struct field meaning.

## `sources/security/openssl/crypto/cms/cms_err.c`
- **Purpose:** CMS reason-code string table and loader.
- **Important symbols/config:** `CMS_str_reasons[]`, `ossl_err_load_CMS_strings`.
- **Dependencies:** OpenSSL ERR subsystem; generated from `util/mkerr.pl`.
- **Integration role:** Human-readable diagnostics across all CMS modules.
- **Risks:** Generated file; manual edits are lost.
- **Study notes:** Useful for mapping raised reason codes to expected failure modes.

## `sources/security/openssl/crypto/cms/cms_ess.c`
- **Purpose:** ESS-related CMS features (receipt request, msgSigDigest, signing-certificate checks).
- **Important symbols/config:** `CMS_get1_ReceiptRequest`, `ossl_cms_check_signing_certs`, `CMS_ReceiptRequest_create0_ex`, `CMS_add1_ReceiptRequest`, `ossl_cms_Receipt_verify`, `ossl_cms_encode_Receipt`.
- **Dependencies:** ESS structures/APIs, signed attribute helpers, ASN.1 packing/unpacking.
- **Integration role:** Implements signed receipt and ESS signing-certificate validation extensions on top of core CMS.
- **Risks:** Multiple cross-message consistency checks; subtle mismatch handling between original message and receipt.
- **Study notes:** Read with RFC references in comments for receipt workflow semantics.

## `sources/security/openssl/crypto/cms/cms_io.c`
- **Purpose:** CMS I/O wrappers for DER/PEM/SMIME and streaming/NDEF support.
- **Important symbols/config:** `CMS_stream`, `d2i_CMS_bio`, `i2d_CMS_bio`, `BIO_new_CMS`, `i2d_CMS_bio_stream`, `SMIME_write_CMS`, `SMIME_read_CMS_ex`.
- **Dependencies:** ASN.1 BIO serializers, SMIME helpers, context resolver `ossl_cms_resolve_libctx`.
- **Integration role:** External serialization/deserialization boundary and streaming bridge.
- **Risks:** NDEF boundary/content flag handling is stateful; misuse can break detached/streamed encodings.
- **Study notes:** Important for understanding how high-level APIs preserve `libctx/propq` after parse.

## `sources/security/openssl/crypto/cms/cms_kari.c`
- **Purpose:** KARI recipient management and CEK wrapping/unwrapping via key agreement derived KEK.
- **Important symbols/config:** getters (`CMS_RecipientInfo_kari_get0_*`), setters (`CMS_RecipientInfo_kari_set0_pkey*`), init `ossl_cms_RecipientInfo_kari_init`, crypt paths `ossl_cms_RecipientInfo_kari_encrypt/decrypt`, internal `cms_kek_cipher`.
- **Dependencies:** EVP derive and cipher APIs, recipient identifier helpers from `cms_lib.c`.
- **Integration role:** Implements CMS key-agreement recipient workflow used by envelope operations.
- **Risks:** `cms_kek_cipher` frees `kari->pctx` after use (noted by in-code FIXME), so caller expectations about ctx reuse can break.
- **Study notes:** Follow lifecycle of `kari->pctx` carefully; it is consumed during encryption/decryption.

## `sources/security/openssl/crypto/cms/cms_kem.c`
- **Purpose:** KEM-specific algorithm parameter setup for CMS envelope operations.
- **Important symbols/config:** `kem_cms_encrypt`, `kem_cms_decrypt`, `ossl_cms_kem_envelope`.
- **Dependencies:** EVP_PKEY KEM/provider params (`OSSL_PKEY_PARAM_CMS_KEMRI_KDF_ALGORITHM`), wrap cipher context.
- **Integration role:** `env_asn1_ctrl` backend for KEM recipient info algorithm identifiers (`kdf`, `wrap`, `kekLength`).
- **Risks:** Heavy provider dependence for default KDF algorithm ID; strict wrap-mode/key-length validation.
- **Study notes:** This file configures metadata; actual encapsulate/decapsulate crypt happens in `cms_kemri.c`.

## `sources/security/openssl/crypto/cms/cms_kemri.c`
- **Purpose:** KEM RecipientInfo initialization plus CEK wrap/unwrap using encapsulated secret + KDF.
- **Important symbols/config:** `ossl_cms_RecipientInfo_kemri_init`, `CMS_RecipientInfo_kemri_set0_pkey`, `CMS_RecipientInfo_kemri_set_ukm`, `ossl_cms_RecipientInfo_kemri_encrypt/decrypt`, KDF helpers (`create_kdf_ctx`, `kdf_derive`, `cms_kek_cipher`).
- **Dependencies:** EVP_PKEY encapsulate/decapsulate, EVP_KDF, ASN.1 otherInfo encoder `CMS_CMSORIforKEMOtherInfo_encode`.
- **Integration role:** Main KEM recipient crypt path integrated into generic recipient dispatch.
- **Risks:** KDF algorithm parameters other than NULL/UNDEF are unsupported; ctx is reset/freed after cipher step; interoperability depends on exact KDF/wrap encoding.
- **Study notes:** Newer module; study together with `cms_asn1.c` ORI/KEM mapping and `cms_kem.c` param initialization.

## `sources/security/openssl/crypto/cms/cms_lib.c`
- **Purpose:** Core CMS object lifecycle, content accessors, data init/final, cert/CRL management, context propagation.
- **Important symbols/config:** `CMS_ContentInfo_new_ex`, `ossl_cms_resolve_libctx`, `CMS_dataInit`, `ossl_cms_DataFinal`, `CMS_get0_content`, `CMS_set_detached`, digest helpers, `CMS_add{0,1}_cert/crl`, getters `CMS_get1_certs/crls`, comparison/set helpers for issuer/serial/keyid.
- **Dependencies:** Almost every CMS submodule plus EVP/X509/ASN.1/BIO infrastructure.
- **Integration role:** Foundational “glue” layer used by all public and internal CMS operations.
- **Risks:** Centralized branching by content type means regressions here affect all CMS modes; ownership transfer in `set0` APIs and detached-content flags is error-prone.
- **Study notes:** Best starting point after ASN.1 definitions for understanding end-to-end control flow.

## `sources/security/openssl/crypto/cms/cms_local.h`
- **Purpose:** Internal CMS data model and private function declarations.
- **Important symbols/config:** Struct definitions for `CMS_ContentInfo`, signer/recipient variants, KEM/KARI/PWRI/KEK internals, `CMS_CTX` (`libctx`, `propq`), recipient type constants.
- **Dependencies:** OpenSSL public CMS/X509 headers and internal declarations.
- **Integration role:** Shared contract across all CMS C units; encodes ownership/context fields used by callbacks and operation modules.
- **Risks:** Header drift can desynchronize with ASN.1 templates; many raw pointers with manual ownership discipline.
- **Study notes:** Keep this open while reading any CMS source; it is the authoritative internal schema.

## `sources/security/openssl/crypto/cms/cms_pwri.c`
- **Purpose:** Password RecipientInfo setup and RFC3211-style key wrap/unwrap implementation.
- **Important symbols/config:** `CMS_add0_recipient_password`, `CMS_RecipientInfo_set0_password`, `ossl_cms_RecipientInfo_pwri_crypt`, internal `kek_wrap_key` / `kek_unwrap_key`.
- **Dependencies:** PBKDF2 (`PKCS5_pbkdf2_set_ex`), EVP PBE/cipher APIs, ASN.1 algorithm packing.
- **Integration role:** Enables password-based recipient mode in generic recipient encrypt/decrypt dispatch.
- **Risks:** Legacy wrap construction and manual checks are sensitive; password buffer ownership is caller-transferred (`set0` semantics).
- **Study notes:** Verify assumptions about pass length and encoding in callers; this path handles sensitive material extensively.

## `sources/security/openssl/crypto/cms/cms_rsa.c`
- **Purpose:** RSA-specific CMS recipient/signer algorithm handling (PKCS#1 v1.5, OAEP, PSS).
- **Important symbols/config:** `ossl_cms_rsa_envelope` via `rsa_cms_encrypt/decrypt`; `ossl_cms_rsa_sign` via `rsa_cms_sign/verify`; OAEP parser `rsa_oaep_decode`.
- **Dependencies:** RSA ASN.1 parameter helpers, EVP_PKEY_CTX RSA controls, X509_ALGOR conversions.
- **Integration role:** Algorithm backend selected by envelope/signing control paths for RSA keys.
- **Risks:** OAEP parameter parsing and label handling can fail on nonconforming encodings; verify path has compatibility workarounds for legacy algorithm OIDs.
- **Study notes:** Useful to study provider vs legacy code paths (especially PSS algorithm-id extraction).

