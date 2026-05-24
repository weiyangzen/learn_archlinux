# Research: sources/security/openssl/crypto/ts/ts_verify_ctx.c

Source group: `group-026934-7c9d5a1bd9c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/crypto/ts/build.info`
- Purpose: Build manifest for the `crypto/ts` module inside `libcrypto`.
- Important symbols/configuration: `LIBS=../../libcrypto`; `SOURCE[../../libcrypto]` enumerates TS compilation units.
- Dependencies: OpenSSL build system metadata format (`build.info` conventions).
- Integration role: Defines which TS source files are linked into `libcrypto` (request/response ASN.1, config, print, sign/verify, context).
- Risks: Missing/extra file entries here can silently break TS feature coverage at build/link time.
- Study notes: This is the module boundary anchor; use it first to map TS code ownership.

## FILE: `sources/security/openssl/crypto/ts/ts_asn1.c`
- Purpose: ASN.1 schema declarations and encode/decode helpers for TS core objects (`TS_REQ`, `TS_RESP`, `TS_TST_INFO`, etc.).
- Important symbols/configuration: `ASN1_SEQUENCE(...)`, `IMPLEMENT_ASN1_FUNCTIONS`, `IMPLEMENT_ASN1_DUP_FUNCTION`; `ts_resp_cb()` lifecycle callback; `PKCS7_to_TS_TST_INFO()`.
- Dependencies: OpenSSL ASN.1 template machinery, PKCS7 internals, TS error library.
- Integration role: Canonical serialization/deserialization layer used by request parsing, response generation, and verification.
- Risks: `TS_RESP` validity depends on callback logic (`ts_resp_set_tst_info`) keeping status/token consistency; malformed PKCS7 content must be handled safely.
- Study notes: Focus on `TS_RESP` callback flow (`NEW_POST`/`FREE_POST`/`D2I_POST`) and how embedded `TSTInfo` is extracted from signed PKCS7.

## FILE: `sources/security/openssl/crypto/ts/ts_conf.c`
- Purpose: Loads TSA config and applies it to `TS_RESP_CTX`.
- Important symbols/configuration: `ENV_*` keys (`signer_cert`, `digests`, `default_policy`, `accuracy`, `ess_cert_id_alg`, etc.); `TS_CONF_set_*` setters.
- Dependencies: OpenSSL `CONF`, PEM/X509 loaders, digest/object lookup, TS response context APIs.
- Integration role: Bridge from text config to runtime TSA behavior (keys/certs/policies/digests/flags/time precision).
- Risks: Uses `atoi` for accuracy fields (weak input validation); yes/no parsing is strict and case-sensitive; misconfig can degrade policy/digest enforcement.
- Study notes: Read alongside `ts_rsp_sign.c` to see which context fields are mandatory for successful signing.

## FILE: `sources/security/openssl/crypto/ts/ts_err.c`
- Purpose: Registers TS-specific human-readable error strings.
- Important symbols/configuration: `TS_str_reasons[]`; `ossl_err_load_TS_strings()`.
- Dependencies: OpenSSL ERR subsystem; guarded by `OPENSSL_NO_TS` / `OPENSSL_NO_ERR`.
- Integration role: Converts TS error codes raised across module into diagnosable text.
- Risks: Generated table can drift from actual raised codes if regeneration workflow is skipped.
- Study notes: Useful index of all major failure classes in TS request/response/sign/verify paths.

## FILE: `sources/security/openssl/crypto/ts/ts_lib.c`
- Purpose: Shared print/format helpers for TS structures.
- Important symbols/configuration: `TS_ASN1_INTEGER_print_bio`, `TS_OBJ_print_bio`, `TS_ext_print_bio`, `TS_X509_ALGOR_print_bio`, `TS_MSG_IMPRINT_print_bio`.
- Dependencies: BIO I/O, BN conversion, X509v3 extension printing.
- Integration role: Reused by request/response pretty-printers for diagnostics and CLI-style output.
- Risks: Primarily presentation code, but failures here can hide debugging context.
- Study notes: Good utility layer reference for object-to-text behavior used by `*_print_bio` files.

## FILE: `sources/security/openssl/crypto/ts/ts_local.h`
- Purpose: Internal TS struct definitions and private context state.
- Important symbols/configuration: Internal layouts for `TS_REQ`, `TS_RESP`, `TS_TST_INFO`, `TS_resp_ctx`, `TS_verify_ctx`; callback fields (`serial_cb`, `time_cb`, `extension_cb`).
- Dependencies: ASN.1, X509, PKCS7, EVP, OpenSSL libctx.
- Integration role: Contract between TS source files (not public API boundary), enabling direct field access across implementation units.
- Risks: Tight coupling; internal layout changes have broad impact and can introduce memory/ownership bugs.
- Study notes: Read first when tracing who owns/frees objects in setters, callbacks, and cleanup paths.

## FILE: `sources/security/openssl/crypto/ts/ts_req_print.c`
- Purpose: Human-readable dump of `TS_REQ`.
- Important symbols/configuration: `TS_REQ_print_bio`; prints version, imprint, policy, nonce, certReq, extensions.
- Dependencies: Shared print helpers from `ts_lib.c`; TS getter APIs.
- Integration role: Diagnostics/introspection for incoming timestamp requests.
- Risks: Assumes request internals are structurally valid; not a validator.
- Study notes: Output format mirrors core request fields in RFC3161 structure.

