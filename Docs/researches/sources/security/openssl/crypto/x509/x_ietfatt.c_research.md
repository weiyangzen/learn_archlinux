# Research: sources/security/openssl/crypto/x509/x_ietfatt.c

Source group: `group-026942-b8b70a9ed2ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/x509/x509_vfy.c`
- Purpose: Core X.509/RPK verification engine (`X509_verify_cert`, `X509_STORE_CTX_verify`), including chain building, trust evaluation, revocation checks (CRL/OCSP), name checks, policy checks, auth strength, and DANE integration.
- Important symbols/config: `build_chain`, `verify_chain`, `internal_verify`, `check_extensions`, `check_revocation`, `check_policy`, `check_trust`; heavy use of `X509_VERIFY_PARAM` flags (`X509_V_FLAG_*`), DANE macros (`DANETLS_*`), and CRL scoring bitmask (`CRL_SCORE_*`).
- Dependencies: `X509_STORE_CTX` callback/method hooks (`get_issuer`, `check_crl`, `cert_crl`, `verify_cb`, etc.), OCSP APIs, X509v3 extension cache, policy engine, DANE internals, and time conversion helpers.
- Integration role: Verification control-plane for TLS and other consumers; `X509_STORE_CTX_init` wires defaults/overrides from `X509_STORE`, and this file executes that pipeline.
- Risks: Complex state machine (alternate chain pruning, partial chain trust, DANE+PKIX interplay); callback-driven error override semantics (many paths note “0 may also mean internal callback error”); revocation fallback behavior depends on flag combinations; strict time parsing may reject non-conformant encodings.
- Study notes: Read in this order: entrypoints (`X509_verify_cert`), chain build (`build_chain`), chain validation (`verify_chain`/`internal_verify`), then CRL/OCSP and DANE branches; track `ctx->num_untrusted`, `ctx->error`, `ctx->error_depth`, and callback side effects.

### `sources/security/openssl/crypto/x509/x509_vpm.c`
- Purpose: Implements `X509_VERIFY_PARAM` lifecycle, inheritance/merge rules, default profiles, and identity constraint inputs (host/IP/email/SMTPUTF8).
- Important symbols/config: `X509_VERIFY_PARAM_inherit` (copy semantics via `X509_VP_FLAG_*`), `X509_VERIFY_PARAM_set_flags`, `set1/add1_*` APIs, `default_table` (`default`, `ssl_client`, `ssl_server`, etc.), `param_table` runtime override.
- Dependencies: ASN.1 object stack handling, `crypto/ctype`, hostname/IP parsers (`ossl_a2i_ipadd`, `ossl_ipaddr_to_asc`), and X509 purpose/trust registries.
- Integration role: Supplies all policy and identity inputs consumed in `x509_vfy.c`; also inherited from `X509_STORE` during `X509_STORE_CTX_init`.
- Risks: Inheritance flags can silently change trust/purpose behavior; custom input validators can weaken defaults; `param_table` operations are noted as ideally locked; email validation logic is subtle and worth careful review for edge cases.
- Study notes: Focus on `X509_VERIFY_PARAM_inherit` first, then identity setters/validators, then preset lookup/override table behavior.

### `sources/security/openssl/crypto/x509/x509aset.c`
- Purpose: Setter helpers for X.509 Attribute Certificates (`X509_ACERT`) and related substructures.
- Important symbols/config: `replace_gentime`, `replace_dirName`, `X509_ACERT_set1_*`, `OSSL_ISSUER_SERIAL_set1_*`, `OSSL_OBJECT_DIGEST_INFO_set1_digest`.
- Dependencies: Attribute certificate structs from `x509_acert.h`, ASN.1 duplication/copy APIs, `GENERAL_NAMES` handling.
- Integration role: Mutation API layer for building/modifying ACERT objects before signing/encoding (used with sign/encode in `x_all.c`).
- Risks: `set0_*` APIs transfer ownership; callers must not double-free. Limited semantic validation (mostly structural/type checks).
- Study notes: Distinguish `set1` (copy) vs `set0` (ownership transfer) usage patterns.

