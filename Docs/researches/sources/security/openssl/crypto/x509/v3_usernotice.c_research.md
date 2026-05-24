# Research: sources/security/openssl/crypto/x509/v3_usernotice.c

Source group: `group-026941-b9afc58091bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/x509/v3_tlsf.c`
- **Purpose:** Implements X.509 TLS Feature extension (`NID_tlsfeature`) encode/decode for config and ASN.1.
- **Important symbols/config:** `TLS_FEATURE` ASN.1 SEQUENCE OF `ASN1_INTEGER`; `ossl_v3_tls_feature`; mapping table `tls_feature_tbl` (`status_request`=5, `status_request_v2`=17); `i2v_TLS_FEATURE`, `v2i_TLS_FEATURE`.
- **Dependencies:** X509V3 method framework, CONF `STACK_OF(CONF_VALUE)`, ASN.1 integer helpers, OpenSSL error APIs.
- **Integration role:** Lets extension text config round-trip to ASN.1 and back for cert generation/parsing.
- **Risks:** Only known names are mapped; others must be numeric 0..65535; parse errors rely on strict decimal syntax.
- **Study notes:** Good minimal example of V3 extension method wiring with custom i2v/v2i.

## `sources/security/openssl/crypto/x509/v3_usernotice.c`
- **Purpose:** Defines and prints User Notice syntax extension data.
- **Important symbols/config:** `OSSL_USER_NOTICE_SYNTAX` (SEQUENCE OF `USERNOTICE`), `ossl_v3_user_notice`, `print_notice`, `i2r_USER_NOTICE_SYNTAX`.
- **Dependencies:** ASN.1 templates, BIO output, integer-to-string helper `i2s_ASN1_INTEGER`.
- **Integration role:** Readable rendering path (`i2r`) for `NID_user_notice`; no custom parse path here.
- **Risks:** Outputs raw text bytes/lengths; formatting depends on stored ASN.1 string contents.
- **Study notes:** Focuses on display logic rather than config-to-internal conversion.

## `sources/security/openssl/crypto/x509/v3_utf8.c`
- **Purpose:** UTF8String extension support, currently for `NID_subjectSignTool`.
- **Important symbols/config:** `ossl_v3_utf8_list`, `i2s_ASN1_UTF8STRING`, `s2i_ASN1_UTF8STRING`.
- **Dependencies:** X509V3 extension macro `EXT_UTF8STRING`, ASN.1 string APIs, optional EBCDIC conversion.
- **Integration role:** Generic string conversion helpers used by UTF8-based V3 extensions.
- **Risks:** Empty/null UTF8 inputs rejected; simple byte copy means no semantic UTF-8 validation here.
- **Study notes:** Small utility file with one concrete extension registration plus generic converters.

## `sources/security/openssl/crypto/x509/v3_utl.c`
- **Purpose:** Core X509v3 utility layer: value parsing/building, name/email/IP handling, SAN/CN matching, wildcard logic.
- **Important symbols/config:** `X509V3_add_value*`, `X509V3_parse_list`, `s2i_ASN1_INTEGER`, `ossl_x509_check_host/rfc822/smtputf8/ip`, IPv4/IPv6 parsers, wildcard validators.
- **Dependencies:** ASN.1, BN, CONF parser, name/SAN APIs, OpenSSL ctype/crypto helpers.
- **Integration role:** Shared backbone for extension config parsing and identity verification behavior.
- **Risks:** Security-sensitive matching semantics (wildcards, IDNA, CN fallback flags); parser strictness changes can alter compatibility.
- **Study notes:** High-value file for hostname/email/IP verification behavior and edge-case handling.

## `sources/security/openssl/crypto/x509/v3err.c`
- **Purpose:** Generated reason-string table for `ERR_LIB_X509V3`.
- **Important symbols/config:** `X509V3_str_reasons[]`, `ossl_err_load_X509V3_strings()`.
- **Dependencies:** OpenSSL ERR subsystem.
- **Integration role:** Human-readable errors for X509v3 operations.
- **Risks:** Generated file; manual edits should not be made.
- **Study notes:** Update path is `util/mkerr.pl` + error header definitions.