## FILE: `sources/security/openssl/crypto/ts/ts_req_utils.c`
- Purpose: `TS_REQ` and `TS_MSG_IMPRINT` mutators/accessors plus extension helpers.
- Important symbols/configuration: `TS_REQ_set_*`, `TS_MSG_IMPRINT_set_*`, extension functions (`TS_REQ_add_ext`, `TS_REQ_get_ext_d2i`, etc.).
- Dependencies: ASN.1 duplication/free patterns, OBJ/X509v3 extension APIs, TS error raising.
- Integration role: Safe-ish API façade for request object construction and inspection.
- Risks: Pointer-ownership semantics depend on deep-copy behavior; misuse of direct struct access elsewhere can bypass these safeguards.
- Study notes: Most setters duplicate input then replace old value, which is key for avoiding aliasing bugs.

## FILE: `sources/security/openssl/crypto/ts/ts_rsp_print.c`
- Purpose: Human-readable dump of `TS_RESP`, `TS_STATUS_INFO`, and `TS_TST_INFO`.
- Important symbols/configuration: `TS_RESP_print_bio`, `TS_STATUS_INFO_print_bio`, `TS_TST_INFO_print_bio`, `ts_ACCURACY_print_bio`, status/failure maps.
- Dependencies: TS print helpers, ASN.1 string/time formatting, GENERAL_NAME/X509V3 printers.
- Integration role: Operational debugging view for TSA responses and embedded token metadata.
- Risks: Display-only mapping must stay aligned with status/failure bit definitions.
- Study notes: Failure-map text is useful when correlating verification errors to RFC3161 status bits.

## FILE: `sources/security/openssl/crypto/ts/ts_rsp_sign.c`
- Purpose: Core TSA response generation and signing pipeline.
- Important symbols/configuration: `TS_RESP_CTX_*` config APIs; `TS_RESP_create_response`; internal stages `ts_RESP_check_request`, `ts_RESP_get_policy`, `ts_RESP_create_tst_info`, `ts_RESP_sign`; default callbacks.
- Dependencies: PKCS7 signing, ESS signing-certificate attrs, EVP digest fetch, time utilities, TS ASN.1 models.
- Integration role: Produces signed RFC3161 timestamp tokens from requests under policy/config constraints.
- Risks: Default serial callback returns constant `1` unless overridden; correctness relies on caller setting signer/policy/md lists; digest/provider fetching branches can surprise in mixed provider setups.
- Study notes: Trace error/status transitions through `TS_RESP_CTX_set_status_info(_cond)` to understand rejection behavior and failure signaling.

## FILE: `sources/security/openssl/crypto/ts/ts_rsp_utils.c`
- Purpose: Set/get utilities for `TS_RESP`, `TS_TST_INFO`, `TS_ACCURACY`, `TS_STATUS_INFO`, including extension helpers.
- Important symbols/configuration: `TS_RESP_set_status_info`, `TS_RESP_set_tst_info`, `TS_TST_INFO_set_*`, `TS_ACCURACY_set_*`, `TS_STATUS_INFO_get0_*`.
- Dependencies: ASN.1/object duplication and X509v3 extension helpers.
- Integration role: Object mutation layer used by signer and verifier paths to manage response/token fields.
- Risks: Ownership transfer in `TS_RESP_set_tst_info` is explicit and easy to misuse if caller assumptions are wrong.
- Study notes: Compare with `ts_req_utils.c`; both follow “dup-then-replace” style for safer object lifetimes.

## FILE: `sources/security/openssl/crypto/ts/ts_rsp_verify.c`
- Purpose: Verification engine for timestamp responses/tokens.
- Important symbols/configuration: `TS_RESP_verify_signature`, `TS_RESP_verify_response`, `TS_RESP_verify_token`, `int_ts_RESP_verify_token`; checks for policy/imprint/nonce/TSA name/status.
- Dependencies: PKCS7 signature verification, X509 path validation (`X509_PURPOSE_TIMESTAMP_SIGN`), ESS signing cert checks, digest recomputation.
- Integration role: Security gate for relying-party validation of TSA outputs.
- Risks: Verification behavior is flag-driven; missing flags can skip checks; fixed-size status text buffer logic depends on bounded mapped strings.
- Study notes: Start with `int_ts_RESP_verify_token` to map which `TS_VFY_*` flag triggers which concrete check.

## FILE: `sources/security/openssl/crypto/ts/ts_verify_ctx.c`
- Purpose: Lifecycle and ownership management for `TS_VERIFY_CTX`; conversion helper from request to verify context.
- Important symbols/configuration: `TS_VERIFY_CTX_new/free/cleanup`; `set0_*` ownership-taking setters; `TS_REQ_to_TS_VERIFY_CTX`.
- Dependencies: OpenSSL memory/X509/ASN.1 primitives; TS request internals.
- Integration role: Caller-facing context assembly for verify routines in `ts_rsp_verify.c`.
- Risks: `set0_*` APIs free previous values and assume ownership of new pointers; misuse can cause double-free/use-after-free in callers.
- Study notes: `TS_REQ_to_TS_VERIFY_CTX` enables request-derived verification defaults (`TS_VFY_ALL_IMPRINT` minus TSA-name/signature).

