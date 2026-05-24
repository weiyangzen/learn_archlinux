# Research: sources/base-system/curl/lib/cf-https-connect.h

Source group: `group-001333-4c78759e6fe3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/curl/lib/cf-haproxy.c`
- **Purpose:** Connection setup filter that prepends a HAProxy PROXY protocol line to upstream connections (proxy metadata spoofing/forwarding of client IP/port).
- **Important symbols/config:** `haproxy_state` (`HAPROXY_INIT/SEND/DONE`), `cf_haproxy_ctx`, `cf_haproxy_date_out_set()`, `cf_haproxy_connect()`, `Curl_cft_haproxy`; gated by `#ifndef CURL_DISABLE_PROXY` and `USE_UNIX_SOCKETS`.
- **Dependencies:** `cfilters` chain APIs, dynamic buffer (`dynbuf`), IP info query (`Curl_conn_cf_get_ip_info`), user option `STRING_HAPROXY_CLIENT_IP`.
- **Integration role:** Setup-only proxy filter (`CF_TYPE_PROXY | CF_TYPE_SETUP`) inserted with `Curl_cf_haproxy_insert_after`; removed later by generic setup-filter cleanup once connected.
- **Risks:** Partial-write/`CURLE_AGAIN` handling is stateful and must stay correct; forged client IP option can misrepresent origin; UNIX-socket path always sends `PROXY UNKNOWN`; function name `date_out_set` looks like typo and can confuse maintenance.
- **Study notes:** Trace connect path with `cf_haproxy_adjust_pollset()` + `Curl_conn_connect()` to see when header emission is retried.

## FILE: `sources/base-system/curl/lib/cf-haproxy.h`
- **Purpose:** Public interface for HAProxy cfilter creation/insertion.
- **Important symbols/config:** `Curl_cf_haproxy_insert_after()`, `extern Curl_cft_haproxy`; guarded by `!CURL_DISABLE_PROXY`.
- **Dependencies:** `urldata.h` for core curl types.
- **Integration role:** Minimal API surface used by connection-setup code to add HAProxy behavior.
- **Risks:** None beyond compile-guard mismatches.
- **Study notes:** Pair directly with `cf-haproxy.c`; no extra behavior in header.

## FILE: `sources/base-system/curl/lib/cf-https-connect.c`
- **Purpose:** HTTPS connection setup filter that races protocol stacks (h3/h2/h1/no-alpn) using “ALPN happy eyeballs” and HTTPS RR hints.
- **Important symbols/config:** `cf_hc_state`, `cf_hc_baller`, `cf_hc_ctx`, `cf_hc_set_baller1/2`, `time_to_start_baller2`, `baller_connected`, `Curl_cft_http_connect`, `Curl_cf_https_setup`; feature gates `!CURL_DISABLE_HTTP`, `USE_HTTPSRR`, `USE_NGHTTP2`.
- **Dependencies:** DNS/HTTPS RR (`cf-dns.h`, `httpsrr.h`), TLS/ALPN setup insertion (`Curl_cf_setup_insert_after`), HTTP/2 upgrade (`Curl_http2_switch_at`), timing/expire APIs.
- **Integration role:** Setup filter (`CF_TYPE_SETUP | CF_TYPE_HTTPSRR`) for HTTPS sockets when ALPN is enabled; picks winner chain, discards losers, then may inject h2 filter post-ALPN.
- **Risks:** Dual-attempt state machine complexity; timeout tuning (`soft/hard` eyeballs) affects latency and network load; loser cleanup correctness is critical; H3 eligibility cache (`checked_h3`) must reflect current policy.
- **Study notes:** Read together with `cf-ip-happy.c` to compare ALPN-level racing vs IP-family racing.

## FILE: `sources/base-system/curl/lib/cf-https-connect.h`
- **Purpose:** Declarations for HTTPS connect setup filter.
- **Important symbols/config:** `extern Curl_cft_http_connect`, `Curl_cf_https_setup()`, `!CURL_DISABLE_HTTP` guard.
- **Dependencies:** forward declarations only.
- **Integration role:** Entry point for wiring HTTPS setup into connect chain.
- **Risks:** Header guard name (`HEADER_CURL_CF_HTTP_H`) is broader/ambiguous but functional.
- **Study notes:** Follow callers of `Curl_cf_https_setup()` in connection bootstrap paths.

