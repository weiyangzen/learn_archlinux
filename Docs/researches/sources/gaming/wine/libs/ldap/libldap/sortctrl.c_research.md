# Research: sources/gaming/wine/libs/ldap/libldap/sortctrl.c

Source group: `group-020165-48bbf1bf6351`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/ldap/libldap/schema.c`
- **Purpose:** Central schema codec layer: converts schema structs to RFC-style schema strings/bervals and parses schema definition strings back into `LDAPSyntax`, `LDAPAttributeType`, `LDAPObjectClass`, etc.
- **Important symbols/config:** `safe_string` growth buffer; `ldap_*2str` / `ldap_*2bv`; `ldap_str2*` parsers; tokenizer `get_token`; parse helpers (`parse_qdescrs`, `parse_oids`, `parse_noidlen`); compatibility flags (`LDAP_SCHEMA_ALLOW_NO_OID`, `LDAP_SCHEMA_ALLOW_OID_MACRO`, `LDAP_SCHEMA_ALLOW_QUOTED`, `LDAP_SCHEMA_SKIP`); `ldap_scherr2str`.
- **Dependencies:** `ldap-int.h`, `ldap_schema.h`, BER/LDAP allocators (`LDAP_MALLOC`, `LDAP_VFREE`), schema error constants, string/ctype helpers.
- **Integration role:** Used by both client and server paths to ingest schema from LDAP subschema entries and to emit normalized schema definitions.
- **Risks:** Very liberal parsing can accept non-standard server outputs; many manual allocations and pointer rewinds increase leak/edge-case risk; some comments mark known rough edges (e.g., extension value parsing, empty list handling).
- **Study notes:** Trace one type end-to-end (`ldap_str2attributetype` + `ldap_attributetype2bv`) to understand optional/required fields and compatibility behavior.

### `sources/gaming/wine/libs/ldap/libldap/search.c`
- **Purpose:** Implements LDAP search API variants (async/sync/extended), request BER encoding, and filter-value escaping utilities.
- **Important symbols/config:** `ldap_search_ext`, `ldap_pvt_search`, `ldap_pvt_search_s`, `ldap_build_search_req`; timeout→timelimit logic; default filter `(objectclass=*)`; `ldap_bv2escaped_filter_value[_x]`.
- **Dependencies:** Core request pipeline (`ldap_send_initial_request`, `ldap_result`, `ldap_result2error`, `ldap_abandon`), BER encoder (`ber_printf`), control handling.
- **Integration role:** Main entry point for directory query operations; all higher-level search calls converge here.
- **Risks:** Caller must pass valid `msgidp`/`res`; timeout behavior differs between async/sync paths; escaping helpers require correct output ownership handling.
- **Study notes:** Compare `ldap_search` vs `ldap_search_ext` to see legacy vs control-aware paths and how defaults are injected.

### `sources/gaming/wine/libs/ldap/libldap/sortctrl.c`
- **Purpose:** Parses textual sort key specs and builds/parses server-side sort LDAP controls.
- **Important symbols/config:** `LDAPSortKey`; `ldap_create_sort_keylist`, `ldap_free_sort_keylist`; `ldap_create_sort_control_value`, `ldap_create_sort_control`; `ldap_parse_sortresponse_control`; BER tags `0x80/0x81`.
- **Dependencies:** BER APIs (`ber_printf`, `ber_scanf`, `ber_flatten2`, `ber_init`), control API (`ldap_control_create`), LDAP control OIDs.
- **Integration role:** Enables RFC 2891-style server-side sorted results for search requests.
- **Risks:** Text parser is whitespace/format sensitive; OID parsing is minimal; decode path depends on control OID correctness and BER integrity.
- **Study notes:** Validate expected key grammar (`[-]attr[:oid]`) and where errors map to LDAP return codes.

### `sources/gaming/wine/libs/ldap/libldap/string.c`
- **Purpose:** Locale-oriented single-byte string helpers (tokenization and case conversion), separate from UTF-8-specific logic.
- **Important symbols/config:** `ldap_pvt_strtok`; `ldap_pvt_str2upper/lower` and `...bv` variants; fallback implementations for `strspn/strpbrk`.
- **Dependencies:** `ac/ctype.h`, LDAP macros (`TOUPPER`, `TOLOWER`), `struct berval`.
- **Integration role:** Utility layer for legacy/ASCII-ish internal parsing paths.
- **Risks:** In-place mutation can surprise callers; behavior is byte/locale-based, not Unicode-safe.
- **Study notes:** Pair with `utf-8.c` to avoid mixing byte-oriented and UTF-8-oriented APIs incorrectly.

### `sources/gaming/wine/libs/ldap/libldap/tavl.c`
- **Purpose:** Threaded AVL tree implementation used for ordered storage and fast in-order traversal.
- **Important symbols/config:** `ldap_tavl_insert/delete/find/find2/find3/free/end/next`; threaded link bits (`AVL_THREAD`/`AVL_CHILD`); balance factors (`LH/EH/RH`).
- **Dependencies:** `ldap_avl.h`, lber memory allocators (`ber_memalloc/free`).
- **Integration role:** Core internal data structure (notably request/response indexing and other ordered sets).
- **Risks:** Complex rotations + thread links are fragile; deletion path is intricate and error-prone if modified; fixed parent stack depth tied to pointer width.
- **Study notes:** Understand `ldap_tavl_next`/threading first; then inspect delete rebalancing cases 1/2/3.

### `sources/gaming/wine/libs/ldap/libldap/thr_nt.c`
- **Purpose:** Windows NT thread abstraction backend for OpenLDAP portable thread API.
- **Important symbols/config:** `ldap_pvt_thread_create/join/self`, mutex/cond wrappers, TLS keys (`TlsAlloc`), static thread table `tids[NT_MAX_THREADS]`.
- **Dependencies:** Win32 APIs (`CreateMutex`, `_beginthreadex`, `WaitForSingleObject`, `Tls*`, events).
- **Integration role:** Supplies threading primitives when `HAVE_NT_THREADS` is enabled.
- **Risks:** Global `tids` bookkeeping is bounded and minimally synchronized; `ldap_pvt_thread_kill` is a no-op; condition variable emulation via events may differ from POSIX semantics.
- **Study notes:** Review join path and `ntids` handling for concurrency assumptions.

### `sources/gaming/wine/libs/ldap/libldap/tls2.c`
- **Purpose:** TLS orchestration layer (context/session lifecycle, StartTLS flow, TLS options API, peer checks, certificate DN conversion utilities).
- **Important symbols/config:** Global `tls_imp` dispatch table; `ldap_pvt_tls_init[_def_ctx]`, `ldap_int_tls_start`, `ldap_start_tls[_s]`, `ldap_install_tls`; option get/set/config handlers; pinning (`LDAP_OPT_X_TLS_PEERKEY_HASH`); `ldap_X509dn2bv`.
- **Dependencies:** `ldap-tls.h` provider interface, sockbuf I/O stack, BER decoding, DN formatting, threading mutex for default TLS context.
- **Integration role:** Central glue between LDAP connection logic and concrete TLS backend (`tls_w.c` or other provider).
- **Risks:** Async handshake/timeout loop complexity; option setters duplicate/free many buffers manually; correctness/security depends on backend implementations for hostname check, pinning, cert extraction.
- **Study notes:** Follow call chain `ldap_start_tls_s -> ldap_int_tls_start -> ldap_int_tls_connect -> tls_imp->ti_session_connect`.

### `sources/gaming/wine/libs/ldap/libldap/tls_w.c`
- **Purpose:** Windows SChannel (`SSPI`) TLS backend implementing `tls_impl` hooks and sockbuf I/O encryption/decryption.
- **Important symbols/config:** `tlsw_ctx`, `tlsw_session`; `tlsw_session_connect` handshake with `InitializeSecurityContextA`; `tlsw_sbio` read/write path using `EncryptMessage`/`DecryptMessage`; exported `ldap_int_tls_impl`.
- **Dependencies:** `sspi.h`, `schannel.h`, Sockbuf I/O chaining, security package/context APIs.
- **Integration role:** Backend plugged into `tls2.c` via `tls_imp` dispatch.
- **Risks:** Several critical hooks are stubs (`accept`, peer cert/DN, hostname check, pinning, cipher/version reporting mostly unimplemented); likely functional gaps and weaker verification behavior.
- **Study notes:** High-priority audit target: confirm what security guarantees are actually enforced vs expected by `tls2.c`.

### `sources/gaming/wine/libs/ldap/libldap/unbind.c`
- **Purpose:** Implements unbind/destroy lifecycle, including request teardown, connection cleanup, option/resource freeing.
- **Important symbols/config:** `ldap_unbind_ext`, `ldap_ld_free`, `ldap_send_unbind`; refcount gate `ld_ldcrefcnt`; many mutex-protected cleanup blocks.
- **Dependencies:** request tree free (`ldap_tavl_free`), connection cleanup (`ldap_free_connection`), BER sockbuf destroy, control/url/select/tls cleanup helpers.
- **Integration role:** Final shutdown path for LDAP handles; prevents leaks and closes protocol sessions.
- **Risks:** Complex multithreaded teardown sequencing; partial-free path when refcount > 1 can be subtle; errors during unbind send usually non-fatal but affect diagnostics.
- **Study notes:** Map lock order (`ld_req_mutex`, `ld_conn_mutex`, `ld_res_mutex`, `ld_ldopts_mutex`) for deadlock analysis.

### `sources/gaming/wine/libs/ldap/libldap/url.c`
- **Purpose:** LDAP URL parsing, validation, duplication, list conversion, and string rendering (RFC 4516 + historic compatibility).
- **Important symbols/config:** `ldap_url_parse_ext`, `skip_url_prefix`, scheme helpers (`scheme2proto/port/tls/proxied`), scope converters, `desc2str[_len]`, host/url list helpers, in-place unescape `ldap_pvt_hex_unescape`.
- **Dependencies:** LDAP URL constants/macros, charray utilities, string/ctype/socket helpers.
- **Integration role:** Used for referral handling, connection target parsing, and URL serialization.
- **Risks:** Backward-compat “Novell kludge” broadens accepted syntax; in-place unescape mutates buffers; IPv6/port edge parsing requires care.
- **Study notes:** Test unusual forms (`<URL:...>`, IPv6 with brackets, empty DN/host flags, extension critical `!` handling).

### `sources/gaming/wine/libs/ldap/libldap/utf-8.c`
- **Purpose:** Low-level UTF-8 routines for length/count, traversal, conversion, tokenization, and simple ASCII-scoped ctype checks.
- **Important symbols/config:** `ldap_utf8_lentab`, `ldap_utf8_mintab`; `ldap_x_utf8_to_ucs4`, `ldap_x_ucs4_to_utf8`; `ldap_ucs_to_utf8s`; UTF-8 string funcs (`ldap_utf8_strtok`, `strpbrk`, etc.).
- **Dependencies:** `ldap_utf8.h`, LDAP macros, berval handling.
- **Integration role:** Shared utility layer where LDAP code must process UTF-8 safely at codepoint boundaries.
- **Risks:** Comments explicitly note routines are “dumb” (bit-level, limited Unicode semantics); accepts old 5/6-byte forms; potential mismatch with modern Unicode validity expectations.
- **Study notes:** Distinguish `charlen` vs `charlen2` validation rigor; verify callers needing strict Unicode conformance.

### `sources/gaming/wine/libs/ldap/libldap/util-int.c`
- **Purpose:** Portable/thread-safe wrappers for libc/network/time functions, plus host resolution helpers and CSN timestamp formatting.
- **Important symbols/config:** `ldap_pvt_ctime/gmtime/localtime`; resolver wrappers (`ldap_pvt_gethostbyname_a`, `ldap_pvt_gethostbyaddr_a`, `ldap_pvt_get_hname`); `ldap_pvt_gettime`, `ldap_pvt_csnstr`; init `ldap_int_utils_init`.
- **Dependencies:** platform feature macros (`HAVE_*_R`, `HAVE_GETADDRINFO`, `_WIN32`), mutexes in threaded builds.
- **Integration role:** Foundation utilities consumed throughout libldap for portability and reentrancy.
- **Risks:** Many feature-matrix branches are hard to test exhaustively; fallback copies/`safe_realloc` paths can be brittle; Windows high-res time emulation is complex.
- **Study notes:** Focus on compile-time path selection and which branches are active in Wine build targets.

### `sources/gaming/wine/libs/ldap/libldap/vlvctrl.c`
- **Purpose:** Encode/decode Virtual List View (VLV) request/response controls.
- **Important symbols/config:** `ldap_create_vlv_control_value`, `ldap_create_vlv_control`, `ldap_parse_vlvresponse_control`; tags `LDAP_VLVBYINDEX_IDENTIFIER`, `LDAP_VLVBYVALUE_IDENTIFIER`, `LDAP_VLVCONTEXT_IDENTIFIER`.
- **Dependencies:** BER encode/decode, control creation API, `LDAPVLVInfo`, VLV control OIDs.
- **Integration role:** Works with server-side sorting/paged-like UX to request windowed result views.
- **Risks:** Caller must manage context berval lifecycle across requests; malformed control BER yields decoding errors; control OID mismatch returns `LDAP_CONTROL_NOT_FOUND`.
- **Study notes:** Verify request mode split (offset/count vs assertion value) and context propagation between response and next request.

