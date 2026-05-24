# Research: sources/base-system/curl/lib/hostip4.c

Source group: `group-001338-a43d3492dfa3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/curl/lib/hostip.c`
- **Purpose:** Core DNS resolution orchestrator for libcurl, shared by sync/async backends, with cache integration, localhost/IP shortcuts, DoH path, timeout handling, and async lifecycle management.
- **Important symbols/configuration:** `Curl_resolv()`, `Curl_resolv_blocking()`, `hostip_resolv[_start]()`, `Curl_resolv_dns_queries()`, `Curl_probeipv6()`, `Curl_resolv_take_result()`, `CURL_DNSQ_*`, `CURL_TIMEOUT_RESOLVE_MS`, `.onion` hard-fail, `USE_CURL_ASYNC`, `USE_ALARM_TIMEOUT`, `CURL_DISABLE_DOH`.
- **Dependencies:** `dnscache`, async resolver API (`Curl_async_*`), DoH (`Curl_doh*`), multi/easy state (`Curl_multi`, `Curl_easy`), address helpers (`Curl_str2addr`, `Curl_unix2addr`), tracing/progress.
- **Integration role:** Entry point for hostname resolution used before connect; feeds DNS cache, supports polling for async resolves, and exposes per-resolve status/answers for higher layers.
- **Risks:** SIGALRM longjmp path is explicitly non-thread-safe and portability-fragile; negative DNS caching can prolong failures; many compile-time branches make behavior vary significantly by build.
- **Study notes:** Read with `dnscache.c`, `asyn-ares.c`/`asyn-thread.c`, `doh.c`, and connect flow to understand full resolve-to-connect timeline.

### `sources/base-system/curl/lib/hostip.h`
- **Purpose:** Public internal contract for resolver subsystem (query bitmasks, resolver entrypoints, async control API, sync resolver hook).
- **Important symbols/configuration:** `CURL_DNSQ_A/AAAA/HTTPS`, `CURL_DNSQ_IP()`, `Curl_resolv()`, `Curl_resolv_blocking()`, async helpers (`Curl_resolv_pollset`, `Curl_resolv_has_answers`, `Curl_resolv_get_ai`), `CURL_TIMEOUT_RESOLVE_MS`.
- **Dependencies:** `curl_setup.h`, timing types, forward declarations for easy/multi/DNS peer structures.
- **Integration role:** Compile-time switchboard: async-enabled declarations vs no-op/constant macros when async is disabled.
- **Risks:** Macro stubs in non-async builds can hide logic differences; callers must handle both `CURLE_OK` and `CURLE_AGAIN` correctly.
- **Study notes:** Cross-check all call sites for assumptions on async availability and `resolv_id` lifetime.

### `sources/base-system/curl/lib/hostip4.c`
- **Purpose:** IPv4-specific resolver implementation, especially legacy/thread-safe name lookup fallback logic.
- **Important symbols/configuration:** `Curl_sync_getaddrinfo()` (IPv4 sync path), `Curl_ipv4_resolve_r()`, `CURLRES_IPV4`, `CURLRES_SYNCH`, `HAVE_GETADDRINFO_THREADSAFE`, `HAVE_GETHOSTBYNAME_R_{3,5,6}`.
- **Dependencies:** system resolver APIs (`getaddrinfo`, `gethostbyname_r`, `gethostbyname`), conversion helper `Curl_he2ai()`.
- **Integration role:** Supplies IPv4 address info for both sync and some async-threaded builds when not using c-ares.
- **Risks:** Legacy `gethostbyname_r` variants are brittle/platform-specific; buffer-size/errno semantics differ across libc versions; fallback to non-`_r` APIs can be thread-safety sensitive.
- **Study notes:** Verify platform config defines from build system; behavior is heavily autotools/config-header dependent.

### `sources/base-system/curl/lib/hostip6.c`
- **Purpose:** IPv6-capable synchronous resolver path via `getaddrinfo`.
- **Important symbols/configuration:** `Curl_sync_getaddrinfo()`, `CURLRES_IPV6`, `dns_queries` controls `PF_INET` vs `PF_UNSPEC`, `transport` controls stream/datagram socket type, optional `AI_NUMERICHOST`.
- **Dependencies:** `Curl_getaddrinfo_ex`, address parsing (`curlx_inet_pton`), `Curl_addrinfo_set_port`.
- **Integration role:** Default sync resolver for IPv6-enabled builds, handling both A and AAAA depending on query mask.
- **Risks:** Platform-specific resolver behavior (notably numeric-host handling and synthesized v6 behavior); `getaddrinfo` failure only logged, upstream decides retry/fail policy.
- **Study notes:** Compare with `hostip.c` decision logic for when AAAA is requested/allowed.

### `sources/base-system/curl/lib/hsts.c`
- **Purpose:** HSTS cache engine: parse `Strict-Transport-Security`, store/update/expire entries, load/save from file and callbacks, and query applicability.
- **Important symbols/configuration:** `Curl_hsts_parse()`, `hsts_check()`, `Curl_hsts_save()`, `Curl_hsts_loadfile[s]()`, `MAX_HSTS_*`, `UNLIMITED`, `MAX_HSTS_ENTRIES`.
- **Dependencies:** linked-list container, file helpers (`Curl_fopen`, `Curl_get_line`), date parsing (`Curl_getdate_capped`), share locks for thread-safe shared cache usage.
- **Integration role:** Consumed by HTTP header parsing (`Strict-Transport-Security`) and by connection policy decisions (`Curl_hsts_applies`).
- **Risks:** Linear scans over list (O(n)) for lookup/update; invalid input lines are mostly ignored (lenient parsing); host normalization relies on caller input shape.
- **Study notes:** Pair with HTTP response parsing path to see exactly when entries are learned and persisted.

