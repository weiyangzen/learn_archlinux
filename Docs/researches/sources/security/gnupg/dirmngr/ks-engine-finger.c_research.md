# Research: sources/security/gnupg/dirmngr/ks-engine-finger.c

Source group: `group-026440-427a9d56f6d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnupg/dirmngr/ks-action.c`
- **Purpose:** Top-level dispatcher for keyserver actions (`help`, `resolve`, `search`, `get`, `fetch`, `put`, `del`, LDAP `query`) across HKP/HTTP/FINGER/KDNS/LDAP engines.
- **Important symbols/config:** `ks_action_*` APIs, `ks_action_parse_uri`; compile-time `USE_LDAP`; flags like `KS_GET_FLAG_*`; many paths use `HTTP_PARSE_NO_SCHEME_CHECK`.
- **Dependencies:** `ks-engine-*` functions, `http_parse_uri`, LDAP URI/parser helpers, `copy_stream`, dirmngr status helpers.
- **Integration role:** Bridges command-layer requests to per-protocol engines and normalizes URI handling/error semantics.
- **Risks:** Multiple in-code `FIXME`s (first-pattern only in search, first-keyserver strategy in get, unclear error aggregation); special LDAP/opaque parsing paths are complex; behavior differs by `USE_LDAP`.
- **Study notes:** Track how `uri->parsed_uri->opaque` is used to treat legacy LDAP server specs; review fallback/error policy (`404` handling, `NO_KEYSERVER`, `NO_DATA`) for caller expectations.

### `sources/security/gnupg/dirmngr/ks-action.h`
- **Purpose:** Public declarations for action-layer keyserver operations.
- **Important symbols/config:** Function prototypes for parse/help/resolve/search/get/fetch/put/del/query.
- **Dependencies:** Shared types (`ctrl_t`, `uri_item_t`, `strlist_t`, `estream_t`, `gnupg_isotime_t`) from dirmngr/common headers.
- **Integration role:** Interface boundary between command handlers and implementation in `ks-action.c`.
- **Risks:** Minimal; correctness depends on ABI/type consistency with call sites.
- **Study notes:** Use as entry map for action workflow.

### `sources/security/gnupg/dirmngr/ks-engine-finger.c`
- **Purpose:** Implements `finger:` fetch backend.
- **Important symbols/config:** `ks_finger_help`, `ks_finger_fetch`; raw TCP connect to port `79`; honors Tor/IPv4/IPv6 flags via `http_raw_connect`.
- **Dependencies:** dirmngr options, HTTP transport abstraction for raw socket streams.
- **Integration role:** Alternative fetch transport wired through `ks_action_fetch`.
- **Risks:** Plaintext legacy protocol; strict URI form (`finger:user@host`); limited validation/format handling.
- **Study notes:** Observe split of `user@host` and stream handoff via `http_get_read_ptr`.

### `sources/security/gnupg/dirmngr/ks-engine-hkp.c`
- **Purpose:** Main HKP/HKPS engine for search/get/put plus host health/pool management.
- **Important symbols/config:** host cache (`hosttable`, `hostinfo_s`), dead-host logic (`mark_host_dead`, resurrection), `make_host_part`, `send_request`, retry policy (`SEND_REQUEST_RETRIES`, extra transient retries), redirects (`MAX_REDIRECTS`).
- **Dependencies:** DNS resolver helpers, HTTP session layer, user ID classifier, nPth mutex for shared hosttable.
- **Integration role:** Core OpenPGP keyserver transport used by `ks_action_search/get/put/resolve`.
- **Risks:** Complex mutable global host state; race-condition concern explicitly referenced in comment; redirect downgrade allowed in `send_request` (`allow_downgrade=1`) with FIXME; retry/dead-host heuristics may mask root causes.
- **Study notes:** Follow request lifecycle: classify pattern -> build HKP URL -> `send_request` -> retry handler -> stream return.

