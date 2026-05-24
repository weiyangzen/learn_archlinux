# Research: sources/base-system/curl/lib/Makefile.soname

Source group: `group-001332-d6fcefc30253`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/curl/lib/.gitignore](/home/sansha/Github/learn_archlinux/sources/base-system/curl/lib/.gitignore)
- **Purpose:** Ignore generated build artifacts in `lib/` across CMake/test workflows.
- **Key symbols/config:** Entries include generated config headers, soname CMake include, version script output, unity source, and `unitprotos.h`.
- **Dependencies:** Tied to generators in `CMakeLists.txt`, `Makefile.soname`, and Perl helper scripts.
- **Integration role:** Keeps source tree clean when building/tests generate files in-place.
- **Risks / study notes:** If generation paths change and ignore list is stale, repo gets noisy with accidental tracked artifacts.

### [sources/base-system/curl/lib/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/base-system/curl/lib/CMakeLists.txt)
- **Purpose:** Main CMake build recipe for libcurl static/shared libs, test-only `curlu`, symbol/versioning, and install/export.
- **Key symbols/config:** `LIBCURL_OUTPUT_NAME`, `IMPORT_LIB_SUFFIX`, `STATIC_LIB_SUFFIX`, `SHARE_LIB_OBJECT`, `CURL_LIBCURL_SOVERSION`, `CURL_LIBCURL_VERSIONED_SYMBOLS`.
- **Dependencies:** `Makefile.inc`/`Makefile.soname` transformed via `curl_transform_makefile_inc`; Perl scripts for `unitprotos.h` and `easyoptions.c`; linker capabilities checks.
- **Integration role:** Central build orchestration across platforms (Windows import-lib collisions, PIC/LTO/symbol hiding, coverage/analyzer/clang-tidy toggles).
- **Risks / study notes:** Complex option matrix can create naming collisions or ABI/export mismatches; pay attention to Windows `_imp` logic and version-script support detection.

### [sources/base-system/curl/lib/Makefile.am](/home/sansha/Github/learn_archlinux/sources/base-system/curl/lib/Makefile.am)
- **Purpose:** Autotools build definition for `libcurl.la` and optional unit-test library `libcurlu.la`.
- **Key symbols/config:** `AM_CPPFLAGS`, `CFLAGS += @CURL_CFLAG_EXTRAS@`, unity build toggle `USE_UNITY`, symbol/versioning flags, `UNITPROTOS` generation.
- **Dependencies:** Includes `Makefile.inc` and optionally `Makefile.soname`; uses Perl scripts (`checksrc.pl`, `extract-unit-protos`, `optiontable.pl`) and optional `windres`.
- **Integration role:** Parity path to CMake for packaging/build ecosystems using autotools/libtool.
- **Risks / study notes:** Divergence risk vs CMake behavior; response-body handling of build flags (versioned symbols/hiding) must stay synchronized across systems.

### [sources/base-system/curl/lib/Makefile.inc](/home/sansha/Github/learn_archlinux/sources/base-system/curl/lib/Makefile.inc)
- **Purpose:** Canonical source/header manifest shared by CMake and autotools.
- **Key symbols/config:** `LIB_*_CFILES`, `LIB_*_HFILES`, `CSOURCES`, `HHEADERS`, `LIB_RCFILES`.
- **Dependencies:** Consumed by `Makefile.am` directly and CMake through transformation helper.
- **Integration role:** Single source-of-truth for what compiles into libcurl.
- **Risks / study notes:** Any omission/misclassification here causes backend build skew or missing symbols.

### [sources/base-system/curl/lib/Makefile.soname](/home/sansha/Github/learn_archlinux/sources/base-system/curl/lib/Makefile.soname)
- **Purpose:** Defines ABI version triplet and libtool `-version-info` policy.
- **Key symbols/config:** `VERSIONCHANGE=12`, `VERSIONADD=0`, `VERSIONDEL=8`, `VERSIONINFO`.
- **Dependencies:** Included by autotools and transformed/included by CMake.
- **Integration role:** Drives shared library SONAME/version semantics.
- **Risks / study notes:** Wrong increments can break ABI compatibility or downstream dynamic linking expectations.

### [sources/base-system/curl/lib/altsvc.c](/home/sansha/Github/learn_archlinux/sources/base-system/curl/lib/altsvc.c)
- **Purpose:** Implements Alt-Svc cache parse/load/save/lookup and header parsing per RFC 7838.
- **Key symbols/config:** `MAX_ALTSVC_*` bounds, `Curl_altsvc_*` API, debug `CURL_TIME` override, list eviction at `MAX_ALTSVC_ENTRIES`.
- **Dependencies:** `llist`, file I/O wrappers, `parsedate`, `strparse`, ALPN mapping, DNS/connect-time integrations.
- **Integration role:** Enables protocol/host/port alternatives (notably HTTP/2/3 upgrades) with persistence.
- **Risks / study notes:** Parser intentionally tolerant; invalid entries silently skipped. Cache mutation and expiry pruning happen during lookups; review for edge cases in malformed headers and mixed IPv6/bracket forms.