### `sources/base-system/curl/lib/hsts.h`
- **Purpose:** HSTS data model and API declarations.
- **Important symbols/configuration:** `struct stsentry`, `struct hsts`, `MAX_HSTS_ENTRIES`, load/save/parse/query APIs, feature-off stub macros.
- **Dependencies:** `llist`, `Curl_peer`, global feature flags (`CURL_DISABLE_HTTP`, `CURL_DISABLE_HSTS`).
- **Integration role:** Shared interface between HTTP module and persistent/cache management code.
- **Risks:** Feature-disabled macros become no-ops, so callers must not depend on side effects in disabled builds.
- **Study notes:** Useful starting point for understanding memory ownership (`Curl_hsts_cleanup`) and cache limits.

### `sources/base-system/curl/lib/http.c`
- **Purpose:** Main HTTP protocol engine: request construction, auth negotiation, redirect handling, header parsing, response state machine, and request/response object helpers (including HTTP/2 header transformation).
- **Important symbols/configuration:** `Curl_http()`, `Curl_http_done()`, `Curl_http_follow()`, `Curl_http_output_auth()`, `Curl_http_input_auth()`, `Curl_http_write_resp[_hds|_hd]()`, `Curl_http_req_to_h2()`, `EXPECT_100_THRESHOLD`, `MAX_HTTP_RESP_HEADER_SIZE`.
- **Dependencies:** broad set: auth backends (NTLM/Negotiate/Digest/Bearer/AWS), cookies, HSTS, Alt-Svc, HTTP/2/3, websocket upgrade, content decoding, URL parser, connection filters, progress/timers.
- **Integration role:** Central glue between transfer engine and protocol-specific behaviors; also normalizes headers for H2 and manages 1xx/redirect/auth retry flows.
- **Risks:** Very stateful and compile-flag dependent; subtle interactions among auth, rewind, and early error responses; permissive/compat paths (e.g., HTTP/0.9 acceptance, folded headers handling) need careful security review.
- **Study notes:** Track control flow across `Curl_http` → send → `Curl_http_write_resp_hds` → `http_on_response`; then inspect `http2.c`/`cfilters` for upgrade/multiplex consequences.

### `sources/base-system/curl/lib/http.h`
- **Purpose:** HTTP subsystem interface and shared constants/types.
- **Important symbols/configuration:** `Curl_HttpReq`, HTTP major bitmasks (`CURL_HTTP_V1x/V2x/V3x`), `struct http_negotiation`, request/response helper structs (`httpreq`, `http_resp`), core APIs used by transfer engine.
- **Dependencies:** dynamic header container (`dynhds`), buffer queues, protocol-level types.
- **Integration role:** Contract layer used by HTTP core plus other modules needing HTTP request/response representations or helper utilities.
- **Risks:** Behavior varies under feature flags (`CURL_DISABLE_HTTP` etc.); header size/threshold constants directly impact robustness and compatibility.
- **Study notes:** Good map of externally used HTTP internals before deep-diving into `http.c`.

### `sources/base-system/curl/lib/http1.c`
- **Purpose:** HTTP/1 request parser/emitter utility for incremental parsing and serialization of request head (start-line + headers).
- **Important symbols/configuration:** `Curl_h1_req_parse_init/free/read()`, `start_req()`, `H1_PARSE_OPT_STRICT`, `H1_MAX_URL_LEN`, `Curl_h1_req_write_head()`.
- **Dependencies:** `httpreq` constructors (`Curl_http_req_make/make2`), `Curl_dynhds_h1_add_line`, URL API (`curl_url_*`), dynamic buffers.
- **Integration role:** Reusable parser for components that need to interpret raw HTTP/1 request bytes and convert to structured `httpreq`.
- **Risks:** Strict/non-strict mode meaningfully changes acceptance; parsing of target forms is nuanced (origin/absolute/authority/asterisk), so edge-case fuzzing is valuable.
- **Study notes:** Focus on `start_req()` target-form inference and buffering behavior across partial lines.

### `sources/base-system/curl/lib/http1.h`
- **Purpose:** Declarations for HTTP/1 request parser utilities.
- **Important symbols/configuration:** `struct h1_req_parser`, `H1_PARSE_OPT_*`, `H1_PARSE_DEFAULT_MAX_LINE_LEN`, parse/read/write APIs.
- **Dependencies:** `http.h`, `bufq.h`, feature gating via `CURL_DISABLE_HTTP`.
- **Integration role:** Public internal header enabling other modules to instantiate parser state and consume streamed request bytes.
- **Risks:** Parser state is mutable and incremental; misuse of lifecycle (`init/free`) or line length limits can cause malformed handling or excessive buffering.
- **Study notes:** Confirm caller contracts on `pnread`, repeated `CURLE_OK` with partial input, and final `done` state semantics.

