# Research: sources/security/openssl/crypto/pkcs7/pk7_smime.c

Source group: `group-026901-2ef27bcd27c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/crypto/pkcs7/bio_pk7.c`
- **Purpose:** Minimal adapter for streaming PKCS#7 encoding; exposes `BIO_new_PKCS7()` as a PKCS7-specific wrapper over ASN.1 NDEF streaming.
- **Important symbols/config:** `BIO_new_PKCS7(BIO *out, PKCS7 *p7)` delegates to `BIO_new_NDEF(..., ASN1_ITEM_rptr(PKCS7))`.
- **Dependencies:** `openssl/asn1.h`, `openssl/pkcs7.h`, `openssl/bio.h`; relies on generic ASN.1 streaming infrastructure.
- **Integration role:** Entry point used by callers that want BIO-based incremental PKCS#7 output without handling raw ASN.1 item plumbing.
- **Risks:** Very thin layer; behavior and error model are entirely inherited from `BIO_new_NDEF`.
- **Study notes:** Good place to start tracing PKCS#7 streaming call graph into `pk7_asn1.c` callbacks (`pk7_cb`) and `PKCS7_dataInit/Final`.

## FILE: `sources/security/openssl/crypto/pkcs7/build.info`
- **Purpose:** Build manifest for PKCS#7 objects linked into `libcrypto`.
- **Important symbols/config:** `SOURCE[../../libcrypto]` includes `pk7_asn1.c`, `pk7_lib.c`, `pkcs7err.c`, `pk7_doit.c`, `pk7_smime.c`, `pk7_attr.c`, `pk7_mime.c`, `bio_pk7.c`.
- **Dependencies:** OpenSSL build system metadata; declares module composition only.
- **Integration role:** Defines compilation/link inclusion boundary of PKCS#7 subsystem.
- **Risks:** Missing/extra source entry would silently alter feature/error coverage at build time.
- **Study notes:** Useful checklist to ensure research coverage aligns with all PKCS#7 implementation units.

## FILE: `sources/security/openssl/crypto/pkcs7/pk7_asn1.c`
- **Purpose:** Core ASN.1 schema + encode/decode constructors/destructors for PKCS#7 and nested structures.
- **Important symbols/config:**  
  - ADB mapping by content OID (`NID_pkcs7_*`) to union arms (`d.data`, `d.sign`, etc.).  
  - Streaming callback `pk7_cb` handles `ASN1_OP_STREAM_PRE/POST` and detached pre/post via `PKCS7_stream`, `PKCS7_dataInit`, `PKCS7_dataFinal`.  
  - Public constructors/parsers: `d2i_PKCS7`, `i2d_PKCS7`, `PKCS7_new[_ex]`, `PKCS7_free`.  
  - Attribute encoding templates: `PKCS7_ATTR_SIGN` (sorted SET order) vs `PKCS7_ATTR_VERIFY` (preserve received order).
- **Dependencies:** ASN.1 template macros (`asn1t.h`), X509/PKCS7 types, `pk7_local.h` for libctx propagation (`ossl_pkcs7_resolve_libctx`).
- **Integration role:** Canonical serialization layer used by S/MIME wrappers and runtime ops in `pk7_doit.c`/`pk7_lib.c`.
- **Risks:**  
  - Subtle memory ownership callbacks (`si_cb` frees `si->pkey`, `ri_cb` frees `ri->cert`).  
  - Attribute ordering logic is security-critical for signature interoperability/verification correctness.
- **Study notes:** Treat this as the schema authority; runtime logic elsewhere assumes these templates and callback side effects.