## FILE: `sources/base-system/curl/lib/cf-ip-happy.c`
- **Purpose:** IP-level Happy Eyeballs filter that races connection attempts across addresses/families/transports and selects a winner.
- **Important symbols/config:** `transport_providers[]`, `cf_ip_attempt`, `cf_ip_ballers`, `cf_ip_ballers_run()`, `cf_ip_attempt_restart()`, `cf_ip_happy_ctx`, `Curl_cft_ip_happy`, `cf_ip_happy_insert_after()`, `IP_HE_MAX_CONCURRENT_ATTEMPTS`.
- **Dependencies:** DNS address iteration (`Curl_conn_dns_get_ai`), socket-address conversion (`Curl_socket_addr_from_ai`), subfilter factories (`Curl_cf_tcp_create`, `Curl_cf_udp_create`, `Curl_cf_quic_create`, `Curl_cf_unix_create`), timer/expire APIs.
- **Integration role:** Setup filter in connect chain that manages multiple candidate IP-connect subchains and promotes the first successful one.
- **Risks:** Concurrency/restart logic can cause retry storms if mis-tuned; inconclusive retry path (`CURLE_WEIRD_SERVER_REPLY`) is subtle; max-concurrent pruning may discard potentially winning attempts.
- **Study notes:** Map state transitions `SCFST_INIT/WAITING/DONE` and inspect how error reporting composes proxy/origin context.

## FILE: `sources/base-system/curl/lib/cf-ip-happy.h`
- **Purpose:** API/contract for creating transport-specific IP connect filters used by Happy Eyeballs.
- **Important symbols/config:** `typedef cf_ip_connect_create(...)`, `cf_ip_happy_insert_after()`, `extern Curl_cft_ip_happy`.
- **Dependencies:** forward types for connection/filter/socket address objects.
- **Integration role:** Defines factory signature used by transport providers and Happy Eyeballs orchestration.
- **Risks:** Implementers of `cf_ip_connect_create` must honor non-blocking and “single supplied address only” contract.
- **Study notes:** Use this as interface spec before reading each transport filter implementation.

## FILE: `sources/base-system/curl/lib/cf-socket.c`
- **Purpose:** Core socket cfilters for TCP/UDP/UNIX/connect-accept lifecycle, socket option tuning, send/recv, and low-level connect state.
- **Important symbols/config:** `cf_socket_ctx`, `Curl_cft_tcp`, `Curl_cft_udp`, `Curl_cft_unix`, `Curl_cft_tcp_accept`; creators `Curl_cf_tcp_create/udp_create/unix_create`; helpers `Curl_socket_addr_from_ai`, `Curl_socket_open/close`, `bindlocal`, `cf_tcp_connect`, `cf_udp_connect`, `cf_socket_query`.
- **Dependencies:** platform socket APIs, curl callbacks (`fopensocket`, `fsockopt`, `fclosesocket`), poll/select wrappers, tracing, progress timers, transport constants.
- **Integration role:** Provides `CF_TYPE_IP_CONNECT` concrete implementations used by Happy Eyeballs and general connection setup; exposes query data (socket, timers, IP info, transport, remote addr).
- **Risks:** Heavy platform-specific branches (Windows keepalive/TFO, Linux QUIC options, SO_NOSIGPIPE, bind semantics) increase regression surface; non-blocking connect/error mapping correctness is critical; callback behaviors can override normal assumptions.
- **Study notes:** Track `cf_socket_open()` + `cf_tcp_connect()` path first, then QUIC/UDP branch; query interface is central for upper filters.

## FILE: `sources/base-system/curl/lib/cf-socket.h`
- **Purpose:** Public declarations for socket filters and socket/address helpers.
- **Important symbols/config:** `struct Curl_sockaddr_ex`, create APIs for TCP/UDP/UNIX filters, listen/accept APIs, `Curl_cf_socket_peek()`, transport conversion helper declarations.
- **Dependencies:** `sockaddr.h`, forward declarations of core types.
- **Integration role:** Interface boundary between generic connection orchestration and concrete socket-layer filters.
- **Risks:** ABI-sensitive `Curl_sockaddr_ex` layout must stay aligned with callback expectations.
- **Study notes:** Good reference for which operations are intended to be reused externally in libcurl internals.

## FILE: `sources/base-system/curl/lib/cfilters.c`
- **Purpose:** Generic connection-filter framework implementation: chain lifecycle, connect loop, send/recv forwarding, pollset integration, control/query dispatch.
- **Important symbols/config:** default ops (`Curl_cf_def_*`), chain mutators (`Curl_conn_cf_add/insert_after/discard*`), high-level connect (`Curl_conn_connect`), query helpers (`Curl_conn_cf_get_socket`, `Curl_conn_cf_get_ip_info`, `Curl_conn_get_alpn_negotiated`), event fanout (`cf_cntrl_all`), setup-filter removal.
- **Dependencies:** `cfilters.h` contracts, progress/timer, pollset machinery, tracing, connection model in `connectdata`.
- **Integration role:** Central orchestration glue that all filter implementations rely on; defines when setup filters are removed and how connection stats are harvested.
- **Risks:** Any bug here affects all transports/protocols; connect loop interplay with poll/flush can busy-loop if pollset semantics are wrong.
- **Study notes:** `Curl_conn_connect()` is the key control loop; read with `cfilters.h` for event/query semantics.

