# Research: sources/gaming/wine/dlls/wldap32/winldap_private.h

Source group: `group-019811-4520602a7f97`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/gaming/wine/dlls/wldap32/Makefile.in](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/wldap32/Makefile.in)
- **Purpose:** Build definition for `wldap32.dll` wrapper in Wine.
- **Important config:** `MODULE=wldap32.dll`, `IMPORTLIB=wldap32`, `IMPORTS=$(LDAP_PE_LIBS) user32 ws2_32`, `DELAYIMPORTS=crypt32 secur32 netapi32`.
- **Dependencies:** OpenLDAP import flags (`LDAP_PE_*`) plus Win32 networking/UI libs.
- **Integration role:** Aggregates operation-specific sources (`add.c`, `search.c`, `option.c`, etc.) and resources.
- **Risks:** Runtime behavior depends heavily on external LDAP library ABI and delay-loaded security/network modules.
- **Study notes:** File list cleanly maps API surface area by LDAP verb/category.

### [sources/gaming/wine/dlls/wldap32/add.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/wldap32/add.c)
- **Purpose:** Implements LDAP add APIs (`ldap_add*`, `ldap_add_ext*`, sync/async, A/W variants).
- **Important symbols:** `WLDAP32_ldap_connect`, `map_error`, conversion helpers (`strAtoW`, `modarrayWtoU`, `controlarrayWtoU`), `CTX(ld)`.
- **Dependencies:** `winldap_private.h` conversion/memory helpers and OpenLDAP `ldap_add_ext(_s)`.
- **Integration role:** Canonical A->W->UTF8(OpenLDAP) bridge pattern used across the module.
- **Risks:** Mixed return conventions (`~0u` for failures in async-style wrappers vs LDAP error codes in `_ext_s`); callers must know which form they used.
- **Study notes:** Good reference for request marshaling lifecycle and cleanup-on-goto style.

### [sources/gaming/wine/dlls/wldap32/ber.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/wldap32/ber.c)
- **Purpose:** Wraps BER element/value APIs and vararg encode/decode (`ber_printf`, `ber_scanf`) in WLDAP32 types.
- **Important symbols:** `WLDAP32_BerElement`, `BER(ber)` macro, format-token switch logic in `WLDAP32_ber_printf/scanf`.
- **Dependencies:** OpenLDAP `lber` functions and in-header berval/string array converters.
- **Integration role:** Used by higher-level controls/paging code to build and parse BER payloads.
- **Risks:** Vararg token handling is manual; unsupported tokens fail at runtime. Memory ownership differs between LDAP allocators and `malloc`.
- **Study notes:** `X` token remapped to `B` (deprecated compatibility behavior).

### [sources/gaming/wine/dlls/wldap32/bind.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/wldap32/bind.c)
- **Purpose:** Implements simple bind, SASL bind, negotiate bind, and unbind APIs.
- **Important symbols:** `ldap_bind*`, `ldap_simple_bind*`, `ldap_sasl_bind*`, `interact_callback` for SASL interactive auth.
- **Dependencies:** OpenLDAP bind APIs; SSPI identity structures (`SEC_WINNT_AUTH_IDENTITY_*`).
- **Integration role:** Authentication entry point after context creation/connection.
- **Risks:** Some APIs return message IDs or `~0u` rather than mapped errors; ANSI identity conversion path is conditional and easy to misuse.
- **Study notes:** `WLDAP32_ldap_unbind` and `_unbind_s` free internal host/control state differently (host freed only in non-`_s` variant).

### [sources/gaming/wine/dlls/wldap32/compare.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/wldap32/compare.c)
- **Purpose:** Implements attribute compare operations (`ldap_compare*`, extended sync/async variants).
- **Important symbols:** dual-input mode (`value` string vs `data` berval), `LDAP_UNDEFINED_TYPE` / `WLDAP32_LDAP_UNDEFINED_TYPE` handling.
- **Dependencies:** OpenLDAP compare APIs and control/berval converters.
- **Integration role:** Mirrors add/modify/delete wrapper structure with compare-specific parameter rules.
- **Risks:** Inconsistent error constants across A/W/sync variants (`~0u`, `LDAP_UNDEFINED_TYPE`, `WLDAP32_*`).
- **Study notes:** If `dn` is NULL, wrapper explicitly maps to empty DN string (`""`) before calling OpenLDAP.