## FILE: `sources/security/openssl/crypto/pkcs7/pk7_attr.c`
- **Purpose:** Helpers for signer attributes, especially S/MIME capability and standard signed attributes.
- **Important symbols/config:** `PKCS7_add_attrib_smimecap`, `PKCS7_get_smimecap`, `PKCS7_simple_smimecap`, `PKCS7_add_attrib_content_type`, `PKCS7_add0_attrib_signing_time`, `PKCS7_add1_attrib_digest`.
- **Dependencies:** ASN.1/X509 object construction, PKCS7 signed-attribute insertion APIs, OpenSSL error stack.
- **Integration role:** Used by signing flow (`pk7_smime.c`, `pk7_doit.c`) to build authenticated attribute sets before signing.
- **Risks:**  
  - Mixed ownership conventions (`add0` vs `add1`) can cause leaks/double-free if misused by callers.  
  - `PKCS7_add_attrib_content_type` rejects duplicates; caller must handle idempotency expectations.
- **Study notes:** Attribute-value type correctness (`V_ASN1_*`) is essential; malformed types will break verify path.

## FILE: `sources/security/openssl/crypto/pkcs7/pk7_doit.c`
- **Purpose:** Main PKCS#7 processing engine: initialize BIO pipelines, encrypt/decrypt CEK, finalize signatures/digests, verify signatures, and generic attribute access/mutation.
- **Important symbols/config:**  
  - Content/data helpers: `PKCS7_get_octet_string`, `pkcs7_get1_data`.  
  - Pipeline setup: `PKCS7_dataInit`, `PKCS7_dataDecode`, `PKCS7_find_digest`.  
  - Finalization/signing: `PKCS7_dataFinal`, `PKCS7_SIGNER_INFO_sign`, `do_pkcs7_signed_attrib`.  
  - Verification: `PKCS7_dataVerify`, `PKCS7_signatureVerify`.  
  - Attribute APIs: `PKCS7_get_signed_attribute`, `PKCS7_add_signed_attribute`, `PKCS7_digest_from_attributes`, etc.
- **Dependencies:** EVP (fetch-based digests/ciphers, PKEY encrypt/decrypt/sign/verify), BIO filter chain, X509 lookup/validation helpers, RAND, error APIs, PKCS7 ctx (`libctx/propq`).
- **Integration role:** Operational core invoked by high-level APIs (`PKCS7_final`, `PKCS7_verify`, `PKCS7_decrypt`) and ASN.1 streaming callbacks.
- **Risks:**  
  - Complex memory/cleanup paths around `ek/tkey`, BIO chains, ASN.1 buffers.  
  - MMA-defense logic is subtle (decrypt-all attempts, random fallback keys, error clearing); regressions can reintroduce side channels.  
  - Detached-content and “other” content parsing edge cases are fragile/interoperability-sensitive.
- **Study notes:** Follow `PKCS7_dataInit -> write/read BIO -> PKCS7_dataFinal` and `PKCS7_dataDecode -> PKCS7_signatureVerify` as two primary execution traces.

## FILE: `sources/security/openssl/crypto/pkcs7/pk7_lib.c`
- **Purpose:** Structural manipulation APIs for PKCS7 objects: type/content setup, signer/recipient/cert/CRL management, ctx propagation, and control operations (detached mode, cipher/digest settings).
- **Important symbols/config:**  
  - Control/type/content: `PKCS7_ctrl`, `PKCS7_set_type`, `PKCS7_set_content`, `PKCS7_content_new`.  
  - Entity adders: `PKCS7_add_signer`, `PKCS7_add_signature`, `PKCS7_add_certificate`, `PKCS7_add_crl`, `PKCS7_add_recipient[_info]`.  
  - Key-type setup hooks: RSA/DSA/EC specific sign/verify or encrypt/decrypt setup helpers.  
  - Context plumbing: `ossl_pkcs7_resolve_libctx`, `ossl_pkcs7_ctx_propagate`, `ossl_pkcs7_set1_propq`.
- **Dependencies:** ASN.1 objects, EVP key/method internals, X509 stack helpers, `pk7_local.h`.
- **Integration role:** Construction/configuration layer used before runtime processing in `pk7_doit.c` and high-level S/MIME APIs.
- **Risks:**  
  - Many APIs are type-gated; wrong content type yields runtime errors.  
  - Internal method hooks (`pkey->ameth->pkey_ctrl`) are legacy-sensitive and algorithm-provider boundary sensitive.  
  - `PKCS7_set_digest` appears to return `1` even on wrong type after raising error (behavioral quirk to verify in callers).