### `sources/security/openssl/crypto/x509/x509cset.c`
- Purpose: CRL/revoked-entry setters/getters and lightweight mutators.
- Important symbols/config: `X509_CRL_set_version`, `X509_CRL_set_issuer_name`, `X509_CRL_set1_lastUpdate/nextUpdate`, `X509_CRL_sort`, `X509_CRL_up_ref`, `i2d_re_X509_CRL_tbs`.
- Dependencies: Core ASN.1 primitives, `ossl_x509_set1_time`, refcount utilities.
- Integration role: Low-level CRL object editing used by creation/diff/signing paths (`x_all.c`, `x509_vfy.c` CRL validation flow).
- Risks: Deprecated mutable getters expose internals; callers must maintain `enc.modified` semantics (setters do, direct field mutation would not).
- Study notes: Pair with `x_crl.c` (decode/validation callbacks) for full CRL object lifecycle.

### `sources/security/openssl/crypto/x509/x509name.c`
- Purpose: X.509 Name entry/query/manipulation APIs (including deprecated text lookup helpers).
- Important symbols/config: `X509_NAME_get_index_by_OBJ/NID`, `X509_NAME_add_entry*`, `X509_NAME_delete_entry`, `X509_NAME_ENTRY_create_by_*`, `X509_NAME_ENTRY_set_data`.
- Dependencies: ASN.1 string/object APIs, NID/OBJ mapping.
- Integration role: Used throughout cert/CSR/CRL builders and validators for DN manipulation.
- Risks: `set` index maintenance in RDN sequences is subtle; deprecated text getters are lossy/truncating; direct type selection in `X509_NAME_ENTRY_set_data` can produce unexpected ASN.1 types if misused.
- Study notes: Understand `set` semantics (multi-valued RDN grouping) before modifying add/delete behavior.

### `sources/security/openssl/crypto/x509/x509rset.c`
- Purpose: Simple setters for CSR (`X509_REQ`) core fields.
- Important symbols/config: `X509_REQ_set_version`, `X509_REQ_set_subject_name`, `X509_REQ_set_pubkey`.
- Dependencies: X509 name copy helper, X509_PUBKEY setter.
- Integration role: Minimal mutation layer used before CSR signing (`X509_REQ_sign*` in `x_all.c`).
- Risks: Version is strictly enforced to `X509_REQ_VERSION_1`; APIs mainly fail-fast with little recovery context.
- Study notes: Straightforward file; main value is understanding where `req_info.enc.modified` gets toggled.

### `sources/security/openssl/crypto/x509/x509spki.c`
- Purpose: Netscape SPKI helper APIs (legacy SPKAC structures).
- Important symbols/config: `NETSCAPE_SPKI_set/get_pubkey`, `NETSCAPE_SPKI_b64_decode`, `NETSCAPE_SPKI_b64_encode`.
- Dependencies: Base64 encode/decode (`EVP_*Block`), ASN.1 DER i2d/d2i.
- Integration role: Legacy compatibility path for SPKI handling; signing/verify is in `x_all.c`.
- Risks: Decode/encode here is format conversion only, not trust/signature validation; memory sizing assumes base64 expansion bounds.
- Study notes: Treat as legacy compatibility utility, not part of modern X.509 validation path.

### `sources/security/openssl/crypto/x509/x509type.c`
- Purpose: Derives certificate/key capability bitmask (`X509_certificate_type`) from key type and signature algorithm.
- Important symbols/config: maps key IDs to `EVP_PK*`/`EVP_PKT_*`, and signature alg to `EVP_PKS_*`.
- Dependencies: `EVP_PKEY_get_id`, `X509_get_signature_nid`, `OBJ_find_sigid_algs`.
- Integration role: Legacy capability classification helper for callers needing coarse key/signature capabilities.
- Risks: Unknown/new key types degrade to partial/zero capability flags; not a security-policy enforcement mechanism.
- Study notes: Useful for compatibility/reporting, not authoritative validation.

### `sources/security/openssl/crypto/x509/x_all.c`
- Purpose: Broad utility layer for verify/sign/digest/DER/PEM-ish BIO/FILE I/O wrappers across X509/CSR/CRL/PKCS7/keys/ACERT/SPKI.
- Important symbols/config: `X509_verify`, `X509_sign*`, `X509_REQ_sign*`, `X509_CRL_sign*`, `X509_*_digest`, `X509_digest_sig`, `X509_load_http`, `X509_CRL_load_http`, many `d2i_/i2d_*` wrappers.
- Dependencies: ASN.1 item sign/verify/encode APIs, HTTP fetch (`OSSL_HTTP_get`), PKCS7 helpers, algorithm fetch via libctx/propq.
- Integration role: Common external API glue binding object models to crypto operations and serialization.
- Risks: Mixture of modern and deprecated APIs; HTTP loaders fetch bytes but do not imply trust; fallback digest behavior in `X509_digest_sig` is compatibility-driven and can surprise if algorithm metadata is incomplete.
- Study notes: Separate concerns while reading: verify/sign wrappers, transport loaders, and serialization wrappers.