### [sources/gaming/wine/dlls/wldap32/control.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/wldap32/control.c)
- **Purpose:** Control object lifecycle and helper creation for sort/VLV controls.
- **Important symbols:** `ldap_create_sort_control*`, `ldap_create_vlv_control*`, `ldap_encode_sort_control*`.
- **Dependencies:** OpenLDAP control creation APIs, sort key / VLV conversion helpers.
- **Integration role:** Provides reusable control construction consumed by search/paging/features.
- **Risks:** Allocation is multi-step; partial conversion failures can leave subtle error paths.
- **Study notes:** `bv_val_dup` uses process heap APIs (`RtlAllocateHeap`) unlike most `malloc`-based allocations.

### [sources/gaming/wine/dlls/wldap32/delete.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/wldap32/delete.c)
- **Purpose:** LDAP delete operations (`ldap_delete*`, extended sync/async).
- **Important symbols:** same wrapper ladder A->W->UTF8; `ldap_delete_ext(_s)` core calls.
- **Dependencies:** OpenLDAP delete APIs and control conversion helpers.
- **Integration role:** Another canonical CRUD wrapper implementation.
- **Risks:** Async/simple wrappers collapse many failures to `~0u`, reducing diagnostic precision.
- **Study notes:** Uses empty string fallback for NULL DN in extended paths.

### [sources/gaming/wine/dlls/wldap32/dn.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/wldap32/dn.c)
- **Purpose:** DN/UFN conversion and DN extraction utilities.
- **Important symbols:** `ldap_dn2ufn*`, `ldap_explode_dn*`, `ldap_get_dn*`, `ldap_ufn2dn*`.
- **Dependencies:** OpenLDAP DN helpers and string-array conversion utilities.
- **Integration role:** Convenience utilities for callers parsing returned entries and DN text.
- **Risks:** `ldap_ufn2dnW` is explicitly incomplete (“do more than just a copy”), so semantic conversion parity is missing.
- **Study notes:** Memory returned by OpenLDAP is rewrapped then freed through correct LDAP free routines.

### [sources/gaming/wine/dlls/wldap32/error.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/wldap32/error.c)
- **Purpose:** Error translation and error-string exposure.
- **Important symbols:** `map_error`, `ldap_err2stringA/W`, `LdapMapErrorToWin32`, `WLDAP32_ldap_result2error`.
- **Dependencies:** OpenLDAP error codes, Win32 error constants/resources (`LoadString*` from `wldap32.rc`).
- **Integration role:** Central compatibility layer from OpenLDAP status to Windows LDAP and Win32 semantics.
- **Risks:** Unknown unmapped OpenLDAP codes are passed through with `FIXME`; static string buffers in `ldap_err2string*` are not thread-safe.
- **Study notes:** `LdapMapErrorToWin32` uses fixed index table keyed by LDAP numeric code.

### [sources/gaming/wine/dlls/wldap32/extended.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/wldap32/extended.c)
- **Purpose:** Extended operation APIs (sync/async and A/W).
- **Important symbols:** `ldap_extended_operation*`, `ldap_extended_operation_s*`, `ldap_close_extended_op`.
- **Dependencies:** OpenLDAP extended op functions and berval/control conversion helpers.
- **Integration role:** Generic escape hatch for LDAP extensions not covered by base verbs.
- **Risks:** `ldap_close_extended_op` is effectively a stub (always success when `ld` valid).
- **Study notes:** Result OID/data conversion follows parse-style post-call translation and LDAP allocator frees.

### [sources/gaming/wine/dlls/wldap32/init.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/wldap32/init.c)
- **Purpose:** Session/context creation, URL normalization, connect/start-TLS lifecycle.
- **Important symbols:** `split_hostnames`, `join_hostnames`, `create_context`, `WLDAP32_ldap_connect`, `ldap_init/open/sslinit/cldap_open`.
- **Dependencies:** OpenLDAP init/connect options; Windows DS discovery (`DsGetDcNameW`), SSPI/schannel for cert callback checks.
- **Integration role:** Foundational connection bootstrap for every LDAP operation.
- **Risks:** Timeout argument in `WLDAP32_ldap_connect` is currently ignored (logged `FIXME`); mTLS callback path not implemented.
- **Study notes:** Hostname may be rewritten to discovered domain controller before connect.

### [sources/gaming/wine/dlls/wldap32/main.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/wldap32/main.c)
- **Purpose:** DLL entrypoint and module instance initialization.
- **Important symbols:** global `hwldap32`, `DllMain`.
- **Dependencies:** OpenLDAP option setter for debug level.
- **Integration role:** Supplies `HINSTANCE` used by error-string resource loading; optionally enables LDAP library debugging when Wine trace is on.
- **Risks:** Minimal, but global mutable debug setting affects process-wide LDAP diagnostics.
- **Study notes:** Thread attach/detach callbacks disabled for lower overhead.

