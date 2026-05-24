# Research: sources/security/gnupg/dirmngr/http-ntbtls.c

Source group: `group-026439-f9030b4b593d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnupg/dirmngr/dns-stuff.c`

- **Purpose**
  - Dirmngr DNS engine: hostname/address resolution, CNAME, SRV, CERT RR retrieval, Tor-aware DNS behavior, and resolver backend switching (`libdns` vs system resolver).
- **Important symbols/config**
  - Global mode/config setters: `enable_standard_resolver`, `enable_recursive_resolver`, `enable_dns_tormode`, `set_dns_nameserver`, `set_dns_timeout`, `set_dns_disable_ipv4/ipv6`.
  - Main APIs: `resolve_dns_name`, `resolve_dns_addr`, `get_dns_cert`, `get_dns_srv`, `get_dns_cname`, `check_inet_support`.
  - Tor defaults/constants: `DEFAULT_NAMESERVER`, `TOR_PORT`/`TOR_PORT2`; automatic SOCKS port fallback via `libdns_switch_port_p`.
  - Resolver lifecycle: `libdns_init/deinit`, `reload_dns_stuff`, `dns_stuff_housekeeping`, `resolv_conf_changed_p`.
- **Dependencies**
  - GnuPG infra: `dirmngr-err.h`, `util.h`, `host2net.h`, status/logging APIs.
  - Optional `USE_LIBDNS` (`dns.h` API); otherwise `getaddrinfo/getnameinfo` and resolver APIs (`res_query`, `dn_expand`, etc.).
  - Platform-specific Win32 networking (`GetNetworkParams`) and optional `npth`.
- **Integration role**
  - Central DNS abstraction used by higher-level HTTP/WKD/keyserver flows.
  - Normalizes backend/platform errors into `gpg_error_t`.
- **Risks**
  - Many global mutable flags/state (`tor_mode`, resolver mode, caches) imply cross-request coupling.
  - Thread-safety is best-effort (comments note avoiding syscall+lock patterns); race windows remain possible.
  - Manual DNS packet parsing in standard resolver path is fragile to malformed packets.
  - IPv4/IPv6 disable flags only filter returned records, not full transport behavior.
- **Study notes**
  - Compare `*_libdns` and `*_standard` pairs for behavior parity.
  - Track where trailing-dot stripping is done after libdns canonical names.
  - Inspect retry/fallback logic around Tor port switching and `resolv.conf` reload.

---

## `sources/security/gnupg/dirmngr/dns-stuff.h`

- **Purpose**
  - Public interface for dirmngr DNS utilities and data structs.
- **Important symbols/config**
  - Flags: `DNS_NUMERICHOST`, `DNS_WITHBRACKET`.
  - CERT constants: RFC-4398 types plus implementation extensions (`DNS_CERTTYPE_RRBASE`, `DNS_CERTTYPE_RR61`).
  - Structs: `dns_addrinfo_s` (linked result list), `srventry`.
  - Exposed control/query APIs mirror `dns-stuff.c`.
- **Dependencies**
  - Socket types (`sockaddr_storage`) and `ctrl_t`/`gpg_error_t` from broader dirmngr/common headers.
- **Integration role**
  - Contract consumed by HTTP/keyserver/WKD and other dirmngr modules.
- **Risks**
  - API exposes global-behavior toggles; callers must coordinate sequencing.
  - `srventry.target[1025]` fixed-size buffer requires cautious downstream handling.
- **Study notes**
  - Use as map to locate DNS call sites and understand mode toggles affecting them.

---

## `sources/security/gnupg/dirmngr/dns.h`

- **Purpose**
  - Embedded William Ahern recursive/reentrant DNS library public API used when `USE_LIBDNS`.
- **Important symbols/config**
  - Error model (`DNS_E*` negative library errors), enums for DNS sections/classes/types/rcode.
  - Core objects: `dns_packet`, `dns_resolv_conf`, `dns_hints`, `dns_resolver`, `dns_addrinfo`.
  - SOCKS-capable resolver options via `struct dns_options` (`socks_host/user/password`).