### `sources/security/openssl/crypto/x509/x_attrib.c`
- Purpose: ASN.1 definition and utilities for `X509_ATTRIBUTE`, including attribute value pretty-printing.
- Important symbols/config: `ASN1_SEQUENCE(X509_ATTRIBUTE)`, `X509_ATTRIBUTE_create`, `ossl_print_attribute_value`.
- Dependencies: ASN.1 template macros, OBJ lookup, BIO print helpers, optional DN decode (`d2i_X509_NAME`) for selected OIDs.
- Integration role: Shared attribute representation used in CSR/PKCS-related contexts.
- Risks: Printing path handles many ASN.1 tags but not all; unsupported tags become textual placeholders; malformed SEQUENCE decoding in DN-special cases can fail.
- Study notes: Focus on value-type dispatch in `ossl_print_attribute_value` and ownership behavior in create APIs.

### `sources/security/openssl/crypto/x509/x_crl.c`
- Purpose: CRL object ASN.1 implementation plus decode-time normalization/caching, lookup, and pluggable CRL methods.
- Important symbols/config: `crl_cb` ASN.1 callbacks, `crl_set_issuers`, `setup_idp`, `def_crl_lookup`, `def_crl_verify`, `X509_CRL_METHOD_*`, `ossl_x509_crl_set0_libctx`.
- Dependencies: X509v3 extension parsing (IDP/AKID/CRL numbers), thread lock for revoked sorting, CRL method indirection.
- Integration role: Backend CRL semantics consumed directly by revocation logic in `x509_vfy.c`.
- Risks: Indirect CRL and certificateIssuer rules are complex and easy to mis-handle; critical-extension and malformed-time handling sets flags that downstream code must honor; lookup sorts revoked list lazily under lock.
- Study notes: Read `crl_cb` lifecycle states (`D2I_PRE/POST`, `FREE_POST`) to understand when cached flags/fields become valid.

### `sources/security/openssl/crypto/x509/x_exten.c`
- Purpose: ASN.1 model for `X509_EXTENSION` and `X509_EXTENSIONS` sequence type.
- Important symbols/config: `ASN1_SEQUENCE(X509_EXTENSION)`, template for `X509_EXTENSIONS`, generated alloc/dup/encode functions.
- Dependencies: ASN.1 template machinery.
- Integration role: Foundational encoding/decoding unit used by cert/CRL/CSR extension handling everywhere else.
- Risks: Minimal logic here; correctness mostly depends on callers interpreting extension OIDs/criticality correctly.
- Study notes: Treat as schema plumbing rather than policy logic.

### `sources/security/openssl/crypto/x509/x_ietfatt.c`
- Purpose: Implements RFC 5755 `IetfAttrSyntax` ASN.1 type, enforcing single CHOICE type across all values.
- Important symbols/config: `OSSL_IETF_ATTR_SYNTAX(_VALUE)` structs/templates, custom `d2i_...` type-consistency check, getters/setters, `add1_value`, print helper.
- Dependencies: ASN.1 CHOICE/SEQUENCE macros, `GENERAL_NAMES`, OID/string/octet utilities.
- Integration role: Attribute Certificate extension support for IETF attribute syntax.
- Risks: `add1_value` stores pointers directly in owned value object (caller ownership expectations must match API contract); mixed-type value sequences are rejected at decode and add-time.
- Study notes: Key behavior is type uniformity enforcement and ownership semantics.

### `sources/security/openssl/crypto/x509/x_name.c`
- Purpose: Full ASN.1 external implementation for `X509_NAME`, including custom decode/encode path, cached DER, and canonicalization for comparison.
- Important symbols/config: extern ASN.1 hooks (`x509_name_ex_d2i/i2d/new/free`), `x509_name_encode`, `x509_name_canon`, `asn1_string_canon`, `X509_NAME_get0_der`.
- Dependencies: ASN.1 item internals, custom stack-of-stack representation (`X509_NAME_INTERNAL`), ctype normalization helpers.
- Integration role: Central DN representation logic used by issuer/subject comparisons and name constraints (via canonical form).
- Risks: Canonicalization is intentionally partial (ASCII-space folding/lowercasing, UTF8 conversion) and not full Unicode normalization; direct entry edits require `modified` handling to keep cached DER/canon valid.
- Study notes: Understand the dual representation model (`entries` vs cached DER/canonical encoding) before touching name compare or serialization paths.

