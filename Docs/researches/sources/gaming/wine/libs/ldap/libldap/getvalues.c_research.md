# Research: sources/gaming/wine/libs/ldap/libldap/getvalues.c

Source group: `group-020163-1565948a1c99`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/ldap/libldap/abandon.c`
- Purpose: Implements LDAP Abandon/discard behavior, including recursive child-request handling and local abandoned-message tracking.
- Important symbols/configuration: `ldap_abandon_ext`, `ldap_abandon`, `ldap_pvt_discard`, core `do_abandon`; abandoned-ID array helpers `ldap_int_bisect_find/insert/delete`; mutexes `ld_req_mutex`, `ld_conn_mutex`, `ld_abandon_mutex`.
- Dependencies: Request tree (`LDAPRequest`), BER encoding (`ber_printf`, `ber_flush2`), control encoding (`ldap_int_put_controls`), request/connection lifecycle (`ldap_free_request`, `ldap_free_connection`).
- Integration role: Central cancellation path for all async operations; updates response/request state and optionally sends RFC4511 Abandon on-wire.
- Risks: Complex lock choreography (unlock/relock across subsystems), recursive child traversal, and mixed “discard locally vs send abandon” behavior can cause subtle race/state bugs.
- Study notes: Track `origid` vs `lr_msgid` semantics and when `lr_abandoned` is set vs request freed; this affects referral/child request cleanup correctness.

### `sources/gaming/wine/libs/ldap/libldap/add.c`
- Purpose: Builds and dispatches LDAP Add requests (async and sync APIs).
- Important symbols/configuration: `ldap_build_add_req`, `ldap_add_ext`, `ldap_add_ext_s`, legacy wrappers `ldap_add`, `ldap_add_s`; supports string and binary values via `LDAP_MOD_BVALUES`.
- Dependencies: BER writer, control writer (`ldap_int_put_controls`), client-control validator (`ldap_int_client_controls`), request sender (`ldap_send_initial_request`), result wait/parsing.
- Integration role: Standard write operation entry-point for creating directory entries.
- Risks: Strict parameter assumptions (NULL `mod_values`/`mod_bvalues`), partial BER build failures rely on consistent error propagation.
- Study notes: Message assembly pattern here is reused by compare/delete/extended modules.

### `sources/gaming/wine/libs/ldap/libldap/avl.c`
- Purpose: Generic AVL tree implementation used by libldap internals.
- Important symbols/configuration: `ldap_avl_insert/delete/find/find2/find_lin`, traversal APIs (`ldap_avl_apply`, `ldap_avl_prefixapply`), memory free helpers, duplicate policies (`ldap_avl_dup_error/ok`).
- Dependencies: `ldap_avl.h` node layout (`avl_link`, `avl_bf`), OpenLDAP allocator wrappers (`ber_memalloc/realloc/free`).
- Integration role: Core ordered container for request/lookup structures (e.g., request trees elsewhere).
- Risks: Legacy non-reentrant iterator interface (`ldap_avl_getfirst/getnext`) uses global static buffers; unsafe for concurrent traversals.
- Study notes: Deletion path is iterative with parent stacks and rotation cases; worth tracing with diagrams for maintenance work.

### `sources/gaming/wine/libs/ldap/libldap/bind.c`
- Purpose: Dispatches legacy bind API calls to simple bind; rejects unsupported authmethod usage here.
- Important symbols/configuration: `ldap_bind`, `ldap_bind_s`; `LDAP_AUTH_SIMPLE` supported, `LDAP_AUTH_SASL` redirected to SASL-specific APIs.
- Dependencies: Simple bind functions (`ldap_simple_bind*`) defined elsewhere; error state `ld_errno`.
- Integration role: Compatibility shim preserving classic C API behavior.
- Risks: Callers may incorrectly expect SASL through `ldap_bind`; gets `LDAP_AUTH_UNKNOWN`.
- Study notes: Minimal file; real SASL logic is in `cyrus.c` + `sasl.c`.

### `sources/gaming/wine/libs/ldap/libldap/charray.c`
- Purpose: Utilities for NULL-terminated `char **` arrays (add, merge, dup, free, split/join, membership).
- Important symbols/configuration: `ldap_charray_add/merge/free/inlist/dup`, `ldap_str2charray`, `ldap_charray2str`; UTF-8-aware tokenization functions used.
- Dependencies: LDAP allocators, UTF-8 helpers (`ldap_utf8_strtok`, `ldap_utf8_strpbrk`).
- Integration role: Shared plumbing for config/options parsing and list handling across library.
- Risks: Caller ownership discipline is important after partial allocation failures; APIs return mixed status codes (`-1`, `1`, `0`) in some paths.
- Study notes: `ldap_charray2str` returns `NULL` for empty input, not empty string.

### `sources/gaming/wine/libs/ldap/libldap/compare.c`
- Purpose: Builds/sends LDAP Compare requests and sync wrappers.
- Important symbols/configuration: `ldap_build_compare_req`, `ldap_compare_ext/_s`, legacy `ldap_compare/_s`.
- Dependencies: BER encoder, control plumbing, initial request sender, result parser.
- Integration role: Read-like operation that checks attribute equality server-side.
- Risks: Legacy wrappers assert non-NULL value but still compute length with NULL check pattern; behavior depends on asserts being enabled.
- Study notes: Same request lifecycle pattern as add/delete.

### `sources/gaming/wine/libs/ldap/libldap/controls.c`
- Purpose: Encodes/decodes LDAPv3 controls and manages control object memory/copy/search.
- Important symbols/configuration: `ldap_pvt_put_control`, `ldap_int_put_controls`, `ldap_pvt_get_controls`, `ldap_control_create`, `ldap_controls_dup/free`, `ldap_int_client_controls`.
- Dependencies: BER parse/format functions, LDAP version checks, allocator utilities.
- Integration role: Shared control layer used by nearly every operation builder/parser.
- Risks: Version-dependent behavior (LDAPv2 ignores non-critical controls, rejects critical ones); decode path has careful incremental allocation logic.
- Study notes: `ldap_int_client_controls` currently rejects all critical client controls (library limitation).

### `sources/gaming/wine/libs/ldap/libldap/cyrus.c`
- Purpose: Cyrus SASL integration: init, bind conversation loop, socket security-layer install/remove, SASL option handling, secprops parsing.
- Important symbols/configuration: `ldap_int_sasl_init`, `ldap_int_sasl_bind`, `ldap_int_sasl_open/close`, `ldap_pvt_sasl_install/remove`, `ldap_pvt_sasl_secprops`, channel-binding helpers.
- Dependencies: `libsasl` APIs, TLS hooks (`ldap_pvt_tls_*`), socket buffer SASL generic ops, libldap connection/request flow.
- Integration role: Implements full SASL auth state machine and optional per-connection integrity/confidentiality layer.
- Risks: High complexity and many compile-time branches (`SASL_VERSION_MAJOR`, TLS, channel binding, platform); errors here can break auth or transport security.
- Study notes: Distinguish `lconn_sasl_authctx` (auth negotiation) vs `lconn_sasl_sockctx` (installed data layer).

### `sources/gaming/wine/libs/ldap/libldap/delete.c`
- Purpose: Builds/sends LDAP Delete requests (async/sync + legacy wrappers).
- Important symbols/configuration: `ldap_build_delete_req`, `ldap_delete_ext/_s`, `ldap_delete/_s`.
- Dependencies: BER, controls, client-control check, send + result handling.
- Integration role: Basic directory entry deletion operation.
- Risks: Similar to add/compare—mostly parameter validation and error propagation consistency.
- Study notes: Straightforward template for operation modules.

### `sources/gaming/wine/libs/ldap/libldap/error.c`
- Purpose: Error string mapping, legacy `ldap_perror`, and result parsing helpers.
- Important symbols/configuration: `ldap_err2string`, `ldap_result2error`, `ldap_parse_result`.
- Dependencies: BER decode, control decode (`ldap_pvt_get_controls`), message chain metadata.
- Integration role: Central conversion from protocol/API result codes to caller-facing diagnostics and extracted fields.
- Risks: `ldap_parse_result` must correctly distinguish terminal result messages from entry/reference/intermediate chains.
- Study notes: Clears and repopulates `ld_error`, `ld_matched`, `ld_referrals` under result mutex; important for thread expectations.

### `sources/gaming/wine/libs/ldap/libldap/extended.c`
- Purpose: Implements LDAPv3 Extended Operation request/response build/parse and intermediate response parsing.
- Important symbols/configuration: `ldap_build_extended_req`, `ldap_extended_operation/_s`, `ldap_parse_extended_result`, `ldap_parse_intermediate`.
- Dependencies: BER parsing, control handling, message send/wait, LDAPv3 checks.
- Integration role: Generic transport for extension OIDs (StartTLS-like and custom server extensions).
- Risks: Optional fields/referrals/tag variants require careful decode order; tolerant parsing includes legacy tag compatibility path.
- Study notes: Enforces LDAPv3 before use, unlike some legacy ops.

### `sources/gaming/wine/libs/ldap/libldap/fetch.c`
- Purpose: Fetches URL content for LDIF value loading (`file:` and optional network fetch backend).
- Important symbols/configuration: `ldif_open_url`, `ldif_fetch_url`; `HAVE_FETCH` conditional.
- Dependencies: URL unescape helper, platform path separator conversion, stdio I/O.
- Integration role: Supports LDIF `:< URL` style value ingestion.
- Risks: Network fetch availability is build-dependent; file URL handling includes platform-specific path edge-cases.
- Study notes: Always null-terminates fetched buffer and returns explicit length (`vlenp`).

### `sources/gaming/wine/libs/ldap/libldap/filter.c`
- Purpose: Parses LDAP filter strings and BER-encodes them, including RFC4515 extensible and substring filters; also valuesReturnFilter control filter format.
- Important symbols/configuration: `ldap_pvt_put_filter`, `put_simple_filter`, `put_substring_filter`, `ldap_pvt_filter_value_unescape`, wildcard parser, descriptor/OID validators.
- Dependencies: BER writer, UTF-8 and lexical helpers, LDAP filter tag constants.
- Integration role: Core query-construction path for search/filter-bearing requests.
- Risks: Hand-rolled parser with many edge cases (escaping, parentheses balance, RFCv2/v3 compatibility); malformed input can fail late.
- Study notes: Unescape routine can emit embedded NUL bytes and returns decoded length; callers must use length-aware BER APIs.

### `sources/gaming/wine/libs/ldap/libldap/free.c`
- Purpose: Public-ish memory deallocation/allocation wrappers and `LDAPMod` list cleanup.
- Important symbols/configuration: `ldap_memfree/memalloc/memrealloc/...`, `ldap_mods_free`.
- Dependencies: LDAP allocator macros, berval vector free helpers.
- Integration role: ABI-stable memory management surface for callers and internal cleanup.
- Risks: `ldap_mods_free` behavior depends on `LDAP_MOD_BVALUES` and `freemods`; misuse can leak or double-free.
- Study notes: Keep ownership contract explicit when mixing caller-allocated and lib-allocated data.

### `sources/gaming/wine/libs/ldap/libldap/getattr.c`
- Purpose: Iterates/search-entry attributes and fetches attr+values directly from BER cursor.
- Important symbols/configuration: `ldap_first_attribute`, `ldap_next_attribute`, `ldap_get_attribute_ber`.
- Dependencies: BER cursor operations and remaining-bytes guard (`LBER_OPT_REMAINING_BYTES`).
- Integration role: Low-level attribute iteration API used by higher-level value retrieval.
- Risks: Returned pointers may reference BER-owned memory depending on scan mode; caller lifetime handling matters.
- Study notes: `ldap_get_attribute_ber` can avoid dup allocations (`M`/`m` BER scans) for performance.

### `sources/gaming/wine/libs/ldap/libldap/getdn.c`
- Purpose: Comprehensive DN/RDN parsing, normalization, conversion, formatting, explode/free helpers across LDAPv3/v2/DCE/UFN/AD canonical styles.
- Important symbols/configuration: `ldap_str2dn`, `ldap_bv2dn_x`, `ldap_str2rdn`, `ldap_dn2bv_x`, `ldap_dn_normalize`, `ldap_explode_dn/rdn`, many parser/renderer helpers and format flags/macros.
- Dependencies: Schema/OID parsing, UTF-8 macros, LDIF printable checks, allocator-x APIs with context.
- Integration role: Canonical DN handling backbone used by APIs needing parse/print or cross-format conversion.
- Risks: Very stateful parser with many compatibility branches and pedantic/non-pedantic modes; high bug surface for escaping/UTF-8 edge cases.
- Study notes: Separate “format mode” from “pretty/pedantic” flags when tracing behavior; this file encodes most DN policy choices.

### `sources/gaming/wine/libs/ldap/libldap/getentry.c`
- Purpose: Traverses result chains for search entries and extracts per-entry controls.
- Important symbols/configuration: `ldap_first_entry`, `ldap_next_entry`, `ldap_count_entries`, `ldap_get_entry_controls`.
- Dependencies: Message chain (`lm_chain`), BER decode, control decoder.
- Integration role: Entry iteration helpers for consumers processing search results.
- Risks: `ldap_get_entry_controls` mutates `ld_errno`/error fields on decode failure; callers should not assume old error state persists.
- Study notes: Entry-controls decode uses a stack copy of BER state, avoiding mutation of original message BER.

### `sources/gaming/wine/libs/ldap/libldap/getvalues.c`
- Purpose: Retrieves attribute values from entry BER (string and berval forms), value counters, free/dup helpers.
- Important symbols/configuration: `ldap_get_values`, `ldap_get_values_len`, `ldap_count_values(_len)`, `ldap_value_free(_len)`, `ldap_value_dup`.
- Dependencies: BER scans over entry attribute sequence; case-insensitive attr compare.
- Integration role: Main convenience API for attribute value extraction.
- Risks: Linear scan over attributes each call; repeated calls can be costly on wide entries.
- Study notes: `ldap_get_values` returns duplicated C-string arrays from BER decode path, requiring caller free via matching helper.

### `sources/gaming/wine/libs/ldap/libldap/init.c`
- Purpose: Initializes global libldap options/state, reads system/user/env config, and performs platform/SASL/TLS startup.
- Important symbols/configuration: global `ldap_int_global_options`; option table `attrs[]`; `ldap_int_initialize`, `ldap_int_initialize_global_options`, config readers, destructor `ldap_int_destroy_global_options`.
- Dependencies: optional WinSock init, SASL/TLS init/config hooks, URL parsing defaults, mutexes in threaded builds.
- Integration role: Bootstraps library-wide behavior before session use; central place for defaults and config precedence.
- Risks: Complex init ordering and conditional compilation; config parsing silently ignores some invalid values.
- Study notes: Config precedence is system file -> user file(s) -> env files -> env vars; `LDAPNOINIT` short-circuits external config loading.

### `sources/gaming/wine/libs/ldap/libldap/lbase64.c`
- Purpose: In-place Base64 decoder for `struct berval`.
- Important symbols/configuration: lookup table `b642nib`, `ldap_int_decode_b64_inplace`.
- Dependencies: Debug logging, berval layout.
- Integration role: Utility used where LDAP payloads/LDIF values require Base64 decode without extra allocation.
- Risks: Strict invalid-char rejection; expects properly padded 4-byte groups.
- Study notes: Decodes into same buffer and updates `bv_len`; always writes trailing NUL.

### `sources/gaming/wine/libs/ldap/libldap/ldap-int.h`
- Purpose: Internal libldap master header defining core structs, macros, constants, and cross-module prototypes.
- Important symbols/configuration: `LDAP`, `ldap_common`, `LDAPConn`, `LDAPRequest`, `ldapoptions`; mutex/debug macros; allocator macros; option flags; API-internal function declarations.
- Dependencies: `liblber` internals, threading API, optional SASL/TLS headers, URL/schema/search/request/result subsystems.
- Integration role: Contract layer tying all libldap C units together; encodes shared state model and synchronization strategy.
- Risks: Central coupling point; struct layout changes are high-impact and thread-safety-sensitive.
- Study notes: Understand `ldc` (shared) vs per-handle fields (`ld_errno`, `ld_error`, etc.) and required mutex ownership when reading/writing shared members.