### [sources/gaming/wine/dlls/wldap32/misc.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/wldap32/misc.c)
- **Purpose:** Misc APIs: abandon, filter checks/escaping, attribute iteration, result/message wrappers, UTF8<->Unicode helpers.
- **Important symbols:** `WLDAP32_ldap_result`, `ldap_first/next_attribute*`, `WLDAP32_ldap_msgfree`, `ldap_escape_filter_element*`.
- **Dependencies:** OpenLDAP message iteration APIs; conversion helpers and Win32 charset conversion APIs.
- **Integration role:** Glue utilities used heavily by caller-side result processing.
- **Risks:** `ldap_check_filterW` is stubbed success; `ldap_escape_filter_elementW` always returns param error; `escape_filter_element` terminator logic appears off-by-one-prone.
- **Study notes:** Wrapper builds linked `WLDAP32_LDAPMessage` nodes lazily via `lm_next`.

### [sources/gaming/wine/dlls/wldap32/modify.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/wldap32/modify.c)
- **Purpose:** LDAP modify APIs and extended control-aware variants.
- **Important symbols:** `ldap_modify*`, `ldap_modify_ext*`, `ldap_modify_ext_s*`.
- **Dependencies:** OpenLDAP modify functions, mod/control array converters.
- **Integration role:** CRUD update path using same conversion/error patterns as add/delete.
- **Risks:** Async wrappers may return `~0u` instead of mapped code on failure.
- **Study notes:** NULL DN converted to empty string in extended calls.

### [sources/gaming/wine/dlls/wldap32/modrdn.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/wldap32/modrdn.c)
- **Purpose:** Legacy modify-RDN APIs (`ldap_modrdn*`, `ldap_modrdn2*` sync/async, A/W).
- **Important symbols:** `ldap_rename` / `ldap_rename_s` used under the hood.
- **Dependencies:** OpenLDAP rename APIs; string conversion helpers.
- **Integration role:** Compatibility surface for older Windows LDAP rename semantics.
- **Risks:** Non-`_s` functions often return `~0u` on broad failures; parameter validation is strict for `newdn`.
- **Study notes:** `ldap_modrdnW` and `_sW` are thin wrappers over `ldap_modrdn2*` with `delete=1`.

### [sources/gaming/wine/dlls/wldap32/option.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/wldap32/option.c)
- **Purpose:** `ldap_get_option*` / `ldap_set_option*` translation between Windows LDAP options and OpenLDAP options.
- **Important symbols:** support checks for server controls (`query_supported_server_ctrls`, `is_supported_server_ctrls`), referral/auto-reconnect normalization, SSL URI rewrite path.
- **Dependencies:** OpenLDAP option APIs and control/string converters.
- **Integration role:** Critical policy/config bridge for behavior parity with Windows clients.
- **Risks:** Many options are stubs/unsupported; referral mode granularity is downgraded to OpenLDAP on/off; URI rewriting via `strreplace` may be fragile for complex URIs.
- **Study notes:** Server control support validation queries rootDSE `supportedControl` once and caches in per-connection private data.

### [sources/gaming/wine/dlls/wldap32/page.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/wldap32/page.c)
- **Purpose:** Paged results control creation/parsing and paged search state machine.
- **Important symbols:** `create_page_control`, `ldap_get_next_page_s`, `ldap_get_paged_count`, `ldap_search_init_pageW`.
- **Dependencies:** BER helpers (`WLDAP32_ber_printf/scanf/flatten`), parse result/control APIs, search APIs.
- **Integration role:** Adds client-side paged-query orchestration on top of generic search/control primitives.
- **Risks:** `ldap_get_next_page` is unsupported stub; cookie ownership is mutable and easy to leak/double-free if external code mishandles `LDAPSearch`.
- **Study notes:** Uses reserved `serverctrls[0]` slot for dynamic page control, preserving caller controls after it.

### [sources/gaming/wine/dlls/wldap32/parse.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/wldap32/parse.c)
- **Purpose:** Parses LDAP responses, refs, sort/VLV controls, and extended results.
- **Important symbols:** `ldap_parse_result*`, `ldap_parse_reference*`, `ldap_parse_sort_control*`, `ldap_parse_vlv_control*`.
- **Dependencies:** OpenLDAP parse APIs; conversion helpers for strings, arrays, controls, bervals.
- **Integration role:** Core response-unmarshalling layer used after search/extended operations.
- **Risks:** Memory-ownership expectations are subtle (`free` flag, LDAP allocator vs local allocator); wrong caller free strategy can break.
- **Study notes:** `ldap_parse_resultW` optionally frees message and still performs mapped output conversion.