## `sources/security/openssl/crypto/x509/x509_acert.c`
- **Purpose:** Attribute Certificate (RFC 5755) ASN.1 definitions and access/manipulation APIs.
- **Important symbols/config:** ASN.1 templates for `X509_ACERT`, `X509_ACERT_INFO`, holder/issuer structs; getters; attribute add/delete/query; extension add/get; `X509_ACERT_add_attr_nconf`.
- **Dependencies:** ASN.1 template engine, X509 attribute helpers (`X509at_*`), CONF parsing, X509V3 extension helpers.
- **Integration role:** Enables ACERT encode/decode, PEM I/O, attribute and extension management.
- **Risks:** `add_attr_nconf` accepts generated ASN.1 (`ASN1:` prefix), so config correctness is critical; malformed values fail at runtime.
- **Study notes:** Distinct from standard cert path; bridges config-driven attributes and ASN.1 encoding.

## `sources/security/openssl/crypto/x509/x509_acert.h`
- **Purpose:** Internal ACERT declarations and constants.
- **Important symbols/config:** `X509_ACERT_ISSUER_V2`, `DECLARE_ASN1_ITEM(...)` declarations.
- **Dependencies:** `<crypto/x509_acert.h>` and ASN.1 item infrastructure.
- **Integration role:** Internal header used by ACERT implementation units.
- **Risks:** Minimal; mostly declarations.
- **Study notes:** Confirms internal/public split for ACERT types.

## `sources/security/openssl/crypto/x509/x509_att.c`
- **Purpose:** Generic X.509 attribute stack and `X509_ATTRIBUTE` construction/manipulation.
- **Important symbols/config:** `X509at_get_*`, `X509at_add1_*`, `ossl_x509at_add1_*` (no-dup variants), `X509_ATTRIBUTE_set1_data/object`, `X509at_get0_data_by_OBJ`.
- **Dependencies:** ASN.1 object/type/string APIs, object registry (`OBJ_*`), error framework.
- **Integration role:** Shared attribute substrate used by CSR and ACERT code.
- **Risks:** Duplicate handling differs between `ossl_` and non-`ossl_` entry points; callers must choose correct semantics.
- **Study notes:** Important for understanding attribute ownership, duplication, and type enforcement.

## `sources/security/openssl/crypto/x509/x509_cmp.c`
- **Purpose:** Certificate/CRL/name comparison, hashing, cert stack insertion, key matching, Suite B checks.
- **Important symbols/config:** `X509_cmp`, `X509_NAME_cmp/hash_ex/hash_old`, `X509_add_cert(s)`, `X509_check_private_key`, `X509_chain_check_suiteb`.
- **Dependencies:** EVP digest/fetch, SHA/MD5 paths, cached canonical encodings, verification flags.
- **Integration role:** Core comparison and dedup logic used by stores/chains and API consumers.
- **Risks:** Legacy MD5 hash APIs still present; comparison may depend on cached encoding generation success.
- **Study notes:** Read with store code (`x509_lu.c`) for duplicate detection behavior.

## `sources/security/openssl/crypto/x509/x509_d2.c`
- **Purpose:** Convenience loaders for trust store default paths/files/directories/URIs.
- **Important symbols/config:** `X509_STORE_set_default_paths_ex`, `X509_STORE_load_file/path/store/_locations`.
- **Dependencies:** `X509_LOOKUP_*` methods, optional `OSSL_LIB_CTX`/`propq`.
- **Integration role:** Primary high-level API for populating `X509_STORE`.
- **Risks:** Some lookup calls ignore return values in default setup then clear error stack; can mask non-fatal loader issues.
- **Study notes:** Understand interaction with lookup method registration in `x509_lu.c`.

