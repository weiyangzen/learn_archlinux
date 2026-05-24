# Research: sources/security/openssl/crypto/store/store_register.c

Source group: `group-026931-43c6fb26f828`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/store/build.info`
- Purpose: Build recipe for the `crypto/store` part of `libcrypto`.
- Important symbols/configuration: `LIBS=../../libcrypto`; always includes `store_err.c`, `store_lib.c`, `store_result.c`, `store_strings.c`, `store_meth.c`.
- Important symbols/configuration: Conditionally includes `store_init.c` and `store_register.c` only when `deprecated-3.0` is **not** disabled.
- Dependencies: OpenSSL unified build system and feature-flag logic (`IF[{- !$disabled{'deprecated-3.0'} -}]`).
- Integration role: Controls whether legacy loader registration/cleanup code is compiled into this module.
- Risks: Build-time feature mismatch can silently remove legacy paths and change runtime behavior.
- Study notes: Treat this file as the switchboard for “provider-only vs hybrid (legacy+provider)” store behavior.

## `sources/security/openssl/crypto/store/store_err.c`
- Purpose: Registers STORE-specific reason strings for OpenSSL’s error subsystem.
- Important symbols/configuration: `OSSL_STORE_str_reasons[]`; `ossl_err_load_OSSL_STORE_strings()`.
- Dependencies: `<openssl/err.h>`, `<openssl/storeerr.h>`, generated internal reason-code header.
- Integration role: Makes STORE errors human-readable across all store code paths.
- Risks: Generated file (`mkerr.pl`) should not be hand-edited; reason-code drift if regeneration is skipped after enum changes.
- Study notes: Useful for mapping raised errors in `store_lib.c`, `store_meth.c`, `store_result.c` to textual diagnostics.

## `sources/security/openssl/crypto/store/store_init.c`
- Purpose: Internal cleanup entrypoint for STORE subsystem.
- Important symbols/configuration: `ossl_store_cleanup_int()` calls `ossl_store_destroy_loaders_int()`.
- Dependencies: `crypto/store.h`, `store_local.h`.
- Integration role: Ties STORE loader registry teardown into broader libcrypto cleanup.
- Risks: Minimal logic, but correctness depends on registry lifecycle and call ordering elsewhere.
- Study notes: Pair with `store_register.c` teardown details for legacy loader lifetime analysis.

## `sources/security/openssl/crypto/store/store_lib.c`
- Purpose: Main STORE API implementation (`open/load/find/delete/attach`, info/search object APIs, context lifecycle).
- Important symbols/configuration: `OSSL_STORE_open_ex`, `OSSL_STORE_load`, `OSSL_STORE_find`, `OSSL_STORE_expect`, `OSSL_STORE_close`, `OSSL_STORE_attach`, `OSSL_STORE_delete`.
- Important symbols/configuration: Hybrid dispatch between legacy loaders (`ossl_store_get0_loader_int`) and provider loaders (`OSSL_STORE_LOADER_fetch`); conditional deprecated blocks (`OPENSSL_NO_DEPRECATED_3_0`).
- Dependencies: provider/core params APIs, passphrase helpers, BIO bridge, `store_local.h`, error stack mark/pop patterns.
- Integration role: Central orchestrator from user-facing STORE calls to loader methods and result conversion callback (`ossl_store_handle_load_result` in `store_result.c`).
- Risks: Complex fallback/error-mark logic can hide root errors; scheme parsing uses fixed `char[256]`; behavior differs significantly with/without deprecated support; passphrase caching/clearing correctness is security-sensitive.
- Study notes: Read in flow order: `open_ex` -> `load` -> `close`, then `find/expect/supports_search`; track `ctx->fetched_loader` as the key branch selector.

## `sources/security/openssl/crypto/store/store_local.h`
- Purpose: Internal STORE data model and private interfaces.
- Important symbols/configuration: definitions for `ossl_store_info_st`, `ossl_store_search_st`, `ossl_store_loader_st`, `ossl_store_ctx_st`.
- Important symbols/configuration: legacy loader function pointers are conditionally present; provider function pointers (`p_open`, `p_load`, `p_set_ctx_params`, etc.) always modeled.
- Dependencies: EVP/X509/SKEY types, refcount/thread-once primitives, passphrase internals, LHASH/stack macros.
- Integration role: Shared contract across `store_lib.c`, `store_meth.c`, `store_register.c`, `store_result.c`.
- Risks: ABI/ownership mistakes here propagate widely; mixed legacy/provider fields increase misuse risk.
- Study notes: Use this header as the canonical ownership/reference map when auditing frees and up_refs.

## `sources/security/openssl/crypto/store/store_meth.c`
- Purpose: Provider-side STORE loader method construction, fetch, caching, and enumeration.
- Important symbols/configuration: `OSSL_STORE_LOADER_fetch`, `inner_loader_fetch`, `construct_loader`, `loader_from_algorithm`, cache flush/remove helpers.
- Important symbols/configuration: validates required provider dispatch set (`open|attach`, `load`, `eof`, `close`; `set_ctx_params` optional).
- Dependencies: method store, namemap, provider/property internals, refcounting.
- Integration role: Supplies provider-backed loader implementations consumed by `store_lib.c`.
- Risks: Subtle cache/construct error-state handling (`unsupported` vs `fetch failed`) affects diagnostics; provider lifetime coupling requires strict refcount discipline.
- Study notes: Focus on method-store callbacks (`get/put/construct/destruct`) to understand resolution and caching semantics.

## `sources/security/openssl/crypto/store/store_register.c`
- Purpose: Legacy loader registration subsystem (non-provider path).
- Important symbols/configuration: `OSSL_STORE_LOADER_new`, setter APIs, `OSSL_STORE_register_loader`, `ossl_store_get0_loader_int`, `OSSL_STORE_unregister_loader`.
- Important symbols/configuration: scheme syntax validation per RFC3986-like rule; required callbacks check (`open/load/eof/error/closefn`).
- Dependencies: thread lock + `CRYPTO_ONCE`, LHASH registry, error subsystem.
- Integration role: Legacy loader lookup backend used by `store_lib.c` and cleanup path in `store_init.c`.
- Risks: Global registry/lock lifecycle sensitivity; write-lock used for retrieve/delete operations (contention risk, though functionally valid).
- Study notes: Relevant only when deprecated legacy support is compiled in (`build.info` gate).

## `sources/security/openssl/crypto/store/store_result.c`
- Purpose: Converts provider `OSSL_PARAM` load results into `OSSL_STORE_INFO` objects.
- Important symbols/configuration: `ossl_store_handle_load_result`; helper pipeline `try_name`, `try_key`, `try_cert`, `try_crl`, `try_pkcs12`, `try_skey`.
- Important symbols/configuration: supports key-by-reference and key-by-value decoding; includes PKCS#12 unpacking into multiple cached `OSSL_STORE_INFO` items.
- Dependencies: decoder/keymgmt/provider APIs, X509/CRL/PKCS12 parsing, passphrase callbacks, `store_local.h`.
- Integration role: Critical bridge from provider object abstraction to concrete libcrypto objects returned by `OSSL_STORE_load`.
- Risks: High complexity and many fallbacks; hard/soft decoder error handling can be tricky; PKCS#12 passphrase and temporary buffer handling is security-critical.
- Study notes: Audit with object-type transitions in mind (`UNKNOWN` -> inferred type) and observe error mark/pop usage per try-step.

## `sources/security/openssl/crypto/store/store_strings.c`
- Purpose: Maps `OSSL_STORE_INFO_*` numeric types to human-readable strings.
- Important symbols/configuration: `type_strings[]`; `OSSL_STORE_INFO_type_string(int type)`.
- Dependencies: `<openssl/store.h>`, `OSSL_NELEM`.
- Integration role: Used for traces/logging (for example in load-path debug output).
- Risks: Needs synchronization with `OSSL_STORE_INFO_*` enum ordering and count.
- Study notes: Small but useful when interpreting trace output from `store_lib.c`.