### [sources/gaming/wine/dlls/wldap32/rename.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/wldap32/rename.c)
- **Purpose:** Modern rename APIs (`ldap_rename_ext*`, sync/async, A/W).
- **Important symbols:** conversion of `dn/newrdn/newparent`, control marshaling, `ldap_rename(_s)` invocation.
- **Dependencies:** OpenLDAP rename APIs and control conversion helpers.
- **Integration role:** Preferred rename entry points; overlaps with modrdn legacy functions.
- **Risks:** Async path depends on `message` out pointer; broad `NO_MEMORY` fallback for many conversion failures.
- **Study notes:** Unlike some other verbs, NULL `dn/newrdn/newparent` are passed as NULL (except required params validation only checks `ld`/`message`).

### [sources/gaming/wine/dlls/wldap32/search.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/wldap32/search.c)
- **Purpose:** Search APIs (`ldap_search*`, ext, sync, timeout variants, A/W).
- **Important symbols:** `ldap_search_extW` (async core), `ldap_search_ext_sW` (sync core), timeval translation.
- **Dependencies:** OpenLDAP search APIs; control and string array conversion helpers.
- **Integration role:** Main query execution path feeding parse/value utilities and paged-search helpers.
- **Risks:** Caller-visible result wrapper allocates `LDAPMessage` shadow objects; failure paths may lose detail if wrappers return generic errors.
- **Study notes:** Connect step receives timeout object, but connect currently ignores non-zero timeout in `init.c`.

### [sources/gaming/wine/dlls/wldap32/value.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/wldap32/value.c)
- **Purpose:** Value counting/retrieval/free helpers for string and berval attribute values.
- **Important symbols:** `ldap_get_values*`, `ldap_get_values_len*`, `ldap_count_values*`, `ldap_value_free*`.
- **Dependencies:** OpenLDAP `ldap_get_values_len`, conversion helpers (`bv2str_array`, `bvarrayUtoW`).
- **Integration role:** Convenience layer for attribute extraction in client code.
- **Risks:** Text value path (`bv2str`) assumes berval can be copied to NUL-terminated string; binary-safe callers should prefer `_len` APIs.
- **Study notes:** `ldap_get_valuesW` internally fetches bervals then converts to UTF-8 strings then wide strings.

### [sources/gaming/wine/dlls/wldap32/winldap_private.h](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/wldap32/winldap_private.h)
- **Purpose:** Private ABI/types/constants/prototypes and extensive inline conversion/free helpers.
- **Important symbols/config:** `WLDAP32_LDAP_RETCODE` enum, option/auth constants, `LDAP` struct layout, private-data macros (`CTX`, `CONNECTED`, callbacks), helper converters across ACP/UTF-8/Wide and control/mod/ber arrays.
- **Dependencies:** Win32 headers (`wincrypt`, `schannel`, etc.) and OpenLDAP headers (`lber.h`, `ldap.h`).
- **Integration role:** Central contract every source file relies on for marshaling and private state access.
- **Risks:** Many helper converters do not deep-validate partial allocation failures (can produce partially converted arrays); `strreplace` allocation math is suspicious and should be reviewed.
- **Study notes:** The wrapper stores private state inside reserved bytes of Wine’s `LDAP` struct emulation, which is critical to understand lifecycle and memory ownership.

### [sources/gaming/wine/dlls/wldap32/wldap32.rc](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/wldap32/wldap32.rc)
- **Purpose:** English resource strings for LDAP error codes.
- **Important symbols/config:** `STRINGTABLE` keyed by numeric error IDs expected by `ldap_err2stringA/W`.
- **Dependencies:** `hwldap32` instance handle from `main.c` via `LoadString`.
- **Integration role:** User-facing textual diagnostics for mapped LDAP errors.
- **Risks:** Sparse/blank entries for several numeric slots produce empty strings for some codes.
- **Study notes:** Numeric IDs must stay aligned with `WLDAP32_LDAP_RETCODE` values.

### [sources/gaming/wine/dlls/wldap32/wldap32.spec](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/wldap32/wldap32.spec)
- **Purpose:** Export table/spec for DLL entry points and ordinals.
- **Important symbols/config:** Explicit ordinal-to-function mapping, A/W aliases, `stub ldap_set_dbg_routine`, varargs BER exports.
- **Dependencies:** Must match implemented function signatures and calling conventions (`cdecl`, `varargs`).
- **Integration role:** Defines public ABI compatibility with Windows `wldap32.dll`.
- **Risks:** Ordinal/signature drift would break binary compatibility immediately.
- **Study notes:** Useful checklist for API coverage gaps: spec exposes some APIs that are currently partial/stubbed in source.

