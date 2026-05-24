# Research: sources/security/openssl/doc/man3/OSSL_CRMF_MSG_set1_regCtrl_regToken.pod

Source group: `group-026991-dd2638810591`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/doc/man3/OCSP_REQUEST_new.pod`
- **Purpose:** Documents OCSP request object lifecycle and request-building/signing APIs.
- **Important symbols/config:** `OCSP_REQUEST_new/free`, `OCSP_request_add0_id`, `OCSP_request_sign`, `OCSP_request_add1_cert`, `OCSP_request_onereq_count/get0`; `OCSP_NOCERTS` controls cert embedding.
- **Dependencies/integration:** Uses `<openssl/ocsp.h>`, `X509`, `EVP_PKEY`, digest selection, and pairs with `OCSP_cert_to_id`, nonce, send/response APIs.
- **Risks/study notes:** Ownership is mixed (`add0` transfers ownership; `add1` copies/increments usage semantics); `get0` returns internal pointers; index bounds and `-1`/`NULL` error handling matter.

## `sources/security/openssl/doc/man3/OCSP_cert_to_id.pod`
- **Purpose:** Defines creation/comparison/introspection of `OCSP_CERTID`.
- **Important symbols/config:** `OCSP_cert_to_id`, `OCSP_cert_id_new`, `OCSP_id_cmp`, `OCSP_id_issuer_cmp`, `OCSP_id_get0_info`; default digest is SHA1 when `dgst == NULL`.
- **Dependencies/integration:** Depends on issuer/subject cert structures and is the primary input to OCSP request/response lookup functions.
- **Risks/study notes:** `get0_info` exposes internal pointers (must not free); digest choice affects responder matching and interoperability.

## `sources/security/openssl/doc/man3/OCSP_request_add1_nonce.pod`
- **Purpose:** Covers nonce add/copy/check routines for OCSP anti-replay.
- **Important symbols/config:** `OCSP_request_add1_nonce`, `OCSP_basic_add1_nonce`, `OCSP_copy_nonce`, `OCSP_check_nonce`; default nonce len is currently 16.
- **Dependencies/integration:** Connects OCSP request generation and OCSP basic response validation.
- **Risks/study notes:** `OCSP_check_nonce()` has multi-valued status (`-1/0/1/2/3`) and requires careful policy handling; responders may omit nonce due to caching.

## `sources/security/openssl/doc/man3/OCSP_resp_find_status.pod`
- **Purpose:** Central OCSP response parsing and verification utility reference.
- **Important symbols/config:** `OCSP_resp_find_status`, `OCSP_resp_find/get0/count`, `OCSP_check_validity`, `OCSP_basic_verify`; many flags (`OCSP_NOINTERN`, `OCSP_NOSIGS`, `OCSP_NOVERIFY`, `OCSP_PARTIAL_CHAIN`, etc.).
- **Dependencies/integration:** Uses `OCSP_BASICRESP`, `OCSP_CERTID`, X.509 store/path validation, responder-ID and signer extraction.
- **Risks/study notes:** Time-window checks (`thisUpdate`/`nextUpdate`/`maxsec`) are easy to misconfigure; `get0` time pointers are borrowed; verification flags can weaken security if misused.

## `sources/security/openssl/doc/man3/OCSP_response_status.pod`
- **Purpose:** Describes OCSP response status inspection, creation, responder ID handling, and basic response signing.
- **Important symbols/config:** `OCSP_response_status`, `OCSP_response_get1_basic`, `OCSP_response_create`, `OCSP_RESPID_*`, `OCSP_basic_sign/_ctx`; `OCSP_RESPID_KEY` and `OCSP_NOCERTS`.
- **Dependencies/integration:** Works with OCSP basic response construction and signature workflows, including provider fetch (`*_ex` functions with `libctx/propq`).
- **Risks/study notes:** Typo-like mismatch in docs (`OCSP_RESPONSE_status()` in return section) is documentation noise; SHA1-based responder key ID behavior may matter for compliance/policy.

## `sources/security/openssl/doc/man3/OCSP_sendreq_new.pod`
- **Purpose:** HTTP transport APIs for OCSP request/response exchange.
- **Important symbols/config:** `OCSP_sendreq_new`, `OCSP_sendreq_bio`; legacy `OCSP_REQ_CTX*` APIs deprecated since 3.0.
- **Dependencies/integration:** Built on `OSSL_HTTP_REQ_CTX`/`OSSL_HTTP_transfer`; caller must provide connected `BIO` and URL path parts.
- **Risks/study notes:** `OCSP_sendreq_bio()` is compatibility-only (no timeout/header controls); migration to `OSSL_HTTP_transfer` is preferred.

## `sources/security/openssl/doc/man3/OPENSSL_Applink.pod`
- **Purpose:** Explains Win32 runtime glue between app and OpenSSL BIO.
- **Important symbols/config:** `OPENSSL_Applink()` export; compile/link `applink.c` from OpenSSL headers area.
- **Dependencies/integration:** Windows/compiler-runtime boundary only.
- **Risks/study notes:** App should not re-implement semantics; incorrect linkage can cause runtime I/O incompatibilities.

## `sources/security/openssl/doc/man3/OPENSSL_FILE.pod`
- **Purpose:** Documents compile-time utility macros for file/line/function/stringification.
- **Important symbols/config:** `OPENSSL_FILE`, `OPENSSL_LINE`, `OPENSSL_FUNC`, `OPENSSL_MSTR`, `OPENSSL_MSTR_HELPER`; behavior changes with `OPENSSL_NO_FILENAMES`.
- **Dependencies/integration:** Used broadly for diagnostics and macro expansion in libcrypto headers.
- **Risks/study notes:** Turning off filenames reduces debug traceability; function-name fallback may be `"(unknown function)"`.

## `sources/security/openssl/doc/man3/OPENSSL_LH_COMPFUNC.pod`
- **Purpose:** Full API surface for typed and untyped LHASH dynamic hash tables.
- **Important symbols/config:** `DEFINE_LHASH_OF_EX`, `lh_TYPE_*`, `OPENSSL_LH_*`, callback typedefs/macros, load factor via `*_set_down_load`.
- **Dependencies/integration:** Core utility used by many OpenSSL internals; typed wrappers sit atop generic `OPENSSL_LH`.
- **Risks/study notes:** Not thread-safe without external locks; `doall` + mutation rules are strict (`insert` never safe, `delete` only with contraction disabled); `insert` `NULL` ambiguity requires `*_error()` checks.

## `sources/security/openssl/doc/man3/OPENSSL_LH_stats.pod`
- **Purpose:** Legacy LHASH statistics output functions.
- **Important symbols/config:** `OPENSSL_LH_stats*`, `OPENSSL_LH_node_stats*`, `OPENSSL_LH_node_usage_stats*`; deprecated since 3.1.
- **Dependencies/integration:** Works with `LHASH` and optional BIO/FILE output.
- **Risks/study notes:** Deprecated and partially stale metrics (some always zero); lock discipline still required.

## `sources/security/openssl/doc/man3/OPENSSL_config.pod`
- **Purpose:** Documents deprecated simple config entrypoints.
- **Important symbols/config:** `OPENSSL_config`, `OPENSSL_no_config`; `OPENSSL_CONF` env var; hidden via `OPENSSL_API_COMPAT`.
- **Dependencies/integration:** Legacy front-end to config loading; modern path is `OPENSSL_init_crypto` + `CONF_modules_load*`.
- **Risks/study notes:** Errors are silently ignored; deprecated behavior can hide misconfiguration in production.

## `sources/security/openssl/doc/man3/OPENSSL_fork_prepare.pod`
- **Purpose:** Describes deprecated fork lifecycle hooks.
- **Important symbols/config:** `OPENSSL_fork_prepare/parent/child`; deprecated since 3.0.
- **Dependencies/integration:** Historically tied to `OPENSSL_INIT_ATFORK` / `pthread_atfork`.
- **Risks/study notes:** Marked currently unused; platform-specific fork/thread edge cases remain relevant when lifecycle is nonstandard.

## `sources/security/openssl/doc/man3/OPENSSL_gmtime.pod`
- **Purpose:** OpenSSL-specific time conversion/adjust/diff helpers.
- **Important symbols/config:** `OPENSSL_gmtime`, `OPENSSL_gmtime_adj/diff`, `OPENSSL_timegm`, `OPENSSL_posix_to_tm`, `OPENSSL_tm_to_posix`.
- **Dependencies/integration:** Used around ASN.1 time handling (`struct tm`, POSIX seconds).
- **Risks/study notes:** Valid range is year 0..9999; only selected `tm` fields are considered; platform `time_t` limits reduce portability for some APIs.

## `sources/security/openssl/doc/man3/OPENSSL_hexchar2int.pod`
- **Purpose:** Hex string/byte buffer conversion primitives.
- **Important symbols/config:** `OPENSSL_hexchar2int`, `OPENSSL_hexstr2buf(_ex)`, `OPENSSL_buf2hexstr(_ex)`; optional separator handling.
- **Dependencies/integration:** Utility layer for textual key/ID parsing and formatting.
- **Risks/study notes:** Caller manages buffer sizes; odd hex digit count is error; allocated-return variants require `OPENSSL_free`.

## `sources/security/openssl/doc/man3/OPENSSL_ia32cap.pod`
- **Purpose:** Documents x86/x86_64 CPU capability vector model and env override syntax.
- **Important symbols/config:** `OPENSSL_ia32cap` with `LV0:LV1:...`; overwrite and `~mask` disable modes.
- **Dependencies/integration:** Affects runtime assembly/code-path dispatch for crypto performance/security behavior.
- **Risks/study notes:** Incorrect masking can disable protections or crash performance assumptions; compatibility semantics for short forms can zero later vectors.

## `sources/security/openssl/doc/man3/OPENSSL_init_crypto.pod`
- **Purpose:** Canonical libcrypto init/cleanup/thread-resource API.
- **Important symbols/config:** `OPENSSL_init_crypto`, `OPENSSL_cleanup`, `OPENSSL_thread_stop(_ex)`, `OPENSSL_INIT_SETTINGS` setters, many `OPENSSL_INIT_*` flags.
- **Dependencies/integration:** Global lifecycle root for config loading, algorithm registration, async, atfork, and per-thread teardown.
- **Risks/study notes:** Nondefault options must be set before any implicit OpenSSL call; after `OPENSSL_cleanup()` library is not reinitializable; dynamic loading/thread teardown order is a major operational pitfall.

## `sources/security/openssl/doc/man3/OPENSSL_init_ssl.pod`
- **Purpose:** libssl + libcrypto combined initialization entrypoint.
- **Important symbols/config:** `OPENSSL_init_ssl(opts, settings)` plus SSL-string flags (`OPENSSL_INIT_LOAD_SSL_STRINGS` and inverse).
- **Dependencies/integration:** Delegates crypto options to `OPENSSL_init_crypto`; central for TLS applications needing explicit nondefault init.
- **Risks/study notes:** First-call-wins behavior for conflicting options can surprise layered libraries.

## `sources/security/openssl/doc/man3/OPENSSL_instrument_bus.pod`
- **Purpose:** Legacy entropy-support timing instrumentation on memory bus.
- **Important symbols/config:** `OPENSSL_instrument_bus`, `OPENSSL_instrument_bus2`; deprecated since 3.6.
- **Dependencies/integration:** CPU feature gated (`OPENSSL_CPUID_OBJ`); tied to RNG historical entropy collection.
- **Risks/study notes:** Deprecated/subject to removal; unsupported CPU features return 0 and no data.

## `sources/security/openssl/doc/man3/OPENSSL_load_builtin_modules.pod`
- **Purpose:** Registers standard OpenSSL config modules.
- **Important symbols/config:** `OPENSSL_load_builtin_modules`, `ASN1_add_oid_module`.
- **Dependencies/integration:** Required when using low-level config APIs directly; auto-invoked by deprecated `OPENSSL_config`.
- **Risks/study notes:** Selective module loading risks future functionality gaps.

## `sources/security/openssl/doc/man3/OPENSSL_load_u16_le.pod`
- **Purpose:** Inline byte-order load/store helpers for fixed-width integers.
- **Important symbols/config:** `OPENSSL_load_u{16,32,64}_{le,be}` and `OPENSSL_store_*`; added in 3.5.
- **Dependencies/integration:** Header-only low-level utility (`<openssl/byteorder.h>`) used in protocol/encoding code.
- **Risks/study notes:** No bounds checks; caller must guarantee valid buffer size and alignment assumptions.

## `sources/security/openssl/doc/man3/OPENSSL_malloc.pod`
- **Purpose:** Comprehensive memory allocation, duplication, secure-clear, and allocator-hook APIs.
- **Important symbols/config:** `OPENSSL_malloc/free/realloc/zalloc`, array-safe variants, aligned alloc, `OPENSSL_cleanse`, `CRYPTO_set_mem_functions`, debug/deprecated mem-leak functions, env knobs (`OPENSSL_MALLOC_FAILURES`, etc.).
- **Dependencies/integration:** Foundational runtime API across libcrypto/libssl; supports fault injection and custom allocators.
- **Risks/study notes:** Alignment API has `freeptr` contract; allocator swapping only before allocations; deprecated leak-debug APIs are no-ops; `OPENSSL_strtoul` success still needs consumption checks.

## `sources/security/openssl/doc/man3/OPENSSL_ppccap.pod`
- **Purpose:** PowerPC capability override and feature-bit semantics.
- **Important symbols/config:** `OPENSSL_ppccap` numeric bitmask, named feature flags (`PPC_ALTIVEC`, `PPC_CRYPTO207`, etc.).
- **Dependencies/integration:** Influences PPC optimized crypto path selection.
- **Risks/study notes:** Enabling unsupported bits can cause `SIGILL`; OS-level vector disable interactions are explicitly dangerous.

## `sources/security/openssl/doc/man3/OPENSSL_riscvcap.pod`
- **Purpose:** RISC-V extension capability configuration and override format.
- **Important symbols/config:** `OPENSSL_riscvcap="rv64gc_v_zba_..."` with underscore-prefixed extensions; Linux hwprobe-based detection.
- **Dependencies/integration:** Controls ISA-accelerated codepaths for RISC-V builds.
- **Risks/study notes:** Extension implication is not automatic (e.g., `b` does not imply `zba/zbb/zbs`), so manual strings can under-enable unexpectedly.

## `sources/security/openssl/doc/man3/OPENSSL_s390xcap.pod`
- **Purpose:** IBM z capability mask grammar and instruction/facility toggles.
- **Important symbols/config:** `OPENSSL_s390xcap` token list (`z16`, `stfle:...`, `kimd:...`, `nocex`), mask inversion via `~`.
- **Dependencies/integration:** Drives z/Architecture acceleration dispatch and crypto adapter use.
- **Risks/study notes:** Complex token/mask semantics are error-prone; mis-masking can disable critical crypto acceleration or behavior unexpectedly.

## `sources/security/openssl/doc/man3/OPENSSL_secure_malloc.pod`
- **Purpose:** Secure heap APIs for sensitive allocations.
- **Important symbols/config:** `CRYPTO_secure_malloc_init/done/initialized`, `OPENSSL_secure_malloc/free/clear_free`, array/calloc variants, `OPENSSL_secure_actual_size`, `CRYPTO_secure_used`.
- **Dependencies/integration:** Integrates with BIGNUM/private-key handling and normal allocators as fallback when uninitialized.
- **Risks/study notes:** Secure heap is globally lock-serialized (contention risk); size/minsize must be powers of two with constraints; cleanup can be slow and fails if allocations remain.

## `sources/security/openssl/doc/man3/OPENSSL_strcasecmp.pod`
- **Purpose:** Case-insensitive string compares with locale control behavior.
- **Important symbols/config:** `OPENSSL_strcasecmp`, `OPENSSL_strncasecmp`; added in 3.0.3.
- **Dependencies/integration:** Widely useful for ASCII-ish identifier matching in OpenSSL-facing apps.
- **Risks/study notes:** Locale handling differs by platform; these APIs reduce common locale bugs (e.g., Turkish-I cases) but still warrant tests in i18n-heavy apps.

## `sources/security/openssl/doc/man3/OSSL_ALGORITHM.pod`
- **Purpose:** Defines provider algorithm descriptor struct for fetch framework.
- **Important symbols/config:** `OSSL_ALGORITHM` fields: `algorithm_names`, `property_definition`, `implementation`, `algorithm_description`; array terminator is `algorithm_names == NULL`.
- **Dependencies/integration:** Core provider-to-libcrypto contract for `EVP_*_fetch` resolution and property-based selection.
- **Risks/study notes:** Name/OID alias coverage is crucial for compatibility; poor aliasing can break fetches across legacy and provider-aware callers.

## `sources/security/openssl/doc/man3/OSSL_CALLBACK.pod`
- **Purpose:** Core callback type definitions for provider/application interaction.
- **Important symbols/config:** `OSSL_CALLBACK`, `OSSL_PASSPHRASE_CALLBACK`, `OSSL_PARAM`-based argument passing.
- **Dependencies/integration:** Used in provider dispatch and passphrase prompting pathways.
- **Risks/study notes:** Opaque `arg` ownership/lifetime must be respected; callbacks must return strict `1/0` success semantics.

## `sources/security/openssl/doc/man3/OSSL_CMP_ATAV_set0.pod`
- **Purpose:** CMP helper APIs for `AttributeTypeAndValue` and key-spec stacks.
- **Important symbols/config:** `OSSL_CMP_ATAV_create/set0/get0_*`, typed builders (`new_algId`, `new_rsaKeyLen`), `OSSL_CMP_ATAV_push1`.
- **Dependencies/integration:** Used in CMP/CRMF certificate request template key specification flows.
- **Risks/study notes:** `set0` transfers ownership; getters expose internal pointers; rsaKeyLen parsing has distinct negative error codes.

## `sources/security/openssl/doc/man3/OSSL_CMP_CTX_new.pod`
- **Purpose:** Master CMP client context API for transport, auth, template, options, callbacks, and results.
- **Important symbols/config:** Large option set (`OSSL_CMP_OPT_*`), server/proxy/TLS callbacks, trust/pinning, secret/ref values, template population, polling/transaction state accessors.
- **Dependencies/integration:** Central integration object for all CMP transactions (`exec_*`, HTTP transfer, message validation, cert confirmation).
- **Risks/study notes:** Many security-impact toggles (`UNPROTECTED_*`, `PERMIT_TA_IN_EXTRACERTS_FOR_IR`) can intentionally violate strict RFC behavior; ownership differs across `set0` vs `set1`; reinit clears transaction artifacts but retains config.

## `sources/security/openssl/doc/man3/OSSL_CMP_HDR_get0_transactionID.pod`
- **Purpose:** Read-only accessors for CMP header transaction/nonce/generalInfo fields.
- **Important symbols/config:** `OSSL_CMP_HDR_get0_transactionID`, `OSSL_CMP_HDR_get0_recipNonce`, `OSSL_CMP_HDR_get0_geninfo_ITAVs`.
- **Dependencies/integration:** Utility for CMP diagnostics, replay/nonce checks, and message inspection.
- **Risks/study notes:** Returned pointers are internal; caller must not free and must handle absent fields (`NULL`).

## `sources/security/openssl/doc/man3/OSSL_CMP_ITAV_new_caCerts.pod`
- **Purpose:** CMP utility constructors/parsers for specific genm/genp ITAV payloads.
- **Important symbols/config:** `new/get0` for `caCerts`, `rootCaCert`, `rootCaKeyUpdate`, CRL status/list, CRLs, and `certReqTemplate`.
- **Dependencies/integration:** Implements typed wrappers around CMP `InfoTypeAndValue` for capability/certificate/CRL/template exchanges.
- **Risks/study notes:** Type mismatch is an explicit error path; many getters return internal pointers; root key update and template data must be validated by caller policy.

## `sources/security/openssl/doc/man3/OSSL_CMP_ITAV_set0.pod`
- **Purpose:** Generic CMP ITAV create/set/get/push helpers plus certProfile helpers.
- **Important symbols/config:** `OSSL_CMP_ITAV_create/set0/get0_*`, `OSSL_CMP_ITAV_push0_stack_item`, `OSSL_CMP_ITAV_new0_certProfile/get0_certProfile`.
- **Dependencies/integration:** Base building block for CMP `generalInfo` and `genm/genp` payload composition.
- **Risks/study notes:** `set0` consumes pointers; certProfile accessor requires matching ITAV type; OID correctness is caller responsibility.

## `sources/security/openssl/doc/man3/OSSL_CMP_MSG_get0_header.pod`
- **Purpose:** CMP message inspection/update and DER I/O utilities.
- **Important symbols/config:** `get0_header`, `get_bodytype`, `get0_certreq_publickey`, `update_transactionID`, `update_recipNonce`, `OSSL_CMP_CTX_setup_CRM`, `*_CMP_MSG_{read,write}`, `d2i/i2d`.
- **Dependencies/integration:** Connects CMP context defaults to CRMF request materialization and wire serialization.
- **Risks/study notes:** Updating header fields may trigger re-protection; request-template fallback order (subject/key/exts) is nuanced and affects enrollment semantics.

## `sources/security/openssl/doc/man3/OSSL_CMP_MSG_http_perform.pod`
- **Purpose:** Default client-side HTTP(S) transport for one CMP request/response pair.
- **Important symbols/config:** `OSSL_CMP_MSG_http_perform`, optional BIO-pair reuse via transfer callback arg, proxy/no_proxy handling, timeout option integration.
- **Dependencies/integration:** Uses CMP context network settings and HTTP callbacks; aligns with RFC 9811 transport profile.
- **Risks/study notes:** HTTPS proxying needs explicit callback support; incorrect context transport args can silently alter routing/path behavior.

## `sources/security/openssl/doc/man3/OSSL_CMP_SRV_CTX_new.pod`
- **Purpose:** Generic CMP server framework with callback-driven request processing.
- **Important symbols/config:** `OSSL_CMP_SRV_CTX_new/free/init/init_trans`, `OSSL_CMP_SRV_process_request`, callback typedefs for certreq/RR/GENM/errors/certConf/polling, server policy toggles.
- **Dependencies/integration:** Server-side complement of client CMP APIs; can be wired as local transfer backend via `OSSL_CMP_CTX_server_perform`.
- **Risks/study notes:** Unsupported callback types imply unsupported message classes; policy toggles for unprotected traffic and RA-verified PoP have direct security implications.

## `sources/security/openssl/doc/man3/OSSL_CMP_STATUSINFO_new.pod`
- **Purpose:** Build and format CMP `PKIStatusInfo`.
- **Important symbols/config:** `OSSL_CMP_STATUSINFO_new`, `OSSL_CMP_snprint_PKIStatusInfo`, `OSSL_CMP_CTX_snprint_PKIStatus`.
- **Dependencies/integration:** Used for status propagation and diagnostics across CMP transactions.
- **Risks/study notes:** `fail_info` is bitmask-driven; callers must map bits correctly when interpreting multi-cause failures.

## `sources/security/openssl/doc/man3/OSSL_CMP_exec_certreq.pod`
- **Purpose:** High-level CMP client transaction APIs (IR/CR/P10CR/KUR/RR/GENM + specialized GENM helpers).
- **Important symbols/config:** `OSSL_CMP_exec_certreq`, convenience macros, `OSSL_CMP_try_certreq` polling control, `OSSL_CMP_get1_*` helpers (CA certs, root key update, CRL update, certReqTemplate).
- **Dependencies/integration:** Sits atop `OSSL_CMP_CTX` configuration and HTTP/transfer backend; integrates with CRMF and ITAV helpers.
- **Risks/study notes:** Polling workflow requires stateful retry discipline; root trust update helpers need strong server authentication and post-validation authorization checks.

## `sources/security/openssl/doc/man3/OSSL_CMP_log_open.pod`
- **Purpose:** CMP-specific logging/error-print facility and callback contract.
- **Important symbols/config:** `OSSL_CMP_log_open/close`, severity constants, `OSSL_CMP_log_cb_t`, `OSSL_CMP_print_to_bio`, `OSSL_CMP_print_errors_cb`.
- **Dependencies/integration:** Hooks into CMP context logging and OpenSSL error queue output.
- **Risks/study notes:** If neither global nor context callback is configured, logs may be dropped; callback failures should be handled to avoid losing diagnostics.

## `sources/security/openssl/doc/man3/OSSL_CMP_validate_msg.pod`
- **Purpose:** Verifies CMP message protection and supporting certificate path validation.
- **Important symbols/config:** `OSSL_CMP_validate_msg`, `OSSL_CMP_validate_cert_path`; supports signature-based and PBM-protected messages.
- **Dependencies/integration:** Uses CMP context trust store, pinned server cert, untrusted cache/extraCerts, optional TOFU-like 3GPP behavior.
- **Risks/study notes:** `PERMIT_TA_IN_EXTRACERTS_FOR_IR` weakens trust model by accepting unauthenticated anchors; sender DN/KID matching and cert validity filters are critical.

## `sources/security/openssl/doc/man3/OSSL_CORE_MAKE_FUNC.pod`
- **Purpose:** Marks specific macros as OpenSSL-reserved internal symbols.
- **Important symbols/config:** `OSSL_CORE_MAKE_FUNC`, `SSL_OP_BIT`, `EXT_UTF8STRING`.
- **Dependencies/integration:** Internal header mechanics (`core_dispatch` and others).
- **Risks/study notes:** Applications should not depend on or redefine these macros; forward-compatibility risk is high.

## `sources/security/openssl/doc/man3/OSSL_CRMF_MSG_get0_tmpl.pod`
- **Purpose:** Read-side CRMF APIs for certificate template fields, encrypted key/value handling, and central-keygen detection.
- **Important symbols/config:** `OSSL_CRMF_MSG_get0_tmpl`, `CERTTEMPLATE_get0_*`, `CERTID_get0_*`, `ENCRYPTEDKEY/ENCRYPTEDVALUE` decrypt helpers, `OSSL_CRMF_MSG_centralkeygen_requested`.
- **Dependencies/integration:** Bridges CRMF request parsing with CMP workflows, CMS enveloped-data handling, and key/cert recovery logic.
- **Risks/study notes:** Decryption paths vary by key packaging type and trust inputs; central keygen detection enforces consistency with PoP semantics.

## `sources/security/openssl/doc/man3/OSSL_CRMF_MSG_set0_validity.pod`
- **Purpose:** Write-side CRMF APIs for filling request templates, extensions, and Proof-of-Possession.
- **Important symbols/config:** `set0_validity`, `set_certReqId`, `CERTTEMPLATE_fill`, `set0/push0_extensions`, `create_popo`, `MSGS_verify_popo`.
- **Dependencies/integration:** Produces CRMF structures embedded into CMP cert request transactions.
- **Risks/study notes:** `set0` ownership transfer rules apply; PoP method support is partial (key agreement/challenge-response not yet supported), so interoperability depends on selected method.

## `sources/security/openssl/doc/man3/OSSL_CRMF_MSG_set1_regCtrl_regToken.pod`
- **Purpose:** Get/set CRMF registration controls (`regToken`, `authenticator`, publication info, protocolEncrKey, oldCertID).
- **Important symbols/config:** `OSSL_CRMF_MSG_get0/set1_regCtrl_*`, publication constants (`PUB_METHOD_*`, `PUB_ACTION_*`), `OSSL_CRMF_CERTID_gen`.
- **Dependencies/integration:** Used when constructing richer CRMF requests for CA/RA policy interaction.
- **Risks/study notes:** Multiple controls must match RFC expectations; some related controls (archive options) are explicitly unimplemented.

## `sources/security/openssl/doc/man3/OSSL_CRMF_MSG_set1_regInfo_certReq.pod`
- **Purpose:** Get/set CRMF registration info (`utf8Pairs`, `certReq`).
- **Important symbols/config:** `OSSL_CRMF_MSG_get0/set1_regInfo_utf8Pairs`, `OSSL_CRMF_MSG_get0/set1_regInfo_certReq`.
- **Dependencies/integration:** Supplements CRMF request metadata in CMP enrollment flows.
- **Risks/study notes:** Repeated `set1` calls append multiple instances; this is valid for `utf8Pairs` but RFC semantics are stricter for `certReq`.

