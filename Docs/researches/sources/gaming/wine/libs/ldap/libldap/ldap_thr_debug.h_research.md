# Research: sources/gaming/wine/libs/ldap/libldap/ldap_thr_debug.h

Source group: `group-020164-4c9c707d3539`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/ldap/libldap/ldap-tls.h`
- Purpose: Internal TLS backend interface contract for libldap (`tls_impl` vtable).
- Key symbols/config: `struct tls_impl`, function typedefs `TI_*` for init/context/session ops, `Sockbuf_IO *ti_sbio`, global `ldap_int_tls_impl`.
- Dependencies: `LDAP`, `Sockbuf`, `Sockbuf_IO`, `struct ldapoptions`, `struct ldaptls`, `struct berval`.
- Integration role: Decouples core LDAP logic from concrete TLS provider (OpenSSL/GnuTLS/etc.) via one pluggable dispatch table.
- Risks: Interface drift between implementations and this header can break TLS at runtime; many operations are optional-by-convention but not enforced by types.
- Study notes: Read this first before tracing TLS handshake (`ldap_int_tls_start`) to understand expected backend capabilities.

## `sources/gaming/wine/libs/ldap/libldap/ldap_thr_debug.h`
- Purpose: Preprocessor remapping layer enabling thread-debug wrappers around `ldap_pvt_thread_*`.
- Key symbols/config: `LDAP_THREAD_DEBUG`, `LDAP_THREAD_IMPLEMENTATION`, `LDAP_THREAD_RDWR_IMPLEMENTATION`, `LDAP_THREAD_POOL_IMPLEMENTATION`, `LDAP_THREAD_DEBUG_WRAP`.
- Dependencies: Must include `ldap_pvt_thread.h` first; used by `thr_debug.c`, `thread.c`, `tpool.c`, thread backend files.
- Integration role: Renames implementation symbols to `ldap_int_thread_*`, lets debug wrappers intercept calls, then restores names in debug implementation unit.
- Risks: Macro-order sensitivity; wrong include/macro ordering can silently remap wrong symbols or break type compatibility.
- Study notes: Treat as compile-time wiring, not runtime logic; verify which `LDAP_THREAD_*` macros are set in each translation unit.

## `sources/gaming/wine/libs/ldap/libldap/ldif.c`
- Purpose: LDIF parsing, serialization, file/memory I/O, and record reading utilities.
- Key symbols/config: `ldif_parse_line2`, `ldif_getline`, `ldif_sput_wrap`, `ldif_put_wrap`, `ldif_read_record`, `must_b64_encode` registry, `LDIF_MAXLINE`.
- Dependencies: `ldap-int.h`, `ldif.h`, BER memory/string helpers, base64 decode (`ldap_int_decode_b64_inplace`), URL fetch/open helpers.
- Integration role: Core formatting/parsing path for import/export tools and any code generating/consuming LDIF text.
- Risks: Static global `must_b64_encode` is process-global (thread-safety/lifecycle concerns); include recursion/error handling in `ldif_read_record`; continuation-marker in-place mutation assumptions.
- Study notes: Pay attention to ownership rules (`freeval`, duplicated buffers) and when values are returned in-place vs allocated.

## `sources/gaming/wine/libs/ldap/libldap/modify.c`
- Purpose: Builds and sends LDAP Modify requests (async and sync APIs).
- Key symbols/config: `ldap_build_modify_req`, `ldap_modify_ext`, `ldap_modify_ext_s`, legacy wrappers `ldap_modify`, `ldap_modify_s`.
- Dependencies: BER encoding (`ber_printf`), controls (`ldap_int_put_controls`, `ldap_int_client_controls`), send path (`ldap_send_initial_request`), result path (`ldap_result`).
- Integration role: Front-door client API for RFC4511 modify operations; feeds request pipeline in `request.c`.
- Risks: BER encode failure paths are correct but callers must validate `LDAPMod` content; sync path blocks indefinitely if no timeout set.
- Study notes: Compare `LDAP_MOD_BVALUES` vs string values branch for exact wire encoding.

## `sources/gaming/wine/libs/ldap/libldap/modrdn.c`
- Purpose: Rename/ModifyDN request construction and APIs (async/sync + legacy variants).
- Key symbols/config: `ldap_build_moddn_req`, `ldap_rename`, `ldap_rename_s`, `ldap_modrdn*` compatibility wrappers.
- Dependencies: BER encode, controls, `ldap_send_initial_request`, `ldap_result`, version check for `newSuperior` (`LDAP_VERSION3+`).
- Integration role: Implements RFC modifyDN wire op and legacy API compatibility layer.
- Risks: `newSuperior` on v2 correctly rejected; multiple wrappers increase API surface for inconsistent caller usage.
- Study notes: Track distinction between return-style APIs (`msgid` vs LDAP status code).

## `sources/gaming/wine/libs/ldap/libldap/open.c`
- Purpose: Session creation/init and connection bootstrap (including fd-attached sessions).
- Key symbols/config: `ldap_create`, `ldap_init`, `ldap_initialize`, `ldap_init_fd`, `ldap_open_defconn`, `ldap_int_open_connection`, `ldap_int_check_async_open`.
- Dependencies: Global/session options, URL parsing, socket/sockbuf layers, TLS start (`ldap_int_tls_start`), mutexes.
- Integration role: Entry point that assembles `LDAP` handle state and default connection used by request/result pipeline.
- Risks: Complex memory ownership in option copying (esp. TLS pin buffer aliasing); async connect state transitions are subtle.
- Study notes: Understand `ld->ld_options` cloning and mutex init order before modifying initialization behavior.

## `sources/gaming/wine/libs/ldap/libldap/options.c`
- Purpose: Central getter/setter for global and per-session LDAP options.
- Key symbols/config: `ldap_get_option`, `ldap_set_option`; many `LDAP_OPT_*`; feature table `features[]`; private option IDs for callbacks.
- Dependencies: global options (`LDAP_INT_GLOBAL_OPT()`), option mutex, URL parsers, controls duplication/free, TLS/SASL option fallthrough handlers.
- Integration role: Configuration control plane affecting connect behavior, timeouts, referrals, controls, keepalive, debug, callbacks.
- Risks: API mixes ownership conventions (caller-freed duplicated values); mutable global defaults can surprise session semantics.
- Study notes: Map each option to storage location (`ldo_*` vs `ld` fields) and ownership transfer behavior.

## `sources/gaming/wine/libs/ldap/libldap/os-ip.c`
- Purpose: Platform socket/connect/poll/select abstraction for TCP/UDP LDAP transport.
- Key symbols/config: `ldap_connect_to_host`, `ldap_int_poll`, `ldap_pvt_connect`, keepalive prep (`ldap_int_prepare_socket`), source-IP validation, selectinfo helpers.
- Dependencies: system socket APIs (`getaddrinfo`, `poll`/`select`, `setsockopt`), LDAP options (timeouts, keepalive, source IP), sockbuf callbacks.
- Integration role: Low-level transport engine used by `open.c` and request handling; also multiplexing readiness tracking.
- Risks: Many compile-time branches (`HAVE_POLL`, IPv6, Winsock) can diverge behavior; async/nonblocking transitions are error-prone.
- Study notes: Trace one connect attempt end-to-end (resolve -> socket -> bind source -> connect -> poll) for debugging network issues.

## `sources/gaming/wine/libs/ldap/libldap/pagectrl.c`
- Purpose: RFC2696 paged-results control encode/decode helpers.
- Key symbols/config: `ldap_create_page_control_value`, `ldap_create_page_control`, `ldap_parse_pageresponse_control`, `ldap_parse_page_control`.
- Dependencies: BER encode/decode, control creation/find helpers, `LDAP_CONTROL_PAGEDRESULTS`.
- Integration role: Convenience API layer for clients doing paginated searches.
- Risks: Cookie allocation ownership must be handled by caller; strict parameter checks reject zero/invalid page sizes.
- Study notes: Wire format is tiny and explicit (`{ size, cookie }`), making this a good reference for writing custom control helpers.

## `sources/gaming/wine/libs/ldap/libldap/print.c`
- Purpose: Minimal LDAP logging shim with runtime log-level filtering.
- Key symbols/config: `ldap_log_check`, `ldap_log_printf`, global/session debug levels, `ber_pvt_log_print` sink.
- Dependencies: `ldap-int.h`, stdarg formatting.
- Integration role: Common formatted logging entrypoint for library internals.
- Risks: Fixed 1KB stack buffer truncates long logs; log-level source differs for NULL `ld` vs session-bound logs.
- Study notes: Useful breakpoint spot when tracing debug output suppression.

## `sources/gaming/wine/libs/ldap/libldap/references.c`
- Purpose: Search-reference traversal and parsing helpers.
- Key symbols/config: `ldap_first_reference`, `ldap_next_reference`, `ldap_count_references`, `ldap_parse_reference`.
- Dependencies: LDAPMessage chains, BER scanning, control parser (`ldap_pvt_get_controls`).
- Integration role: Consumer-side helper layer for `LDAP_RES_SEARCH_REFERENCE` handling.
- Risks: Caller ownership of referrals/controls and `freeit` behavior can cause leaks/double-frees if misused.
- Study notes: `ldap_parse_reference` uses a copied `BerElement`; inspect this pattern for safe non-destructive parsing elsewhere.

## `sources/gaming/wine/libs/ldap/libldap/request.c`
- Purpose: Outbound request lifecycle: queueing, sending, connection reuse/new connection, referral chase request re-encoding.
- Key symbols/config: `ldap_send_initial_request`, `ldap_send_server_request`, `ldap_new_connection`, `ldap_free_connection`, `ldap_chase_v3referrals`, `re_encode_request`, request AVL helpers.
- Dependencies: connection layer (`open.c`/`os-ip.c`), result processing, BER encode/decode, mutexes (`conn/req/res`), TLS/SASL bind flows.
- Integration role: Core engine that transforms API calls into tracked wire requests and manages multi-connection referral trees.
- Risks: High concurrency complexity (lock order, refcounts, async writes); referral loops/queues and parent-child request accounting are fragile areas.
- Study notes: Build a lock/refcount map before changing code; this file is central to correctness under load/referrals.

## `sources/gaming/wine/libs/ldap/libldap/result.c`
- Purpose: Inbound response loop: wait/select, read BER messages, match requests, chain search results, process referrals/errors.
- Key symbols/config: `ldap_result`, `wait4msg`, `try_read1msg`, `chkResponseList`, `build_result_ber`, abandoned tracking.
- Dependencies: request tracking APIs, connection/read readiness APIs, BER decode, referral chasing (`ldap_chase_*`), mutexes.
- Integration role: Main receive-side state machine that resolves async operations and feeds sync wrappers.
- Risks: Very stateful and lock-heavy; subtle behavior around timeouts, unsolicited messages, partial writes, and referral completion merging.
- Study notes: Follow control flow for one search with referrals to understand `lr_status`, `lr_outrefcnt`, and response queue behavior.

## `sources/gaming/wine/libs/ldap/libldap/sasl.c`
- Purpose: SASL/simple bind request APIs plus generic sockbuf SASL security layer for message wrap/unwrap.
- Key symbols/config: `ldap_build_bind_req`, `ldap_sasl_bind(_s)`, `ldap_parse_sasl_bind_result`, `ldap_sasl_interactive_bind(_s)`, `ldap_pvt_sockbuf_io_sasl_generic`.
- Dependencies: BER encode/decode, result APIs, optional Cyrus SASL integration, sockbuf I/O chaining.
- Integration role: Authentication path and post-bind security framing for LDAP transport.
- Risks: Multi-step SASL flows require careful state handling; generic I/O layer buffering/partial writes can deadlock if misused.
- Study notes: Separate “LDAP bind protocol” logic from “SASL security layer I/O” logic when debugging.

## `sources/gaming/wine/libs/ldap/libldap/sasl_w.c`
- Purpose: Wine/Windows SSPI-based client-side SASL replacement (instead of Cyrus SASL), mainly `GSS-SPNEGO`.
- Key symbols/config: `struct connection`, `sasl_client_new/start/step`, `sasl_encode/decode`, SSPI calls (`AcquireCredentialsHandle`, `InitializeSecurityContext`, `EncryptMessage`, `DecryptMessage`).
- Dependencies: Win32/SSPI headers (`sspi.h`, `rpc.h`, `winsock.h`), `sasl.h`.
- Integration role: Platform-specific SASL backend enabling LDAP auth/security on Windows builds in Wine.
- Risks: Limited mechanism exposure (`GSS-SPNEGO` only), sparse error strings, strict callback expectations, security-context resource lifecycle sensitivity.
- Study notes: Verify packet framing assumptions (`uint32 len` prefix + token/data order differs for Kerberos vs others) when interoperability issues arise.