- **Dependencies**
  - Standard socket/platform headers; portable macro layer for endianness/compiler behavior.
- **Integration role**
  - Backend resolver machinery for `dns-stuff.c` libdns path, including async polling interface.
- **Risks**
  - Large low-level API surface; misuse can cause subtle parsing/state bugs.
  - ABI/API version macros indicate sensitivity to compatibility when updating vendored copy.
- **Study notes**
  - For dirmngr behavior, focus on `dns_resconf_*`, `dns_res_*`, `dns_ai_*`, RR parse helpers (`dns_ptr_parse`, `dns_srv_parse`).

---

## `sources/security/gnupg/dirmngr/domaininfo.c`

- **Purpose**
  - In-memory domain heuristic cache for WKD/domain lookup outcomes.
- **Important symbols/config**
  - Hash table params: `NO_OF_DOMAINBUCKETS=103`, `MAX_DOMAINBUCKET_LEN=20`.
  - Core updater: `insert_or_update` with callback-based state mutation.
  - State setters: `domaininfo_set_no_name`, `_wkd_supported`, `_wkd_not_supported`, `_wkd_not_found`.
  - Query/stats: `domaininfo_is_wkd_not_supported`, `domaininfo_print_stats`.
- **Dependencies**
  - `dirmngr.h` utilities/logging/allocation.
- **Integration role**
  - Reduces repeated WKD probing and tracks negative/positive domain evidence.
- **Risks**
  - No explicit locking; code avoids syscalls in callbacks but still accepts race tradeoffs.
  - Bucket purge policy is heuristic (not LRU), may evict useful entries under churn.
  - Lowercase-domain precondition is caller-enforced.
- **Study notes**
  - Review call sites to confirm normalization to lowercase before updates/lookups.

---

## `sources/security/gnupg/dirmngr/fakecrl.c`

- **Purpose**
  - Placeholder for debug/testing feature (`--fake-crl`) to simulate certificate revocation.
- **Important symbols/config**
  - `fakecrl_isvalid` currently stubbed: always returns `0` (no fake revocation effect).
- **Dependencies**
  - `dirmngr.h`, `crlcache.h`.
- **Integration role**
  - Intended hook point in revocation validation path; presently inert.
- **Risks**
  - Comment documents rich file format, but implementation missing; potential expectation mismatch in tests/docs.
- **Study notes**
  - If feature work is planned, this file is the starting point for parser + lookup integration.

---

## `sources/security/gnupg/dirmngr/http-common.c`

- **Purpose**
  - Small shared HTTP/TLS utility: derive default keyserver hostname.
- **Important symbols/config**
  - `get_default_keyserver(int name_only)` uses `DIRMNGR_DEFAULT_KEYSERVER`; strips scheme once and caches pointer.
- **Dependencies**
  - `dirmngr.h`, `http-common.h`.
- **Integration role**
  - Used by TLS trust/keyserver-specific logic (some call paths currently disabled in HTTP TLS code).
- **Risks**
  - Relies on compile-time default containing `://` and no explicit port when `name_only`.
- **Study notes**
  - Check build-time definition of `DIRMNGR_DEFAULT_KEYSERVER` for these assumptions.

---

## `sources/security/gnupg/dirmngr/http-common.h`

- **Purpose**
  - Header for shared HTTP support declarations.
- **Important symbols/config**
  - Declares `get_default_keyserver` and `http_reinitialize`.
- **Dependencies**
  - Consumed by HTTP backend modules.
- **Integration role**
  - Minimal cross-file interface glue.
- **Risks**
  - None significant; tiny API surface.
- **Study notes**
  - `http_reinitialize` implementation is in `http.c` (Windows session reset behavior).

---

## `sources/security/gnupg/dirmngr/http-ntbtls.c`

- **Purpose**
  - NTBTLS-specific peer certificate verification callback for dirmngr HTTP.