## `sources/security/openssl/crypto/x509/x509_def.c`
- **Purpose:** Returns platform default certificate/key directory/file locations.
- **Important symbols/config:** `X509_get_default_*`, Windows `RUN_ONCE` initialization and path composition.
- **Dependencies:** build-time macros (`X509_CERT_DIR`, etc.), OpenSSL dir helper `ossl_get_openssldir`.
- **Integration role:** Used by default store path loaders and apps.
- **Risks:** Platform-specific path formation nuances, especially Windows suffix concatenation.
- **Study notes:** Small but important for deployment defaults.

## `sources/security/openssl/crypto/x509/x509_err.c`
- **Purpose:** Generated reason-string table for `ERR_LIB_X509`.
- **Important symbols/config:** `X509_str_reasons[]`, `ossl_err_load_X509_strings()`.
- **Dependencies:** ERR subsystem.
- **Integration role:** User/developer-facing error text for X509 APIs.
- **Risks:** Generated artifact; edit source definitions, not this file.
- **Study notes:** Mirrors x509v3 error-table pattern.

## `sources/security/openssl/crypto/x509/x509_ext.c`
- **Purpose:** Object-level extension APIs for cert/CRL/revoked entries.
- **Important symbols/config:** `X509_*_get_ext_*`, `X509_*_add1_ext_i2d`, `X509_*_delete_ext`, `X509_add_ext`.
- **Dependencies:** lower-level `X509v3_*` extension stack helpers.
- **Integration role:** Public-facing wrappers that also mark owning structures “modified”.
- **Risks:** “Ignored empty extension” behavior can create empty stack then cleanup; caller assumptions about stack existence can break.
- **Study notes:** Tracks encode-invalidating flags (`enc.modified`) carefully.

## `sources/security/openssl/crypto/x509/x509_local.h`
- **Purpose:** Internal X509 module structures, macros, and private function declarations.
- **Important symbols/config:** `X509_VERIFY_PARAM_st`, `X509_STORE`/`X509_LOOKUP` internals, hash table key defs, `X509V3_conf_add_error_name_value`.
- **Dependencies:** internal refcount, hashtable, ASN.1 internals.
- **Integration role:** Central internal contract across X509 implementation files.
- **Risks:** Internal ABI-like coupling; changes ripple widely.
- **Study notes:** Essential map of state ownership and callback extension points.

## `sources/security/openssl/crypto/x509/x509_lu.c`
- **Purpose:** X509 store/lookup implementation, caching, locking, object insertion/retrieval.
- **Important symbols/config:** `X509_STORE_new/free/up_ref`, `X509_STORE_add_lookup`, `ossl_x509_store_ctx_get_by_subject`, hashtable-backed subject cache, `X509_STORE_get1_*`.
- **Dependencies:** internal hashtable/RCU/refcount/thread locks, compare helpers from `x509_cmp.c`.
- **Integration role:** Runtime trust material cache and retrieval engine for verification.
- **Risks:** Concurrency and cache consistency complexity; mixed hashtable/legacy stack paths.
- **Study notes:** Key file for understanding cert/CRL lookup performance and thread-safety.

## `sources/security/openssl/crypto/x509/x509_meth.c`
- **Purpose:** Builder/getter APIs for custom `X509_LOOKUP_METHOD`.
- **Important symbols/config:** `X509_LOOKUP_meth_new/free`, setter/getter pairs for callback hooks.
- **Dependencies:** `x509_local.h` method struct layout.
- **Integration role:** Extensibility surface for custom lookup backends.
- **Risks:** Callback misuse can destabilize store behavior; no deep validation at set-time.
- **Study notes:** Simple plumbing but important for plugin-style trust sources.

## `sources/security/openssl/crypto/x509/x509_obj.c`
- **Purpose:** Legacy one-line string rendering of `X509_NAME`.
- **Important symbols/config:** `X509_NAME_oneline`, size guard `NAME_ONELINE_MAX`, escaping behavior.
- **Dependencies:** OBJ short names, BUF_MEM growth, ctype/hex helpers.
- **Integration role:** Compatibility API for textual DN formatting.
- **Risks:** Legacy format ambiguities; not a robust canonical serialization.
- **Study notes:** Useful for debugging output, not strict parsing/identity logic.