### `sources/security/gnupg/dirmngr/ks-engine-http.c`
- **Purpose:** Generic HTTP/HTTPS fetch engine (also for arbitrary URL retrieval).
- **Important symbols/config:** `ks_http_fetch` flags (`NOCACHE`, `TRUST_CFG`, `NO_CRL`, `ALLOW_DOWNGRADE`), redirect handling, TLS hostname mismatch reporting.
- **Dependencies:** HTTP session/open/wait APIs, dirmngr proxy/Tor/timeout options.
- **Integration role:** Used by `ks_action_fetch` and HKP HTTP-style retrieval paths.
- **Risks:** Redirect policy security-sensitive (downgrade gated by caller flag); errors mapped broadly to `NO_DATA` for many HTTP statuses.
- **Study notes:** Compare with HKP `send_request` behavior; trust store defaults differ (`TRUST_SYS` baseline here).

### `sources/security/gnupg/dirmngr/ks-engine-kdns.c`
- **Purpose:** Stub for DNS-based key discovery engine (`kdns:`).
- **Important symbols/config:** `ks_kdns_help`, `ks_kdns_fetch`.
- **Dependencies:** Minimal; no resolver logic implemented.
- **Integration role:** Advertises scheme and shape but fetch returns `GPG_ERR_NOT_IMPLEMENTED`.
- **Risks:** Feature appears available in help yet non-functional at runtime.
- **Study notes:** Treat as placeholder; verify callers handle `NOT_IMPLEMENTED`.

### `sources/security/gnupg/dirmngr/ks-engine-ldap.c`
- **Purpose:** Full LDAP backend for search/get/put/del/query, including AD-oriented helpers and stateful pagination.
- **Important symbols/config:** `ks_engine_ldap_local_s` (stored in `ctrl->ks_get_state`), server capability flags (`SERVERINFO_*`), paging (`PAGE_SIZE`, LDAP page controls), filter construction (`keyspec_to_ldap_filter`), generic vs keyserver mode in `my_ldap_connect`.
- **Dependencies:** LDAP C API (platform-specific wrappers), LDAP URI parser, LDAP misc helpers, mailbox/userid parsing, dirmngr status/logging.
- **Integration role:** LDAP protocol implementation behind `ks_action_search/get/put/del/query`.
- **Risks:** Very high complexity; mixed schema compatibility paths (PGP.com vs GnuPG schema v2 vs AD); memory/resource management intensive; sensitive auth/TLS behavior; Tor mode explicitly unsupported; correctness depends on many server-specific assumptions.
- **Study notes:** Start from `my_ldap_connect` capability detection, then examine per-operation flows (`ks_ldap_get` first/next paging, `ks_ldap_put` modlist assembly).

### `sources/security/gnupg/dirmngr/ks-engine.h`
- **Purpose:** Shared engine API and flag definitions.
- **Important symbols/config:** `KS_GET_FLAG_*`, `KS_HTTP_FETCH_*`, prototypes for all engine entry points and action help helpers.
- **Dependencies:** `http.h` and dirmngr common types.
- **Integration role:** Contract layer between action dispatcher and protocol engines.
- **Risks:** Small header typo (`Substiture`); otherwise low-risk.
- **Study notes:** Useful as protocol capability map and flag reference.

### `sources/security/gnupg/dirmngr/ldap-misc.c`
- **Purpose:** LDAP utility helpers: error translation, extended-filter parsing, LDAP time conversions.
- **Important symbols/config:** `ldap_err_to_gpg_err`, `ldap_to_gpg_err`, `ldap_parse_extfilter`, `isotime2rfc4517`, `rfc4517toisotime`.
- **Dependencies:** LDAP constants, dirmngr error space, util date helpers.
- **Integration role:** Normalizes LDAP-layer behavior for `ks-engine-ldap.c`.
- **Risks:** Time parser has limited timezone support (`+/-` not implemented in `rfc4517toisotime`); extfilter syntax parsing is strict and easy to misformat.
- **Study notes:** Extended filter grammar (`^base&scope&(filter)`) is a key nonstandard interface.

### `sources/security/gnupg/dirmngr/ldap-misc.h`
- **Purpose:** Declarations for LDAP misc helpers and platform LDAP includes.
- **Important symbols/config:** Function prototypes above; `LDAP_DEPRECATED 1` for OpenLDAP API access.
- **Dependencies:** Windows vs Unix LDAP headers.
- **Integration role:** Shared include for LDAP utility consumers.
- **Risks:** Build portability hinges on platform header macros (`NEED_LBER_H`, `_WIN32`).
- **Study notes:** Header clarifies expected helper surface.