- **Study notes:** This file defines object lifecycle expectations; misuse here usually surfaces later during encode/final/verify.

## FILE: `sources/security/openssl/crypto/pkcs7/pk7_local.h`
- **Purpose:** Internal header exposing PKCS7-private helper prototypes.
- **Important symbols/config:** `pkcs7_get0_certificates`, ctx getter functions, `ossl_pkcs7_ctx_propagate`.
- **Dependencies:** `crypto/pkcs7.h` internal structs/types.
- **Integration role:** Shared contract across PKCS7 `.c` files for libctx/propq propagation and certificate access.
- **Risks:** Minimal directly; incorrect prototype/use would break internal consistency.
- **Study notes:** Signals that libctx/propq handling is a cross-cutting internal concern in this module.

## FILE: `sources/security/openssl/crypto/pkcs7/pk7_mime.c`
- **Purpose:** Thin MIME/stream wrappers for PKCS7 ASN.1 I/O and S/MIME read/write.
- **Important symbols/config:** `i2d_PKCS7_bio_stream`, `PEM_write_bio_PKCS7_stream`, `SMIME_write_PKCS7`, `SMIME_read_PKCS7[_ex]`.
- **Dependencies:** Generic ASN.1 stream writers/readers and S/MIME functions; PKCS7 ctx for provider fetch context on read/write.
- **Integration role:** Boundary between PKCS7 core and mail/PEM transport encodings.
- **Risks:**  
  - `flags ^= SMIME_OLDMIME` toggling can be surprising if callers assume additive behavior.  
  - Correct libctx propagation after read is essential for later algorithm fetches.
- **Study notes:** Mostly adaptor code; issues here usually manifest as transport-format interop problems.

## FILE: `sources/security/openssl/crypto/pkcs7/pk7_smime.c`
- **Purpose:** High-level user-facing PKCS#7 operations for sign/verify/encrypt/decrypt and signer extraction.
- **Important symbols/config:**  
  - Creation/finalization: `PKCS7_sign_ex`, `PKCS7_sign`, `PKCS7_final`, `PKCS7_encrypt_ex`, `PKCS7_encrypt`.  
  - Signer setup: `PKCS7_sign_add_signer`, `pkcs7_copy_existing_digest`.  
  - Verification/decryption: `PKCS7_verify`, `PKCS7_get0_signers`, `PKCS7_decrypt`.
- **Dependencies:** Lower-level processing (`PKCS7_dataInit/Final/Decode`, signature verify), X509 verification context, S/MIME helpers, attribute helpers.
- **Integration role:** Main orchestration layer combining object setup, cert validation policy flags, data streaming, and cryptographic checks.
- **Risks:**  
  - Flag interactions (`NOVERIFY`, `NOCHAIN`, `NOINTERN`, `NO_DUAL_CONTENT`, `TEXT`, `DETACHED`) materially change trust/behavior.  
  - Signer selection order and cert source precedence can impact verification outcomes.
- **Study notes:** For behavior analysis, map each public API to the lower-level functions it invokes and how flags gate branches.

## FILE: `sources/security/openssl/crypto/pkcs7/pkcs7err.c`
- **Purpose:** Generated PKCS7 error-reason string table registration.
- **Important symbols/config:** `PKCS7_str_reasons[]`, `ossl_err_load_PKCS7_strings()`.
- **Dependencies:** OpenSSL ERR framework and generated `pkcs7err.h` constants.
- **Integration role:** Enables human-readable diagnostics for all `ERR_raise(ERR_LIB_PKCS7, ...)` call sites across module.
- **Risks:** Generated file; manual edits should not be made. Mismatch with reason-code definitions would degrade debugging clarity.
- **Study notes:** Useful index of expected failure modes when tracing PKCS7 control/data paths.