## FILE: `sources/base-system/curl/lib/cfilters.h`
- **Purpose:** Core cfilter abstraction contract (callbacks, flags, queries, events, helpers).
- **Important symbols/config:** `Curl_cftype`, `Curl_cfilter`, `CF_TYPE_*` flags, `CF_CTRL_*` events, `CF_QUERY_*` query IDs, API surface for chain manipulation/connect/io/control, `CF_DATA_*` nested-call context macros.
- **Dependencies:** core curl timing/types; no platform specifics.
- **Integration role:** Architectural backbone enabling composable connection stacks (IP, TLS, proxy, HTTP multiplexer, setup filters).
- **Risks:** Contract drift between header docs and implementations can break subtle invariants (e.g., “MUST NOT chain calls to next” for some callbacks).
- **Study notes:** Treat as protocol spec for implementing new filters; query/event semantics are the most important part.

## FILE: `sources/base-system/curl/lib/config-mac.h`
- **Purpose:** Hand-crafted legacy config for “Mac OS 9” build profile.
- **Important symbols/config:** `CURL_OS "mac"`, many `HAVE_*` feature macros, `USE_MANUAL`, `CURL_DISABLE_LDAP`, recv/send typedef macros.
- **Dependencies:** Classic Mac headers (`ConditionalMacros.h`) and compile-time feature checks.
- **Integration role:** Replaces autoconf-generated config for that target.
- **Risks:** Legacy/statically curated values may diverge from modern toolchains or libraries.
- **Study notes:** Historical/compat layer; mostly compile-time plumbing.

## FILE: `sources/base-system/curl/lib/config-os400.h`
- **Purpose:** Hand-crafted OS/400 platform configuration with extensive feature/type definitions.
- **Important symbols/config:** `CURL_CA_BUNDLE` default keyring path, `CURL_OS "OS/400"`, `USE_IPV6`, `USE_UNIX_SOCKETS`, socket recv/send type macros, OS/400-specific defines (`USE_OS400CRYPTO`, `__ptr128`, etc.).
- **Dependencies:** OS/400 system headers/libraries and compiler behavior.
- **Integration role:** Target-specific compile contract replacing generated config.
- **Risks:** Large macro surface area increases chance of stale assumptions; platform-specific compiler pragmas/defines can affect portability.
- **Study notes:** Useful when debugging OS/400-only build/runtime issues (especially TLS/LDAP/GSS and socket ABI typing).

## FILE: `sources/base-system/curl/lib/config-riscos.h`
- **Purpose:** Hand-crafted RISC OS configuration header.
- **Important symbols/config:** `CURL_OS "ARM-RISC OS"`, `USE_MANUAL`, selected `HAVE_*` sockets/time/getaddrinfo macros, `CURL_DISABLE_LDAP`, recv/send signatures.
- **Dependencies:** RISC OS libc/network capabilities.
- **Integration role:** Platform compile profile where autoconf is not used.
- **Risks:** Minimal/statically maintained macros may lag real environment behavior.
- **Study notes:** Primarily build-compat metadata, not runtime logic.

## FILE: `sources/base-system/curl/lib/config-win32.h`
- **Purpose:** Hand-crafted Windows configuration for headers/functions/types/features.
- **Important symbols/config:** `HAVE_*` WinSock/time/type macros, `USE_RESOLV_THREADED` default (unless overridden), LDAP/crypto (`USE_WIN32_LDAP`, `USE_WIN32_CRYPTO`), `USE_UNIX_SOCKETS`, `CURL_OS` per arch, `ssize_t` compatibility.
- **Dependencies:** Win32/WinSock/MSVC or MinGW toolchains and SDK version behavior.
- **Integration role:** Central compile-time feature switchboard for Windows builds.
- **Risks:** Conditional defaults (threaded resolver, time_t size, SDK feature gates) can create variant behavior across compilers/targets.
- **Study notes:** Cross-check with runtime branches in `cf-socket.c` when diagnosing Windows networking behavior.

## FILE: `sources/base-system/curl/lib/conncache.c`
- **Purpose:** Connection pool/cache implementation: bundle-by-destination storage, limits enforcement, pruning, and connection lifecycle handoff to shutdown subsystem.
- **Important symbols/config:** `struct cpool`, `struct cpool_bundle`, lock macros `CPOOL_LOCK/UNLOCK`, add/remove (`Curl_cpool_add`, `cpool_remove_conn`), limits (`Curl_cpool_check_limits`), idle handling (`Curl_cpool_conn_now_idle`), prune/upkeep (`Curl_cpool_prune_dead`, `Curl_cpool_upkeep`), termination (`Curl_conn_terminate`).
- **Dependencies:** hash/list containers, shutdown manager (`cshutdn`), share locks, connection liveness checks, multi handle settings (`max_host_connections`, `max_total_connections`, `maxconnects`).
- **Integration role:** Governs connection reuse and eviction across easy/multi/share scopes; crucial for performance, limits, and graceful close behavior.
- **Risks:** Locking correctness is critical (callbacks may run under lock); interaction with shutdown queue and in-use detection can cause leaks or premature closes if wrong.
- **Study notes:** Understand pool instance selection (`share` vs `multi_easy` vs `multi`) first, then follow termination path (`Curl_conn_terminate` -> shutdown/close).

