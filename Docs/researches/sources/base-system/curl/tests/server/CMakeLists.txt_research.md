# Research: sources/base-system/curl/tests/server/CMakeLists.txt

Source group: `group-001397-2f033bc40af6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/curl/tests/server/.checksrc`
- **Purpose:** Local `checksrc` override for this test-server subtree.
- **Important symbols/config:** `allowfunc` whitelist permits specific libc/socket/logging calls (`socket`, `send`, `recv`, `malloc`, `fprintf`, etc.).
- **Dependencies:** Consumed by curl’s `scripts/checksrc.pl`.
- **Integration role:** Prevents style/lint noise for intentionally low-level server test code.
- **Risks:** Whitelisting can hide accidental overuse of fragile APIs if list grows loosely.
- **Study notes:** Keep this in sync with actual justified exceptions only.

### `sources/base-system/curl/tests/server/.gitignore`
- **Purpose:** Ignore generated server bundle artifacts.
- **Important symbols/config:** Ignores `servers` binary and generated `servers.c`.
- **Dependencies:** Git only.
- **Integration role:** Keeps generated unity build output out of source control.
- **Risks:** If generation changes names, ignore rules may become stale.
- **Study notes:** Cross-check with `BUNDLE = servers` in `Makefile.inc`.

### `sources/base-system/curl/tests/server/CMakeLists.txt`
- **Purpose:** CMake build for test server bundle executable.
- **Important symbols/config:** Uses `curl_transform_makefile_inc`, `mk-unity.pl`, `_CURL_TESTS_CONCAT`, `BUNDLE`, `TESTS_C`, `CURL_NETWORK_AND_TIME_LIBS`.
- **Dependencies:** Perl script `scripts/mk-unity.pl`, generated `Makefile.inc.cmake`, lib/src include dirs.
- **Integration role:** Produces single bundled test binary and optional clang-tidy target.
- **Risks:** Unity generation can mask per-file include/order issues; concat vs non-concat paths differ.
- **Study notes:** Understand `--include ... --test ...` merge model; behavior mirrors autotools path.

### `sources/base-system/curl/tests/server/Makefile.am`
- **Purpose:** Autotools build recipe for same server bundle.
- **Important symbols/config:** `AM_CPPFLAGS`, `include Makefile.inc`, `$(BUNDLE).c` generation via `mk-unity.pl`, `checksrc` target.
- **Dependencies:** Automake, Perl scripts, `CURL_NETWORK_AND_TIME_LIBS`.
- **Integration role:** Legacy/parallel build path to CMake; enforces source checks outside CI-disabled mode.
- **Risks:** Divergence from CMake behavior if one side changes include lists or generation flags.
- **Study notes:** `LIBS = $(BLANK_AT_MAKETIME)` intentionally prevents global LIBS pollution.

### `sources/base-system/curl/tests/server/Makefile.inc`
- **Purpose:** Shared manifest of bundle name and source lists.
- **Important symbols/config:** `BUNDLE=servers`, `FIRST_C/H`, `UTILS_C`, `CURLX_C`, `TOOLX_C`, `TESTS_C`.
- **Dependencies:** Included by both CMake and Automake flows.
- **Integration role:** Single source of truth for which server/test helper files are bundled.
- **Risks:** Path fragility (`../../lib/...`, `../../src/...`) and omission errors when adding new server files.
- **Study notes:** This file is the quickest map of server test surface area.

### `sources/base-system/curl/tests/server/dnsd.c`
- **Purpose:** UDP DNS test daemon serving controlled A/AAAA/HTTPS responses.
- **Important symbols/config:** `read_instructions()` parses `dnsd.cmd`; supports `A:`, `AAAA:`, `HTTPS:`, `Delay-*`; response queue (`struct resp`) supports delayed sends.
- **Dependencies:** `first.h` globals/utilities, curlx parsers/time/net wrappers, socket APIs.
- **Integration role:** Enables deterministic DNS behavior and timing anomalies for resolver-related curl tests.
- **Risks:** Manual DNS parsing/packing is error-prone; fixed-size buffers (`qbuf[256]`, blob limits) can truncate/skip scenarios; instruction-file race/timing effects.
- **Study notes:** Key flow is `recvfrom -> store_incoming -> create_resp -> queue_resp/send_resp_queue`.

### `sources/base-system/curl/tests/server/first.c`
- **Purpose:** Common program entry dispatcher for bundled test servers.
- **Important symbols/config:** Looks up `argv[1]` in `s_entries[]`, calls matching `entry_func_t`.
- **Dependencies:** `first.h` declarations; generated/linked `s_entries` table from bundled sources.
- **Integration role:** One executable multiplexes many server implementations by subcommand.
- **Risks:** Missing/misaligned `s_entries` entry breaks discoverability at runtime.
- **Study notes:** Return code `99` specifically signals unknown test server name.

### `sources/base-system/curl/tests/server/first.h`
- **Purpose:** Shared portability/config header for all server test programs.
- **Important symbols/config:** `CURL_STATICLIB`, `WITHOUT_LIBCURL`, global runtime vars (`pidname`, `logdir`, `ipv_inuse`, `server_port`, etc.), utility declarations.
- **Dependencies:** `curl_setup.h`, many `curlx/*` helpers, platform socket/signal headers.
- **Integration role:** Centralizes platform abstraction and shared globals/functions used across server daemons.
- **Risks:** File-scope `static` globals in header create per-translation-unit copies; easy to misunderstand shared-state semantics.
- **Study notes:** This is the contract surface for nearly every test server source.