### [sources/base-system/curl/lib/altsvc.h](/home/sansha/Github/learn_archlinux/sources/base-system/curl/lib/altsvc.h)
- **Purpose:** Declares Alt-Svc data structures and API; provides no-op macros when feature disabled.
- **Key symbols/config:** `MAX_ALTSVC_ENTRIES`, `struct altsvc`, `struct altsvcinfo`, `Curl_altsvc_parse/lookup/save/load`.
- **Dependencies:** `curl_setup.h`, `llist.h`, compile guards `!CURL_DISABLE_HTTP && !CURL_DISABLE_ALTSVC`.
- **Integration role:** Contract between transfer logic and Alt-Svc subsystem.
- **Risks / study notes:** Callers must honor feature guards and pointer lifetime around cached entries.

### [sources/base-system/curl/lib/amigaos.c](/home/sansha/Github/learn_archlinux/sources/base-system/curl/lib/amigaos.c)
- **Purpose:** Amiga-specific socket/resolver initialization and compatibility shims (OS4 and OS3 variants).
- **Key symbols/config:** `Curl_amiga_init/cleanup`, optional `Curl_ipv4_resolve_r` replacement under `CURLRES_AMIGA`, `Curl_amiga_select` for AmiSSL.
- **Dependencies:** Amiga socket libraries/interfaces (`bsdsocket.library`, tags APIs), resolver/threaded settings, host lookup helpers.
- **Integration role:** Platform adaptation layer so core networking/resolver code works on Amiga toolchains/stacks.
- **Risks / study notes:** Runtime feature detection and thread-safety fallbacks are delicate; library/interface lifecycle errors can leak or crash.

### [sources/base-system/curl/lib/amigaos.h](/home/sansha/Github/learn_archlinux/sources/base-system/curl/lib/amigaos.h)
- **Purpose:** Public internal header for Amiga init/cleanup hooks with stub macros when not applicable.
- **Key symbols/config:** Compile condition `__AMIGA__ && HAVE_PROTO_BSDSOCKET_H && (!USE_AMISSL || __amigaos4__)`.
- **Dependencies:** `curl_setup.h`.
- **Integration role:** Lets generic startup code call Amiga hooks unconditionally.
- **Risks / study notes:** Mis-set compile flags can accidentally disable required setup.

### [sources/base-system/curl/lib/arpa_telnet.h](/home/sansha/Github/learn_archlinux/sources/base-system/curl/lib/arpa_telnet.h)
- **Purpose:** Telnet protocol constants and debug string tables.
- **Key symbols/config:** `CURL_TELOPT_*`, `CURL_IAC` command bytes, `CURL_TELCMD_*`, validation macros.
- **Dependencies:** Active only when `!CURL_DISABLE_TELNET`; optional verbose tables behind `CURLVERBOSE`.
- **Integration role:** Shared symbolic vocabulary for telnet state machine/negotiation code.
- **Risks / study notes:** Index safety depends on `*_OK()` macros; incorrect option handling can desync negotiations.

### [sources/base-system/curl/lib/asyn-ares.c](/home/sansha/Github/learn_archlinux/sources/base-system/curl/lib/asyn-ares.c)
- **Purpose:** c-ares backend implementing async resolver API (`asyn.h`) with optional HTTPS RR queries.
- **Key symbols/config:** `Curl_async_*` resolver lifecycle, `CARES_TIMEOUT_PER_ATTEMPT`, per-query callbacks for A/AAAA/HTTPS, DNS option setters.
- **Dependencies:** c-ares (version-gated), resolver cache creation helpers, progress/timer/poll integration, HTTPS RR parser.
- **Integration role:** Non-blocking DNS engine for easy/multi transfers; feeds `Curl_dns_entry`.
- **Risks / study notes:** Channel reset strategy avoids stuck state (not using simple cancel only); care needed for partial result merge and feature-specific error mapping.

### [sources/base-system/curl/lib/asyn-base.c](/home/sansha/Github/learn_archlinux/sources/base-system/curl/lib/asyn-base.c)
- **Purpose:** Shared async resolver utilities (timeouts, c-ares poll/perform helpers, generic shutdown/destroy/failure paths).
- **Key symbols/config:** `Curl_async_timeleft_ms`, `Curl_ares_pollset`, `Curl_ares_timeout_ms`, `Curl_ares_perform`, `Curl_async_failed`.
- **Dependencies:** c-ares when enabled, multi/poll/progress subsystems, DoH cleanup hooks.
- **Integration role:** Common glue used by both ares and threaded backends.
- **Risks / study notes:** Poll/timeout semantics are subtle; wrong handling can starve callbacks or miss resolver timeouts.