- **Important symbols/config**
  - `gnupg_http_tls_verify_cb`:
    - extracts peer chain from ntbtls,
    - caches intermediates (`cache_cert` hack comment),
    - builds `validate_flags` from HTTP trust flags and cache state,
    - calls `validate_cert_chain`.
  - Non-NTBTLS build returns `GPG_ERR_NOT_IMPLEMENTED`.
- **Dependencies**
  - `ntbtls`, `certcache.h`, `validate.h`, dirmngr types.
- **Integration role**
  - TLS authentication bridge between HTTP transport and dirmngr certificate policy engine.
- **Risks**
  - Explicit “quick hack” for intermediate cert handling suggests technical debt.
  - Behavior differs from GnuTLS path in some hkps-pool trust handling (noted in comments).
- **Study notes**
  - Compare with `http_verify_server_credentials` (GnuTLS path) for policy consistency.

---

## `sources/security/gnupg/dirmngr/http.c`

- **Purpose**
  - Full HTTP client implementation used by dirmngr, with TLS (GnuTLS or NTBTLS), proxy/Tor support, URI parsing, redirects, socket and stream management.
- **Important symbols/config**
  - Core APIs: `http_session_new/ref/release`, `http_open`, `http_wait_response`, `http_open_document`, `http_raw_connect`, `http_close`.
  - URI handling: `do_parse_uri`, `http_parse_uri`, escaping helpers, query tuple parsing.
  - TLS plumbing: `run_ntbtls_handshake` / `run_gnutls_handshake`, verification callbacks, CA registration lists.
  - Proxy logic: env/override/WinHTTP discovery, CONNECT tunneling, proxy auth (`Basic`, Windows `Negotiate`).
  - Network connect path: `connect_server` uses SRV (`get_dns_srv`) + DNS resolution (`resolve_dns_name`) + per-address timeout.
  - Redirect safety: `http_prepare_redirect`, `same_host_p`, onion/https downgrade checks.
- **Dependencies**
  - Dirmngr/common infra, Assuan sockets, `dns-stuff`, platform socket APIs, optional `npth`.
  - TLS backend compile-time switch: `HTTP_USE_NTBTLS` vs `HTTP_USE_GNUTLS`.
- **Integration role**
  - Transport backbone for keyserver, WKD, CRL/OCSP and related network retrieval paths.
- **Risks**
  - Large stateful module with many global/static knobs; behavior can vary by build flags and runtime flags.
  - Manual HTTP parsing is intentionally minimal; potential edge-case handling limits.
  - Proxy auth and Windows-specific branches are complex and harder to test broadly.
  - Commented-out/disabled hkps-pool trust special cases indicate historical behavior shifts.
- **Study notes**
  - Trace lifecycle of `my_socket_t` and cookie streams to understand close/refcount correctness.
  - Validate security posture via `http_prepare_redirect` restrictions and TLS verification path selected by backend.
  - Review flag interactions (`HTTP_FLAG_*`) at call sites, especially trust and Tor/proxy flags.

---

## `sources/security/gnupg/dirmngr/http.h`

- **Purpose**
  - Public HTTP client API and types for dirmngr/common consumers.
- **Important symbols/config**
  - Parsed URI types (`parsed_uri_t`, `uri_tuple_t`), request enum (`HTTP_REQ_*`).
  - Behavior flags (`HTTP_FLAG_*`): proxy, Tor, TLS forcing, IP-family ignore, trust sources, CRL suppression.
  - Session/context opaque handles, redirect policy struct `http_redir_info_t`.
  - Public API for open/send/wait/read headers/TLS verify/redirect prep/escaping.
- **Dependencies**
  - `gpg-error.h`, forward declarations from common headers.
- **Integration role**
  - Stable interface boundary around the heavy `http.c` implementation.
- **Risks**
  - Powerful flags can weaken verification if misused (`HTTP_FLAG_NO_CRL`, trust selection).
  - Parsed URI exposes mutable pointers into owned buffer; misuse after release is dangerous.
- **Study notes**
  - Keep this header as authoritative map for caller responsibilities and flag semantics.