## `sources/security/openssl/crypto/x509/x509_r2x.c`
- **Purpose:** Converts CSR (`X509_REQ`) to self-issued `X509` certificate.
- **Important symbols/config:** `X509_REQ_to_X509`.
- **Dependencies:** cert set APIs, request public key extraction, signing APIs.
- **Integration role:** Convenience path for quickly issuing from request.
- **Risks:** Uses `EVP_md5()` for signing in this helper, which is weak/legacy.
- **Study notes:** Historical utility; modern issuance should use stronger digest selection.

## `sources/security/openssl/crypto/x509/x509_req.c`
- **Purpose:** CSR conversion, pubkey/signature accessors, extension attribute handling, attribute mutation APIs.
- **Important symbols/config:** `X509_to_X509_REQ`, `X509_REQ_get_extensions`, `X509_REQ_add_extensions_nid`, `ext_nids` list (`ext_req`, `ms_ext_req`), `i2d_re_X509_REQ_tbs`.
- **Dependencies:** attribute helpers (`X509at_*`), ASN.1 encode/decode, object/NID APIs.
- **Integration role:** Central CSR manipulation path, including non-standard extension OID compatibility.
- **Risks:** Global mutable `ext_nids` pointer is process-wide behavior; extension attribute type must be ASN.1 SEQUENCE.
- **Study notes:** Good place to trace how CSR extension requests are packed/unpacked.

## `sources/security/openssl/crypto/x509/x509_set.c`
- **Purpose:** Core setters/getters and signature-info derivation for `X509`.
- **Important symbols/config:** `X509_set_*` field mutators, `ossl_x509_set1_time`, `X509_up_ref`, `X509_get_signature_info`, internal `x509_sig_info_init`.
- **Dependencies:** ASN.1 time/string APIs, EVP digest fetch, key metadata APIs.
- **Integration role:** Maintains `enc.modified` correctness and provides algorithm security metadata.
- **Risks:** Signature security-bit heuristics include special-case reductions (SHA1/MD5); depends on digest fetch availability.
- **Study notes:** Important for mutation side-effects and policy/security checks.

## `sources/security/openssl/crypto/x509/x509_trust.c`
- **Purpose:** Trust model registry and evaluation logic for certificate purposes.
- **Important symbols/config:** static `trstandard[]`, dynamic `trtable`, `X509_check_trust`, `X509_TRUST_add`, `obj_trust`.
- **Dependencies:** certificate aux trust/reject OIDs, purpose checks, object NIDs.
- **Integration role:** Determines trusted/rejected/untrusted outcomes for EKU-style trust decisions.
- **Risks:** Subtle semantics around `anyEKU`, self-signed compatibility flags, and explicit trust/reject precedence.
- **Study notes:** Critical for interpreting chain acceptance under custom trust settings.

## `sources/security/openssl/crypto/x509/x509_txt.c`
- **Purpose:** Maps verify error codes to human-readable strings.
- **Important symbols/config:** `X509_verify_cert_error_string`.
- **Dependencies:** `X509_V_ERR_*` constants.
- **Integration role:** User-visible diagnostics in TLS/PKI verification failures.
- **Risks:** Default fallback string is non-specific; coverage must track header/docs.
- **Study notes:** Keep synchronized with `x509_vfy.h` and manpage notes (comment indicates this).

## `sources/security/openssl/crypto/x509/x509_v3.c`
- **Purpose:** Low-level extension stack manipulation and `X509_EXTENSION` object constructors/accessors.
- **Important symbols/config:** `X509v3_get_ext_*`, `X509v3_add_ext`, `X509v3_add_extensions`, `X509_EXTENSION_create_by_*`, `ossl_ignored_x509_extension` handling.
- **Dependencies:** ASN.1 object/octet APIs, stack APIs, internal ignore-policy helper.
- **Integration role:** Foundational layer used by cert/CRL/revoked wrapper APIs.
- **Risks:** Duplicate replacement behavior in `X509v3_add_extensions` removes all same-OID entries before add; caller must expect overwrite semantics.
- **Study notes:** Core mechanics for extension lifecycle and stack null/empty normalization.