### [sources/base-system/curl/lib/asyn-thrdd.c](/home/sansha/Github/learn_archlinux/sources/base-system/curl/lib/asyn-thrdd.c)
- **Purpose:** Thread-queue based async resolver backend; optionally combines HTTPS RR via c-ares.
- **Key symbols/config:** `async_thrdd_item`, queue lifecycle (`Curl_async_thrdd_multi_*`), resolver job processing, completion dispatch, adaptive wait/backoff.
- **Dependencies:** thread queue/pool (`thrdqueue`), address conversion helpers, optional c-ares for HTTPS RR.
- **Integration role:** Async DNS for builds not using full c-ares backend.
- **Risks / study notes:** Matching queued results by `mid/resolv_id` is critical to avoid cross-transfer mixups; cleanup must clear queued stale items.

### [sources/base-system/curl/lib/asyn.h](/home/sansha/Github/learn_archlinux/sources/base-system/curl/lib/asyn.h)
- **Purpose:** Primary internal interface for async resolving backends and shared async state struct.
- **Key symbols/config:** `struct Curl_resolv_async`, backend contexts (`async_ares_ctx` / `async_thrdd_ctx`), API contracts (`getaddrinfo`, `take_result`, `pollset`, `await`).
- **Dependencies:** compile-time backend guards; optional HTTPS RR and DoH fields.
- **Integration role:** Abstraction boundary letting upper resolver/connect code be backend-agnostic.
- **Risks / study notes:** Macro fallbacks in non-async builds can mask call-site assumptions; backend exclusivity enforced by preprocessor error.

### [sources/base-system/curl/lib/bufq.c](/home/sansha/Github/learn_archlinux/sources/base-system/curl/lib/bufq.c)
- **Purpose:** Implements chunked byte-queue with optional shared chunk pool, blocking-style semantics, and reader/writer passthrough helpers.
- **Key symbols/config:** `struct bufq` ops (`write/read/peek/skip/pass/slurp`), options `BUFQ_OPT_SOFT_LIMIT` and `BUFQ_OPT_NO_SPARES`.
- **Dependencies:** memory helpers, queue users in transport/proxy layers.
- **Integration role:** Core buffering primitive for streaming I/O and backpressure management in filters.
- **Risks / study notes:** Correctness depends on offset/chunk pruning invariants; soft-limit mode can exceed nominal memory cap under pressure.

### [sources/base-system/curl/lib/bufq.h](/home/sansha/Github/learn_archlinux/sources/base-system/curl/lib/bufq.h)
- **Purpose:** API/structure definitions and behavioral contract for `bufq` and `bufc_pool`.
- **Key symbols/config:** `buf_chunk`, `bufc_pool`, `bufq`, callback typedefs, option flags.
- **Dependencies:** `curl_setup.h`.
- **Integration role:** Shared interface for components using buffered non-blocking reads/writes.
- **Risks / study notes:** Explicitly non-thread-safe pool sharing; callers must handle `CURLE_AGAIN` semantics consistently.

### [sources/base-system/curl/lib/bufref.c](/home/sansha/Github/learn_archlinux/sources/base-system/curl/lib/bufref.c)
- **Purpose:** Small ownership-aware buffer reference utility with optional destructor.
- **Key symbols/config:** `Curl_bufref_init/set/free`, accessors, `Curl_bufref_memdup0`, debug signature checks.
- **Dependencies:** `curlx_memdup0`, generic allocator/free.
- **Integration role:** Standardizes pointer+length+cleanup handling across components.
- **Risks / study notes:** API expects init-before-use; destructor ownership transfer must be followed strictly to avoid double free/leaks.

### [sources/base-system/curl/lib/bufref.h](/home/sansha/Github/learn_archlinux/sources/base-system/curl/lib/bufref.h)
- **Purpose:** Declares buffer-reference struct and operations.
- **Key symbols/config:** `struct bufref` fields (`dtor`, `ptr`, `len`), `Curl_bufref_dup` helper macro.
- **Dependencies:** None beyond project common headers brought by users.
- **Integration role:** Shared lightweight ownership abstraction for immutable data blobs/strings.
- **Risks / study notes:** `Curl_bufref_dup` assumes string-compatible content; binary buffers require care.

