# Research: sources/security/openssl/doc/man3/X509_STORE_set_verify_cb_func.pod

Source group: `group-026998-16aaf43ab514`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/doc/man3/X509_STORE_CTX_new.pod`
- **Purpose:** Lifecycle and configuration of `X509_STORE_CTX` for chain verification (`X509_verify_cert`, `X509_STORE_CTX_verify`) and RPK verification.
- **Key symbols/config:** `X509_STORE_CTX_new_ex/new`, `init/init_rpk`, `set0_*` ownership APIs (`trusted_stack`, `untrusted`, `crls`, `rpk`, verified chain), `set_purpose`, `set_trust`, `set_time`, `set_verify`, `set_ocsp_resp`.
- **Dependencies/integration:** Tied to `X509_STORE`, `X509_VERIFY_PARAM`, OCSP, trust/purpose framework, verification callback model.
- **Risks:** Many non-copying setters require caller lifetime management; context is single-use per verify call; purpose/trust ordering matters (`set_trust` after `set_purpose` if both used).
- **Study notes:** OpenSSL 3.x/3.2/3.6 added major APIs (`new_ex`, RPK, OCSP response); explicit `cleanup` no longer needed since 3.0.

## FILE: `sources/security/openssl/doc/man3/X509_STORE_CTX_set_verify_cb.pod`
- **Purpose:** Per-context callback customization for certificate verification behavior and diagnostics.
- **Key symbols/config:** `X509_STORE_CTX_set_verify_cb/get_verify_cb`, `X509_STORE_CTX_print_verify_cb`, plus getters for inherited function pointers (`get_issuer`, CRL/policy hooks, etc.).
- **Dependencies/integration:** Works with `X509_STORE_CTX` error state (`get_error`, current cert/depth), and inherited store-level callbacks.
- **Risks:** Callback that always returns `1` defeats trust validation; examples show override patterns that can accidentally weaken security.
- **Study notes:** `ok==2` policy-notify behavior depends on `X509_V_FLAG_NOTIFY_POLICY`.

## FILE: `sources/security/openssl/doc/man3/X509_STORE_add_cert.pod`
- **Purpose:** Populate/configure `X509_STORE` trust material and loading backends.
- **Key symbols/config:** `X509_STORE_add_cert/add_crl`, defaults (`set_depth/flags/purpose/trust`), loading helpers (`load_file/path/store/locations`, `set_default_paths`, `_ex` with `libctx/propq`).
- **Dependencies/integration:** Used before creating `X509_STORE_CTX`; integrates with `X509_LOOKUP` methods and provider fetch settings.
- **Risks:** Adding untrusted certs to store is wrong model; `set_default_paths` name is misleading (loads hardcoded defaults immediately).
- **Study notes:** `_ex` variants are OpenSSL 3.0+ path for provider-aware algorithm selection.

## FILE: `sources/security/openssl/doc/man3/X509_STORE_get0_param.pod`
- **Purpose:** Access/replace store-level verification params and inspect cached objects.
- **Key symbols/config:** `X509_STORE_get0_param`, `set1_param`, `get1_objects`, deprecated `get0_objects`, `get1_all_certs`.
- **Dependencies/integration:** Parameter values feed default behavior of downstream `X509_STORE_CTX`.
- **Risks:** `get0_objects` exposes internal shared state and needs explicit `X509_STORE_lock()` in multithreaded usage; deprecation in 4.0.
- **Study notes:** Prefer snapshot APIs (`get1_*`) to avoid lock/lifetime hazards.

## FILE: `sources/security/openssl/doc/man3/X509_STORE_new.pod`
- **Purpose:** Allocate/refcount/lock `X509_STORE` and document thread-safety boundaries.
- **Key symbols/config:** `X509_STORE_new/free/up_ref/lock/unlock`.
- **Dependencies/integration:** Base trust store shared across verification contexts/threads.
- **Risks:** Store configuration functions are not safe concurrently with other operations; must fully configure before sharing.
- **Study notes:** Concurrent add/lookup operations are documented safe when ownership/refcount is correct.

## FILE: `sources/security/openssl/doc/man3/X509_STORE_set_verify_cb_func.pod`
- **Purpose:** Store-level callback/hook registration for chain building, revocation, policy, lookup, cleanup, and verification.
- **Key symbols/config:** `X509_STORE_set_verify_cb`, `set_verify`, `set_get_issuer`, `set_check_*`, `set_lookup_*`, `set_cleanup`, legacy aliases.
- **Dependencies/integration:** Hooks are inherited into each `X509_STORE_CTX` at init time.
- **Risks:** Replacing core hooks can subtly break path-building semantics; several docs repeat “if no function to get issuer...” even for unrelated hooks (wording inconsistency).
- **Study notes:** `X509_STORE_CTX_get1_issuer` default issuer-selection behavior is “first suitable validity / latest expiration”, no backtracking.

## FILE: `sources/security/openssl/doc/man3/X509_VERIFY_PARAM_set_flags.pod`
- **Purpose:** Central API for verification policy knobs: flags, trust/purpose, depth, auth strength, name/email/IP matching, policy constraints.
- **Key symbols/config:** `set/clear/get_flags`, inheritance flags, `set_time`, `set_depth`, `set_auth_level`, host/email/IP setters, input-validation override hooks.
- **Dependencies/integration:** Used by `X509_STORE`, `X509_STORE_CTX`, TLS helpers (`SSL_set1_host`, etc.), and verification callbacks.
- **Risks:** Dangerous flags (`IGNORE_CRITICAL`, `NO_CHECK_TIME`) can silently reduce security; CRL/OCSP flags depend on external status data presence.
- **Study notes:** Preferred over older structure-specific setters; contains key chain-building behavior switches like `TRUSTED_FIRST`, `PARTIAL_CHAIN`.

## FILE: `sources/security/openssl/doc/man3/X509_add_cert.pod`
- **Purpose:** Utility to add one/many certs to `STACK_OF(X509)` with duplicate/self-signed/reference-count controls.
- **Key symbols/config:** `X509_add_cert`, `X509_add_certs`, flags `UP_REF`, `PREPEND`, `NO_DUP`, `NO_SS`.
- **Dependencies/integration:** Uses `X509_cmp` and `X509_self_signed` for filtering.
- **Risks:** Without `UP_REF`, ownership becomes ambiguous in filtered-add cases; `certs == sk` can be tricky.
- **Study notes:** Added in 3.0; `const` fix for `cert` in 4.0.

## FILE: `sources/security/openssl/doc/man3/X509_check_ca.pod`
- **Purpose:** Heuristic CA-capability classifier for a certificate.
- **Key symbols/config:** `X509_check_ca` return codes `1/3/4/5` indicate different CA evidence strengths.
- **Dependencies/integration:** Related to purpose/issuer checks, but not full signature/chain validation.
- **Risks:** Nonzero means “could be used to sign,” not strict RFC-conformant CA quality.
- **Study notes:** Requires complete cert; returns `0` also on error.

## FILE: `sources/security/openssl/doc/man3/X509_check_certificate_times.pod`
- **Purpose:** Time validity checking and ASN1 time adjustment/comparison utilities.
- **Key symbols/config:** `X509_check_certificate_times`, `X509_time_adj(_ex)`, deprecated `X509_cmp_time*`.
- **Dependencies/integration:** Uses `X509_VERIFY_PARAM` check-time flags; emits `X509_V_ERR_*` on invalid/expired/not-yet-valid.
- **Risks:** Deprecated compare helpers have nonstandard return semantics; `X509_cmp_timeframe` can treat invalid times as unbounded.
- **Study notes:** 4.0 introduces `X509_check_certificate_times`; prefer it for cert temporal validation.

## FILE: `sources/security/openssl/doc/man3/X509_check_host.pod`
- **Purpose:** Direct hostname/email/IP match helpers against cert SAN/CN content.
- **Key symbols/config:** `X509_check_host/email/ip/ip_asc`, wildcard/subject behavior flags.
- **Dependencies/integration:** Intended to complement (not replace) chain validation; integrated alternative via `X509_VERIFY_PARAM_set1_*`.
- **Risks:** Direct use can conflict with DANE/TLS policy context; malformed input yields `-2`; deprecated in 4.1.0.
- **Study notes:** Prefer setting expected identifiers on verify params and calling `X509_verify_cert`.

## FILE: `sources/security/openssl/doc/man3/X509_check_issued.pod`
- **Purpose:** Check whether one cert is a potential issuer of another without verifying signature bytes.
- **Key symbols/config:** `X509_check_issued`, low-level `X509_check_akid`.
- **Dependencies/integration:** Compares issuer/subject names, AKID/SKID/serial/issuer fields, key usage and algo compatibility.
- **Risks:** “Potential issuer” only; no cryptographic signature verification performed.
- **Study notes:** Returns `X509_V_OK` or specific `X509_V_ERR*`, useful for path-building diagnostics.

## FILE: `sources/security/openssl/doc/man3/X509_check_private_key.pod`
- **Purpose:** Validate keypair consistency between cert/CSR public key and provided key material.
- **Key symbols/config:** `X509_check_private_key`, `X509_REQ_check_private_key`.
- **Dependencies/integration:** Uses public components/parameters comparison; errors inspectable via `ERR_get_error`.
- **Risks:** Does not prove key is private; matching public key can pass.
- **Study notes:** Good sanity check before signing/use, but not a private-key possession proof.

## FILE: `sources/security/openssl/doc/man3/X509_check_purpose.pod`
- **Purpose:** Purpose/CA suitability checking and extensible purpose registry management.
- **Key symbols/config:** `X509_check_purpose`, `X509_PURPOSE_*` lookup/add/set/cleanup APIs.
- **Dependencies/integration:** Uses cached extension interpretation (`keyUsage`, `EKU`, `basicConstraints`); ties to trust IDs.
- **Risks:** Global purpose table not thread-safe when mutating (`add/cleanup`).
- **Study notes:** `id=-1` does parsing/cache prep without a concrete purpose check.

## FILE: `sources/security/openssl/doc/man3/X509_cmp.pod`
- **Purpose:** Comparison helpers for certs, names, issuer/serial pairs, and CRLs.
- **Key symbols/config:** `X509_cmp`, `X509_NAME_cmp`, `X509_CRL_cmp`, `X509_CRL_match`, wrappers for issuer/subject comparisons.
- **Dependencies/integration:** Comparison based on DER canonical encoding / internal hashes / `memcmp`.
- **Risks:** Return sign is ordering artifact, not semantic strength; `-2` can indicate error for several functions.
- **Study notes:** `X509_CRL_match` compares full CRL content, unlike issuer-only `X509_CRL_cmp`.

## FILE: `sources/security/openssl/doc/man3/X509_digest.pod`
- **Purpose:** Compute digests over X.509-related objects and signature-algorithm-aligned cert digest.
- **Key symbols/config:** `X509_digest`, `X509_digest_sig`, `X509_pubkey_digest`, `X509_REQ_digest`, `X509_NAME_digest`, etc.
- **Dependencies/integration:** EVP digest framework; fallback digest rules for Ed25519/Ed448 in `X509_digest_sig`.
- **Risks:** `md` buffer sizing is caller responsibility (`EVP_MAX_MD_SIZE` guidance).
- **Study notes:** `X509_digest_sig` returns allocated `ASN1_OCTET_STRING`; caller manages related outputs/lifetimes.

## FILE: `sources/security/openssl/doc/man3/X509_dup.pod`
- **Purpose:** Generic ASN.1 new/dup/free/print infrastructure and huge catalog of generated APIs across object types.
- **Key symbols/config:** `DECLARE_ASN1_FUNCTIONS`, `IMPLEMENT_ASN1_FUNCTIONS`, `TYPE_new/_dup/_free/_print_ctx`, many object-specific entries.
- **Dependencies/integration:** Backbone for DER decode/encode object lifecycle across CMS/PKCS/OCSP/X509 ecosystems.
- **Risks:** `TYPE_dup` may omit non-ASN1 cached fields (notably X509 extension caches), potentially affecting later validation behavior.
- **Study notes:** For X509 reuse semantics, prefer `X509_up_ref` or re-run cache-building helpers after dup where needed.

## FILE: `sources/security/openssl/doc/man3/X509_get0_distinguishing_id.pod`
- **Purpose:** Attach/retrieve Distinguishing ID (notably SM2 ID) to cert/CSR objects for verification/signing contexts.
- **Key symbols/config:** `X509_get0/set0_distinguishing_id`, `X509_REQ_get0/set0_distinguishing_id`.
- **Dependencies/integration:** Used by `X509_verify`/`X509_REQ_verify` workflows needing identity-bound SM2 semantics.
- **Risks:** `set0` transfers ownership; caller must not free passed object afterward.
- **Study notes:** Primarily metadata attachment convenience; not a general certificate extension parser.

## FILE: `sources/security/openssl/doc/man3/X509_get0_notBefore.pod`
- **Purpose:** Get/set validity/update times on certs, CRLs, and attribute certs.
- **Key symbols/config:** `get0/getm/set1` variants for `notBefore/notAfter`, CRL `lastUpdate/nextUpdate`, ACERT generalized time APIs.
- **Dependencies/integration:** Time fields used by chain/temporal validation APIs.
- **Risks:** `getm_*` returns mutable internal pointers; misuse can create stale-signature/caching side effects if object later signed/verified incorrectly.
- **Study notes:** ACERT uses `ASN1_GENERALIZEDTIME`, unlike X509/X509_CRL `ASN1_TIME`.

## FILE: `sources/security/openssl/doc/man3/X509_get0_signature.pod`
- **Purpose:** Read signature bits/algorithms and related metadata for certs/CSRs/CRLs/ACERTs.
- **Key symbols/config:** `X509_get0_signature`, `*_get_signature_nid`, `*_get0_tbs_sigalg`, `X509_get_signature_info`, CSR setters.
- **Dependencies/integration:** Used for low-level signature analysis and custom signing workflows.
- **Risks:** Manual setter usage can create malformed combinations if TBS/signature algorithm consistency is not maintained.
- **Study notes:** Manpage contains at least one suspicious return-value statement (`X509_REQ_set1_signature_algo` success/failure text appears inverted); verify against headers/tests.

## FILE: `sources/security/openssl/doc/man3/X509_get0_uids.pod`
- **Purpose:** Retrieve issuer/subject unique identifiers from certs and issuer UID from ACERT.
- **Key symbols/config:** `X509_get0_uids`, `X509_ACERT_get0_issuerUID`.
- **Dependencies/integration:** Rare legacy X.509 fields; mostly inspection/interop.
- **Risks:** Fields are uncommon and may be absent; callers must handle NULL.
- **Study notes:** Mostly useful for test fixtures and edge-case interoperability.

## FILE: `sources/security/openssl/doc/man3/X509_get_default_cert_file.pod`
- **Purpose:** Report default CA file/dir paths and their env-var override names.
- **Key symbols/config:** `X509_get_default_cert_file/dir`, `*_env`.
- **Dependencies/integration:** Used by store default-loading logic and app-level trust path selection.
- **Risks:** `*_dir_env` ambiguity (path-list vs store URI) can cause unintended lookup behavior.
- **Study notes:** APIs return static strings only; app must itself read env vars.

## FILE: `sources/security/openssl/doc/man3/X509_get_extension_flags.pod`
- **Purpose:** Fast access to cached extension-derived flags and selected extension fields.
- **Key symbols/config:** `X509_get_extension_flags`, `get_key_usage`, `get_extended_key_usage`, SKID/AKID getters, proxy helpers.
- **Dependencies/integration:** Used by purpose/chain checks and policy enforcement shortcuts.
- **Risks:** `UINT32_MAX` means “extension absent” for KU/EKU; not “all bits set” semantically.
- **Study notes:** NULL from `get0_*` may mean absent or parse failure; use `X509_get_ext_d2i` for disambiguation.

## FILE: `sources/security/openssl/doc/man3/X509_get_pubkey.pod`
- **Purpose:** Extract/set public keys in certs/CSRs, including raw `X509_PUBKEY` access.
- **Key symbols/config:** `X509_get_pubkey/get0_pubkey/set_pubkey/get_X509_PUBKEY`, CSR equivalents.
- **Dependencies/integration:** Used by signature verification, key matching, and certificate construction flows.
- **Risks:** `get0` returns non-owned pointer; `get_pubkey` returns up-ref’d key requiring free.
- **Study notes:** First decode is cached internally for performance; repeated calls reuse cache.

## FILE: `sources/security/openssl/doc/man3/X509_get_serialNumber.pod`
- **Purpose:** Get/set serial numbers on certs and ACERTs.
- **Key symbols/config:** `X509_get_serialNumber/get0_serialNumber/set_serialNumber`, ACERT serial APIs.
- **Dependencies/integration:** Serial is key identity component for revocation and issuer+serial matching.
- **Risks:** Internal pointers from getters must not be freed/owned by caller.
- **Study notes:** Setter copies serial, so caller retains/frees original.

## FILE: `sources/security/openssl/doc/man3/X509_get_subject_name.pod`
- **Purpose:** Get/set subject/issuer names and compute OpenSSL-style name hashes.
- **Key symbols/config:** `X509_get/set_subject_name`, `X509_get/set_issuer_name`, `X509_NAME_hash_ex`, CRL/CSR/ACERT name APIs.
- **Dependencies/integration:** Name hashes support hash-dir certificate lookup conventions.
- **Risks:** Non-`_ex` hash APIs cannot disambiguate hash value `0` vs failure.
- **Study notes:** `X509_NAME_hash` is deprecated macro; prefer `X509_NAME_hash_ex` with success flag.

## FILE: `sources/security/openssl/doc/man3/X509_get_version.pod`
- **Purpose:** Get/set version numbers for certs, CSRs, CRLs, ACERTs.
- **Key symbols/config:** `X509_get/set_version`, `X509_REQ_*`, `X509_CRL_*`, `X509_ACERT_*`.
- **Dependencies/integration:** Version semantics affect encoding and extension expectations.
- **Risks:** X.509 constants are “version-1” encoded (e.g., v3 == numeric 2), common source of mistakes.
- **Study notes:** DEFAULT v1 field omission handled internally.

## FILE: `sources/security/openssl/doc/man3/X509_load_http.pod`
- **Purpose:** Fetch DER cert/CRL over HTTP.
- **Key symbols/config:** `X509_load_http`, `X509_CRL_load_http`, deprecated compatibility macros.
- **Dependencies/integration:** Uses OpenSSL HTTP stack (`OSSL_HTTP_get` path), optional custom BIO transport.
- **Risks:** Hardcoded max response sizes (100KB cert, 32MB CRL); timeout semantics include immediate-timeout on negative values.
- **Study notes:** Useful for controlled fetching, but trust/validation of fetched object remains separate.

## FILE: `sources/security/openssl/doc/man3/X509_new.pod`
- **Purpose:** Allocate/refcount/free cert objects and up-ref full chains.
- **Key symbols/config:** `X509_new/new_ex/free/up_ref`, `X509_chain_up_ref`, `OSSL_STACK_OF_X509_free`.
- **Dependencies/integration:** `new_ex` propagates `libctx/propq` for algorithm fetches in later operations.
- **Risks:** Chain helper returns duplicated stack with up-ref’d elements; must free stack correctly.
- **Study notes:** Important baseline lifecycle API for all X509 handling code.

## FILE: `sources/security/openssl/doc/man3/X509_sign.pod`
- **Purpose:** Sign certs/CSRs/CRLs/ACERTs with key+digest or prepared digest context.
- **Key symbols/config:** `X509_sign(_ctx)`, `X509_REQ_sign(_ctx)`, `X509_CRL_sign(_ctx)`, `X509_ACERT_sign(_ctx)`.
- **Dependencies/integration:** Works with EVP signing pipeline; updates cert version to v3 if extensions exist.
- **Risks:** Cached TBS encoding can become stale if object mutated oddly; empty SKID/AKID extensions make signing fail.
- **Study notes:** `_ctx` form enables non-default schemes (e.g., RSA-PSS tuning).

## FILE: `sources/security/openssl/doc/man3/X509_verify.pod`
- **Purpose:** Verify object signatures (cert/CSR/CRL/ACERT) and self-signed determination.
- **Key symbols/config:** `X509_verify`, `X509_self_signed`, `X509_REQ_verify_ex`, `X509_CRL_verify`, `X509_ACERT_verify`.
- **Dependencies/integration:** Signature-only checks; chain/trust validation is elsewhere (`X509_verify_cert`).
- **Risks:** Return `-1` means verification could not be performed (not merely invalid signature).
- **Study notes:** `X509_self_signed(...,0)` can report self-signed by field matching without cryptographic verification.

## FILE: `sources/security/openssl/doc/man3/X509_verify_cert.pod`
- **Purpose:** Core chain build+validate APIs and convenience chain builder.
- **Key symbols/config:** `X509_verify_cert`, `X509_STORE_CTX_verify`, `X509_build_chain`.
- **Dependencies/integration:** Consumes `X509_STORE_CTX` inputs (target, trust store, untrusted certs, params/callbacks); supports RPK+DANE paths.
- **Risks:** Any `<=0` must be treated as failure/error by callers; context reuse without reinit is invalid.
- **Study notes:** `X509_STORE_CTX_verify` defaults target to first untrusted cert unless explicitly set.

## FILE: `sources/security/openssl/doc/man3/X509v3_get_ext_by_NID.pod`
- **Purpose:** Low-level extension stack query/add/delete utilities for X509/CRL/revoked entries.
- **Key symbols/config:** `X509v3_get_ext_*`, `X509*_get_ext_*`, `X509v3_add_ext`, `X509v3_add_extensions`, delete variants.
- **Dependencies/integration:** Works directly on `STACK_OF(X509_EXTENSION)` and object-owned extension lists.
- **Risks:** Delete APIs return removed extension without freeing it; caller must free explicitly.
- **Study notes:** Search APIs start after `lastpos`; initialize with `-1` to include first element.

## FILE: `sources/security/openssl/doc/man3/b2i_PVK_bio_ex.pod`
- **Purpose:** Decode/encode Microsoft PVK (MSBLOB) private keys with optional encryption.
- **Key symbols/config:** `b2i_PVK_bio(_ex)`, `i2b_PVK_bio(_ex)`, password callback and `libctx/propq`.
- **Dependencies/integration:** EVP key layer plus PEM-style password callback mechanism.
- **Risks:** Manpage says encode path uses context for “decrypt operation” (likely wording bug); ensure encryption/decryption expectations are tested.
- **Study notes:** Returns bytes written for encode, EVP_PKEY for decode.

## FILE: `sources/security/openssl/doc/man3/d2i_PKCS8PrivateKey_bio.pod`
- **Purpose:** DER PKCS#8 encrypted/private-key read/write via BIO/FILE.
- **Key symbols/config:** `d2i_PKCS8PrivateKey_*`, `i2d_PKCS8PrivateKey_*`, `_nid_` variants for PBE choice.
- **Dependencies/integration:** Mirrors PEM private-key API semantics but in DER container form.
- **Risks:** No direct memory-buffer password-protected APIs; must use memory BIO workaround.
- **Study notes:** Supports PKCS#5 v1.5 and v2.0 password-based encryption.

## FILE: `sources/security/openssl/doc/man3/d2i_PrivateKey.pod`
- **Purpose:** Generic EVP key encode/decode for private/public/params in DER, with auto-format detection variants.
- **Key symbols/config:** `d2i_PrivateKey_ex`, `d2i_AutoPrivateKey_ex`, `i2d_PrivateKey`, `i2d_PKCS8PrivateKey`, BIO/FILE wrappers.
- **Dependencies/integration:** EVP keytype constants, provider fetch via `libctx/propq`, PKCS#8 handling.
- **Risks:** APIs are unencrypted by default; callers needing confidentiality must use PKCS#8 encrypted APIs.
- **Study notes:** EC public-key decode has special requirement on preconfigured `*a` for `d2i_PublicKey`.

## FILE: `sources/security/openssl/doc/man3/d2i_RSAPrivateKey.pod`
- **Purpose:** Consolidated deprecation page for legacy type-specific `d2i/i2d` keypair/param functions.
- **Key symbols/config:** Large `TYPEPrivateKey/PublicKey/params/_PUBKEY` families; migration guidance to `EVP_PKEY`, `d2i_PrivateKey`, `OSSL_DECODER/ENCODER`.
- **Dependencies/integration:** Bridges old per-algorithm APIs to provider-era generic APIs.
- **Risks:** Legacy APIs can lock code into obsolete structures and formats; migration caveat around PKCS#8 wrapping differences.
- **Study notes:** Best reference for systematic replacement mapping during modernization.

## FILE: `sources/security/openssl/doc/man3/d2i_SSL_SESSION.pod`
- **Purpose:** Encode/decode `SSL_SESSION` to/from ASN.1.
- **Key symbols/config:** `d2i_SSL_SESSION`, `d2i_SSL_SESSION_ex`, `i2d_SSL_SESSION`.
- **Dependencies/integration:** Session cache internals; optional `libctx/propq` in `_ex`.
- **Risks:** A single `SSL_SESSION` object should only be tied to one `SSL_CTX` cache domain.
- **Study notes:** `i2d_SSL_SESSION` returns `0` when session invalid; not just generic encoding error.

## FILE: `sources/security/openssl/doc/man3/d2i_X509.pod`
- **Purpose:** Master reference for ASN.1 DER object serialization/deserialization APIs across OpenSSL object types.
- **Key symbols/config:** Generic `d2i_TYPE`, `i2d_TYPE`, BIO/FILE forms; ownership/reuse semantics; warnings and pitfalls.
- **Dependencies/integration:** Foundational encoding layer for nearly all X509/PKCS/CMS/OCSP objects.
- **Risks:** Reuse (`d2i` into existing object) is discouraged and historically buggy; pointer auto-increment misuse is a common memory bug source.
- **Study notes:** Strongly emphasizes temp-pointer discipline and stale-encoding caveats after object mutation.

## FILE: `sources/security/openssl/doc/man3/i2d_CMS_bio_stream.pod`
- **Purpose:** Stream CMS `CMS_ContentInfo` output in BER.
- **Key symbols/config:** `i2d_CMS_bio_stream`.
- **Dependencies/integration:** Functionally aligned with `SMIME_write_CMS` and streaming CMS workflows.
- **Risks:** Name prefix `i2d` is misleading (outputs BER, not strict DER).
- **Study notes:** Use when streaming/indefinite-length BER behavior is needed.

## FILE: `sources/security/openssl/doc/man3/i2d_PKCS7_bio_stream.pod`
- **Purpose:** Stream PKCS7 structure output in BER.
- **Key symbols/config:** `i2d_PKCS7_bio_stream`.
- **Dependencies/integration:** Mirrors `SMIME_write_PKCS7` streaming behavior.
- **Risks:** Same naming mismatch (`i2d` yet BER output).
- **Study notes:** PKCS7 parallel to CMS streaming encoder pattern.

## FILE: `sources/security/openssl/doc/man3/i2d_re_X509_tbs.pod`
- **Purpose:** Encode cert/CRL/CSR TBS portions with forced re-encoding; handle X509_AUX trusted-cert format.
- **Key symbols/config:** `d2i_X509_AUX`, `i2d_X509_AUX`, `i2d_re_X509_tbs`, `i2d_re_X509_CRL_tbs`, `i2d_re_X509_REQ_tbs`.
- **Dependencies/integration:** Interacts with internal TBS encoding caches and signing flows.
- **Risks:** `d2i_X509_AUX` should not be used on untrusted input; AUX format is OpenSSL-specific and non-standard.
- **Study notes:** Re-encode helpers are useful after manual object edits to avoid stale cached TBS encodings.

## FILE: `sources/security/openssl/doc/man3/o2i_SCT_LIST.pod`
- **Purpose:** Encode/decode Certificate Transparency SCT/SCT list in TLS wire format (RFC 6962).
- **Key symbols/config:** `o2i_SCT_LIST`, `i2o_SCT_LIST`, `o2i_SCT`, `i2o_SCT`.
- **Dependencies/integration:** CT subsystem (`ct.h`), semantics aligned to `d2i_SCT_LIST`/`i2d_SCT_LIST` conventions.
- **Risks:** Wire-format parsing strictness matters; callers must respect length/pointer conventions as in d2i/i2d family.
- **Study notes:** This is TLS-wire serialization, not ASN.1 DER.

## FILE: `sources/security/openssl/doc/man3/s2i_ASN1_IA5STRING.pod`
- **Purpose:** String↔ASN.1 conversion helpers used in X509v3 extension processing.
- **Key symbols/config:** `i2s_*/s2i_*` for IA5, INTEGER, OCTET STRING, ENUMERATED, UTF8.
- **Dependencies/integration:** `X509V3_EXT_METHOD` and extension parsing/generation paths.
- **Risks:** Caller owns returned allocated strings/objects; misuse can leak memory.
- **Study notes:** UTF8 conversion helpers were made public in 3.0, useful for custom extension tooling.