### `sources/base-system/curl/tests/server/getpart.c`
- **Purpose:** Extracts `<main>/<sub>` sections from curl XML-like test files, optionally base64-decoding.
- **Important symbols/config:** `getpart()`, parser state machine (`STATE_*`), attributes handling (`base64=`, `nonewline=`), dynamic line/data buffering.
- **Dependencies:** `curlx_base64_decode`, `curlx_strcopy`, stdio/memory.
- **Integration role:** Core fixture loader used by multiple servers to fetch scripted reply payloads and commands.
- **Risks:** Custom parser is tolerant but simplistic; malformed tags/attributes can produce subtle behavior; OOM handling is manual.
- **Study notes:** Understand `appenddata` + `decodedata` lifecycle; caller must free `outbuf`.

### `sources/base-system/curl/tests/server/mqttd.c`
- **Purpose:** Minimal MQTT test server for scripted protocol-valid and malformed interactions.
- **Important symbols/config:** `mqttd_getconfig()` reads `mqttd.config`; toggles include `short_publish`, `PINGRESP-as-CONNACK`, `DISCONNECT-malformed`, `excessive-remaining`, etc.
- **Dependencies:** `first.h` utilities, `getpart()` for test payloads, socket read/write helpers.
- **Integration role:** Exercises curl MQTT client behavior across handshake, subscribe/publish, and protocol edge cases.
- **Risks:** Partial protocol implementation; some bounds checks are tight but manual; malformed-mode behaviors can mask unrelated failures if config leaks.
- **Study notes:** Control plane is config file per client connect; data plane is CONNECT/SUBSCRIBE/PUBLISH handlers.

### `sources/base-system/curl/tests/server/resolve.c`
- **Purpose:** Standalone resolver probe using system resolver APIs (not libcurl resolver path).
- **Important symbols/config:** CLI `--ipv4/--ipv6`; `getaddrinfo` path when IPv6 resolver support exists, fallback `gethostbyname`.
- **Dependencies:** system DNS stack, socket APIs, compile-time `CURLRES_IPV6`.
- **Integration role:** Gating/check utility for test environments needing known-resolvable hostnames.
- **Risks:** Environment-dependent behavior (local DNS/network policy) can cause non-deterministic test gating.
- **Study notes:** Exit status is boolean success/failure; output explicitly states failed resolution.

### `sources/base-system/curl/tests/server/rtspd.c`
- **Purpose:** RTSP/HTTP hybrid test server with scripted replies, auth negotiation hooks, pipelining, and RTP interleaving support.
- **Important symbols/config:** `rtspd_httprequest`, `rtspd_ProcessRequest`, `rtspd_get_request`, `rtspd_send_doc`, commands in `<reply><servercmd>` (`idle`, `stream`, `pipe`, `skip`, `rtp`).
- **Dependencies:** `getpart()` test file extraction, socket APIs, optional `TCP_NODELAY`.
- **Integration role:** Major protocol torture harness for curl RTSP/HTTP behavior, persistence/auth/body framing scenarios.
- **Risks:** Very large manual request buffer and ad hoc parsing logic; many state flags can interact unexpectedly; command-driven behavior increases test complexity.
- **Study notes:** Track `testno/partno` derivation and special doc numbers (`QUIT`, `404`, `CONNECT`) to follow control flow.

### `sources/base-system/curl/tests/server/sockfilt.c`
- **Purpose:** Socket filter bridge between test harness stdin/stdout protocol and TCP sockets (active or passive mode).
- **Important symbols/config:** command protocol (`PING`, `PORT`, `DATA`, `DISC`, `QUIT`), `juggle()` event loop, Windows-specific `select_ws` compatibility layer.
- **Dependencies:** platform I/O/socket APIs, signal handling, `sockdaemon`.
- **Integration role:** Infrastructure component used by other test scripts (not protocol-specific server), especially FTP-related transport orchestration.
- **Risks:** Complex cross-platform select emulation on Windows; handshake desync (`DISC/ACKD`) can deadlock harness interactions.
- **Study notes:** Read stdin/stdout framing carefully; this file defines the control-plane wire protocol for harness communication.

### `sources/base-system/curl/tests/server/socksd.c`
- **Purpose:** SOCKS4/SOCKS5 proxy test daemon with configurable auth/method/response behavior and backend tunneling.
- **Important symbols/config:** `socksd_getconfig()` from `socksd.config`; supports method selection, username/password auth, backend override, connect reply codes.
- **Dependencies:** `first.h` socket helpers, per-client tunnel loop, optional Unix socket mode.
- **Integration role:** Enables deterministic SOCKS handshake and tunneling tests for curl proxy code paths.
- **Risks:** Limited to small client slots (`struct perclient c[2]`); SOCKS parsing is manual; malformed config/requests can cause abrupt disconnects by design.
- **Study notes:** Flow is `accept -> sockit(handshake) -> tunnel(client<->backend)`; request logging to `reqlogfile` helps diagnose ATYP/address parsing.