### [sources/base-system/curl/lib/cf-dns.c](/home/sansha/Github/learn_archlinux/sources/base-system/curl/lib/cf-dns.c)
- **Purpose:** Connection filter (`Curl_cft_dns`) that performs DNS resolution in connect pipeline, including async progress and reporting.
- **Key symbols/config:** `cf_dns_ctx`, `cf_dns_start/connect`, `CURL_HEV3_RESOLVE_DELAY_MS`, DNS/HTTPS-RR query/result accessors.
- **Dependencies:** resolver subsystem (`Curl_resolv*`), DNS cache entries, cfilter framework, progress/timers, HTTPS RR helpers.
- **Integration role:** Decouples name resolution from socket connect and enables staged connect behavior (start before full resolve completion).
- **Risks / study notes:** “ready-to-connect before full answers” heuristic can impact address-family preference timing; ensure cleanup path unlinks DNS entries on failed connects.

### [sources/base-system/curl/lib/cf-dns.h](/home/sansha/Github/learn_archlinux/sources/base-system/curl/lib/cf-dns.h)
- **Purpose:** Public internal declarations for DNS filter creation/query helpers.
- **Key symbols/config:** `Curl_cf_dns_add`, `Curl_cf_dns_insert_after`, `Curl_conn_dns_result/get_ai`, HTTPS RR access helpers.
- **Dependencies:** cfilter and resolver-related structs.
- **Integration role:** Entry points for connection setup code and proxy/socks workflows to inject DNS stage.
- **Risks / study notes:** Callers must pass correct `dns_queries/transport` bitmasks to avoid incomplete address data.

### [sources/base-system/curl/lib/cf-h1-proxy.c](/home/sansha/Github/learn_archlinux/sources/base-system/curl/lib/cf-h1-proxy.c)
- **Purpose:** HTTP/1.x proxy CONNECT tunnel filter with state machine for request send, response parse, auth retries, and establishment.
- **Key symbols/config:** `h1_tunnel_state`, `start_CONNECT/send_CONNECT/recv_CONNECT_resp/H1_CONNECT`, folded-header handling, chunked/body-ignore logic for 407 flows.
- **Dependencies:** HTTP request builder/auth handlers, dynbuf/chunk parser, cfilter transport I/O, progress/timeouts.
- **Integration role:** Enables tunneling arbitrary protocols through HTTP proxies in filter chain.
- **Risks / study notes:** Header parsing and proxy-auth retry paths are intricate; connection-close vs reuse decisions after auth challenge are high-risk for regressions.

### [sources/base-system/curl/lib/cf-h1-proxy.h](/home/sansha/Github/learn_archlinux/sources/base-system/curl/lib/cf-h1-proxy.h)
- **Purpose:** Declaration for inserting H1 proxy tunnel filter.
- **Key symbols/config:** `Curl_cf_h1_proxy_insert_after`, `Curl_cft_h1_proxy`.
- **Dependencies:** Active only when proxy+HTTP support enabled.
- **Integration role:** Hook used by connection setup to add CONNECT tunneling over HTTP/1.x.
- **Risks / study notes:** Caller must provide valid destination peer and supported HTTP version (10/11).

### [sources/base-system/curl/lib/cf-h2-proxy.c](/home/sansha/Github/learn_archlinux/sources/base-system/curl/lib/cf-h2-proxy.c)
- **Purpose:** HTTP/2 proxy CONNECT tunnel filter using nghttp2 with buffered ingress/egress and stream-level state handling.
- **Key symbols/config:** `cf_h2_proxy_ctx`, `tunnel_stream`, H2 state machine (`H2_TUNNEL_*`), large window tuning constants, nghttp2 callbacks.
- **Dependencies:** nghttp2, `bufq`, HTTP request conversion to H2 headers, cfilter framework, proxy auth response handling.
- **Integration role:** Multiplexed CONNECT tunnel over H2 proxy connections with flow-control aware send/recv.
- **Risks / study notes:** Complex interplay of nghttp2 windows, outbuf/sendbuf backpressure, and shutdown/GOAWAY handling; subtle deadlock/stall risks if pollset/flush logic regresses.

### [sources/base-system/curl/lib/cf-h2-proxy.h](/home/sansha/Github/learn_archlinux/sources/base-system/curl/lib/cf-h2-proxy.h)
- **Purpose:** Declaration for H2 proxy filter insertion.
- **Key symbols/config:** `Curl_cf_h2_proxy_insert_after`, `Curl_cft_h2_proxy`.
- **Dependencies:** Built only with `USE_NGHTTP2` and proxy support.
- **Integration role:** Entry point to attach H2 CONNECT tunneling into connection filter chain.
- **Risks / study notes:** Compile-time gating is strict; callers should have H2-capable lower transport negotiated before use.