### `sources/security/gnupg/dirmngr/ldap-parse-uri.c`
- **Purpose:** LDAP URI detection/parsing into internal `parsed_uri_t`, plus LDAP filter escaping.
- **Important symbols/config:** `ldap_uri_p`, `ldap_parse_uri`, `ldap_escape_filter`; supports `bindname=`, `password=`, `gpgNtds=` extensions.
- **Dependencies:** OpenLDAP URL parser (`ldap_url_parse` on Windows local copy), `http_parse_uri` for scheme detection, util alloc/string helpers.
- **Integration role:** Converts LDAP URL forms (and AD mode signals) into structures consumed by LDAP engine/action layer.
- **Risks:** Ignores many LDAP URL components (scope/attrs/filter/extensions except selected ones); logs but continues on unhandled extensions; `%`-style escaping choice in `ldap_escape_filter` may be surprising.
- **Study notes:** AD auto-mode behavior on Windows when URL is effectively empty is important for default domain controller flows.

### `sources/security/gnupg/dirmngr/ldap-parse-uri.h`
- **Purpose:** Public declarations for LDAP URI helper functions.
- **Important symbols/config:** `ldap_uri_p`, `ldap_parse_uri`, `ldap_escape_filter`.
- **Dependencies:** `http.h`, common util types.
- **Integration role:** Shared API between action and LDAP engine modules.
- **Risks:** Low; simple interface.
- **Study notes:** Entry point when tracing URI normalization.

### `sources/security/gnupg/dirmngr/ldap-url.c`
- **Purpose:** Bundled OpenLDAP URL/charray implementation for Windows builds.
- **Important symbols/config:** `ldap_url_parse[_ext]`, `ldap_free_urldesc`, string-array helpers, `%xx` unescape.
- **Dependencies:** Windows LDAP headers; standalone memory/string macros.
- **Integration role:** Provides LDAP URL parsing functionality where system library/API mismatch exists.
- **Risks:** Imported legacy code (maintenance/security debt); behavior may diverge from modern upstream LDAP parsers.
- **Study notes:** Treat as vendored compatibility layer; avoid local semantic edits unless necessary.

### `sources/security/gnupg/dirmngr/ldap-url.h`
- **Purpose:** Header for bundled LDAP URL parser types and APIs.
- **Important symbols/config:** `LDAPURLDesc`, parse error constants, `LDAPS_PORT`.
- **Dependencies:** None beyond C headers.
- **Integration role:** Interface for `ldap-url.c` consumers (`ldap-parse-uri.c` on Windows).
- **Risks:** API is minimal/legacy; must stay in sync with local `ldap-url.c`.
- **Study notes:** Good reference for URL parse result layout.

### `sources/security/gnupg/dirmngr/ldap-wrapper.c`
- **Purpose:** Runs LDAP operations in a separate helper process and streams results via `ksba_reader_t`; includes lifecycle/reaper thread.
- **Important symbols/config:** `wrapper_context_s`, global `reaper_list`, inactivity timeout (`INACTIVITY_TIMEOUT`), poll loop (`ldap_reaper_thread`), `ldap_wrapper` spawn/setup.
- **Dependencies:** `gpgrt_process_*`, `ksba_reader_*`, nPth mutex/cond/thread, estream polling, dirmngr tick/cancel hooks.
- **Integration role:** Isolation boundary to avoid LDAP library/TLS conflicts, memory bloat, and timeout/cancellation limitations in long-lived daemon.
- **Risks:** Concurrency and cleanup complexity; cross-thread ownership of streams/readers; possible API naming inconsistency with header (`ldap_reaper_launch_thread` vs declared `ldap_wrapper_launch_thread`).
- **Study notes:** Follow state transitions: spawn -> register in reaper list -> reader callback polling -> release/cleanup paths.

### `sources/security/gnupg/dirmngr/ldap-wrapper.h`
- **Purpose:** Public interface for LDAP wrapper process control and request execution.
- **Important symbols/config:** launch/wait/release/cleanup/wrapper function prototypes.
- **Dependencies:** `ksba.h`, dirmngr types.
- **Integration role:** Used by code paths that need wrapper-mediated LDAP fetch.
- **Risks:** Header/implementation drift should be checked (launch function naming).
- **Study notes:** Interface is small; behavior is mostly in `ldap-wrapper.c` reaper and callback logic.

