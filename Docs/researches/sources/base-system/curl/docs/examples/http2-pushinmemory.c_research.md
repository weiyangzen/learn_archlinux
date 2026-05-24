# Research: sources/base-system/curl/docs/examples/http2-pushinmemory.c

Source group: `group-001318-c2efd71def41`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/curl/docs/examples/.checksrc`
- **Purpose:** Local lint policy for example sources checked by curl’s `checksrc.pl`.
- **Important symbols/config:** `allowfunc` whitelist for libc/common functions; `banfunc` for `curl_m*printf` family.
- **Dependencies/integration:** Consumed by curl style tooling during `make checksrc` / debug builds.
- **Risks:** Allows potentially unsafe funcs (`atoi`, `strdup`) in examples; intentional for pedagogical simplicity.
- **Study notes:** Good map of which APIs examples are expected to use vs. avoid.

## `sources/base-system/curl/docs/examples/.gitignore`
- **Purpose:** Ignores built example executables/artifacts.
- **Important symbols/config:** Large explicit filename list matching example program names.
- **Dependencies/integration:** Keeps generated binaries out of git status in this directory.
- **Risks:** Manual list can drift when examples are added/renamed.
- **Study notes:** Closely mirrors `check_PROGRAMS`/`COMPLICATED_*` from `Makefile.inc`.

## `sources/base-system/curl/docs/examples/10-at-a-time.c`
- **Purpose:** Multi interface demo: run many URL downloads concurrently in one thread.
- **Important symbols/config:** `MAX_PARALLEL`, `NUM_URLS`, `add_transfer()`, `curl_multi_perform()`, `curl_multi_info_read()`, `curl_multi_wait()`.
- **Dependencies/integration:** Pure libcurl multi API; standalone sample tied to examples build system.
- **Risks:** Minimal error handling on `curl_multi_*` returns; fake URLs; data discarded.
- **Study notes:** Clean reference for queueing N-at-a-time and replenishing handles as transfers complete.

## `sources/base-system/curl/docs/examples/CMakeLists.txt`
- **Purpose:** CMake build logic for all examples, including conditional dependency-gated examples.
- **Important symbols/config:** `curl_transform_makefile_inc`, `check_PROGRAMS`, `COMPLICATED_MAY_BUILD`, synthetic `curl-examples-build`.
- **Dependencies/integration:** Bridges `Makefile.inc` data into CMake; links examples with `LIB_SELECTED`, network/time libs, optional `CURL_LIBS`.
- **Risks:** Complex target flow (`all` object target, canary target) can be brittle across CMake/compiler variants.
- **Study notes:** Key file for understanding parity between autotools and CMake example builds.

## `sources/base-system/curl/docs/examples/Makefile.am`
- **Purpose:** Autotools rules for compiling/checking example programs.
- **Important symbols/config:** `EXTRA_DIST`, `AM_CPPFLAGS` (`CURL_NO_OLDIES`, optional static/Win defines), `LDADD`, `checksrc` target.
- **Dependencies/integration:** Includes `Makefile.inc`; invokes `scripts/checksrc.pl`.
- **Risks:** `DEBUGBUILD` auto-runs style checks, which can surprise during iterative builds.
- **Study notes:** Establishes include-order rationale to prefer in-tree headers/libs over system-installed curl.

## `sources/base-system/curl/docs/examples/Makefile.example`
- **Purpose:** Minimal user-facing template makefile to compile one example manually.
- **Important symbols/config:** `SRC`, `TARGET`, `CC`, `CFLAGS`, `LDFLAGS`, `LIBS`.
- **Dependencies/integration:** External to autotools/CMake; demonstrates manual `-lcurl` linking.
- **Risks:** Hardcoded library hints (`-lssl -lcrypto`, paths) may be wrong for many systems/builds.
- **Study notes:** Useful quick-start, not canonical for production linking.

## `sources/base-system/curl/docs/examples/Makefile.inc`
- **Purpose:** Canonical list of example sources and “complicated” subsets shared by build systems.
- **Important symbols/config:** `check_PROGRAMS`, `COMPLICATED_MAY_BUILD`, `COMPLICATED_EXAMPLES`.
- **Dependencies/integration:** Included by both `Makefile.am` and transformed into CMake variables.
- **Risks:** Central list drift impacts both build systems.
- **Study notes:** First place to inspect when adding/removing examples.

## `sources/base-system/curl/docs/examples/README.md`
- **Purpose:** High-level guidance for examples directory and build invocation patterns.
- **Important symbols/config:** `curl-config --cc --cflags --libs` usage; caution against load-testing `curl.se`.
- **Dependencies/integration:** Documentation only.
- **Risks:** Command ordering note reflects compiler differences; users may still need local adjustments.
- **Study notes:** Clarifies examples prioritize readability over production-grade error handling.

## `sources/base-system/curl/docs/examples/adddocsref.pl`
- **Purpose:** Post-processes source files to inject `curl.se/libcurl/c/...` function-reference comments.
- **Important symbols/config:** Regex matches for `curl_easy_setopt(...)` and generic `curl_*(`; outputs `.org` backup + rewritten file.
- **Dependencies/integration:** Perl + `File::Copy`; maintenance helper for docs/examples.
- **Risks:** Regex-based rewrite can mis-handle edge formatting; destructive rename/move workflow.
- **Study notes:** Automates API reference annotations, but should be run on clean/controlled diffs.

## `sources/base-system/curl/docs/examples/address-scope.c`
- **Purpose:** Demonstrates `CURLOPT_ADDRESS_SCOPE` for scoped IPv6 connections.
- **Important symbols/config:** `if_nametoindex("eth0")`, `CURLOPT_URL`, `CURLOPT_ADDRESS_SCOPE`.
- **Dependencies/integration:** POSIX network headers; excluded on Windows/MSDOS/Amiga.
- **Risks:** Hardcoded interface name (`eth0`) and platform guard limit portability.
- **Study notes:** Good example of passing interface scope IDs into libcurl.

## `sources/base-system/curl/docs/examples/altsvc.c`
- **Purpose:** Enables Alt-Svc cache/usage in HTTP requests.
- **Important symbols/config:** `CURLOPT_ALTSVC`, `CURLOPT_ALTSVC_CTRL` with `CURLALTSVC_H1/H2/H3`.
- **Dependencies/integration:** Requires libcurl built with Alt-Svc support.
- **Risks:** Alt-Svc file statefulness can affect repeat runs.
- **Study notes:** Compact sample for protocol upgrade hints management.

## `sources/base-system/curl/docs/examples/anyauthput.c`
- **Purpose:** HTTP PUT upload with `CURLAUTH_ANY` and seek-capable retries.
- **Important symbols/config:** `my_seek`, `read_cb`, `CURLOPT_SEEKFUNCTION`, `CURLOPT_UPLOAD`, `CURLOPT_HTTPAUTH`, `CURLOPT_USERPWD`.
- **Dependencies/integration:** File I/O + stat/fstat portability macros; requires libcurl ≥ 7.12.3.
- **Risks:** Potential duplicate upload payload with “any” auth negotiation; hardcoded credentials.
- **Study notes:** Important reference for auth+upload workflows needing rewind support.

## `sources/base-system/curl/docs/examples/block_ip.c`
- **Purpose:** Uses `CURLOPT_OPENSOCKETFUNCTION` to enforce IP blacklist/whitelist rules.
- **Important symbols/config:** `struct connection_filter`, CIDR parsing/matching, IPv4-mapped-IPv6 handling, `opensocket()`.
- **Dependencies/integration:** Socket APIs + inet conversion; hooks into curl connection creation.
- **Risks:** Manual parser/matcher complexity; possible edge-case mismatches in CIDR/address families.
- **Study notes:** Advanced callback-driven network policy example.

## `sources/base-system/curl/docs/examples/cacertinmem.c`
- **Purpose:** Injects CA certs from memory into OpenSSL `SSL_CTX` via curl callback.
- **Important symbols/config:** `CURLOPT_SSL_CTX_FUNCTION`, `CURLOPT_CAINFO/CAPATH=NULL`, OpenSSL BIO/X509 store operations.
- **Dependencies/integration:** Requires OpenSSL backend (`Requires: USE_OPENSSL`).
- **Risks:** Fake placeholder cert block; backend-specific and not portable to non-OpenSSL TLS backends.
- **Study notes:** Key pattern for dynamic trust-store customization.

## `sources/base-system/curl/docs/examples/certinfo.c`
- **Purpose:** Retrieves and prints certificate chain metadata after TLS transfer.
- **Important symbols/config:** `CURLOPT_CERTINFO`, `CURLINFO_CERTINFO`, iterating `curl_slist` entries.
- **Dependencies/integration:** TLS-capable libcurl.
- **Risks:** Disables peer/host verification in sample (`0L`), unsafe outside diagnostics.
- **Study notes:** Useful for cert inspection tooling.

## `sources/base-system/curl/docs/examples/chkspeed.c`
- **Purpose:** Command-line downloader printing transfer size/time/speed and optional timing breakdown.
- **Important symbols/config:** `CURLINFO_*_TIME_T`, `CURLINFO_SPEED_DOWNLOAD_T`, option parsing (`-m`, `-a`, `-x`, `-t`).
- **Dependencies/integration:** libcurl easy API; expects reachable speed-test files.
- **Risks:** Uses placeholder host; simplistic argument parsing; mixed units assumptions.
- **Study notes:** Solid example of post-transfer telemetry via `curl_easy_getinfo`.

## `sources/base-system/curl/docs/examples/connect-to.c`
- **Purpose:** Demonstrates host remapping with `CURLOPT_CONNECT_TO`.
- **Important symbols/config:** `curl_slist` rule `HOST:PORT:CONNECTHOST:CONNECTPORT`, `CURLOPT_SSL_VERIFYHOST=0L`.
- **Dependencies/integration:** libcurl easy API + slist management.
- **Risks:** TLS hostname verification disabled; Host header/cert mismatch likely.
- **Study notes:** Good for debugging alternate backends without DNS changes.

## `sources/base-system/curl/docs/examples/cookie_interface.c`
- **Purpose:** Shows cookie engine import/export/manipulation via `CURLOPT_COOKIELIST`.
- **Important symbols/config:** `CURLINFO_COOKIELIST`, commands like `"ALL"`, Netscape-format and `Set-Cookie` insertion.
- **Dependencies/integration:** Requires cookie engine (`CURLOPT_COOKIEFILE=""` to start).
- **Risks:** Example returns early on errors without full cleanup in some branches.
- **Study notes:** Practical for runtime cookie introspection and mutation.

## `sources/base-system/curl/docs/examples/crawler.c`
- **Purpose:** Stress-style concurrent crawler combining libcurl multi and libxml2 HTML link extraction.
- **Important symbols/config:** `max_con`, `max_total`, `max_requests`, `follow_links()`, `make_handle()`, SIGINT handling.
- **Dependencies/integration:** Requires libxml2 + libcurl; uses HTTP/2 preference and redirect controls.
- **Risks:** High concurrency and broad fetch behavior; memory/URL filtering is basic; random link selection.
- **Study notes:** Demonstrates eventless multi loop with dynamic handle spawning.

## `sources/base-system/curl/docs/examples/debug.c`
- **Purpose:** Custom verbose trace output via `CURLOPT_DEBUGFUNCTION`.
- **Important symbols/config:** `my_trace`, `dump`, `CURLOPT_VERBOSE`, `curl_infotype` switch.
- **Dependencies/integration:** Easy API diagnostics hook.
- **Risks:** Verbose dumps may leak sensitive headers/data in real usage.
- **Study notes:** Reusable pattern for protocol-level troubleshooting.

## `sources/base-system/curl/docs/examples/default-scheme.c`
- **Purpose:** Sets default scheme for schemeless URLs.
- **Important symbols/config:** `CURLOPT_DEFAULT_PROTOCOL` set to `"https"`.
- **Dependencies/integration:** Easy API request configuration.
- **Risks:** Assumes secure scheme availability; can still fail if host lacks HTTPS.
- **Study notes:** Small but important hardening pattern for user-provided URLs.

## `sources/base-system/curl/docs/examples/ephiperfifo.c`
- **Purpose:** High-performance multi-socket demo integrating libcurl with Linux `epoll` + `timerfd` + FIFO input.
- **Important symbols/config:** `CURLMOPT_SOCKETFUNCTION/TIMERFUNCTION`, `sock_cb`, `event_cb`, `timer_cb`, `hiper.fifo`.
- **Dependencies/integration:** Linux-specific syscalls; advanced libcurl multi_socket API.
- **Risks:** Complex lifecycle and resource handling; notable bug-risk area (`clean_fifo` references `fifo` not in scope).
- **Study notes:** Deep reference for custom event-loop integration without libevent/libev.

## `sources/base-system/curl/docs/examples/evhiperfifo.c`
- **Purpose:** Multi-socket demo using libev instead of libevent/epoll.
- **Important symbols/config:** `ev_io`, `ev_timer`, `sock_cb`, `multi_timer_cb`, FIFO-driven URL ingestion.
- **Dependencies/integration:** Requires libev + POSIX FIFO support.
- **Risks:** Debug-heavy stdout noise; resource cleanup minimal; long-running loop behavior left implicit.
- **Study notes:** Side-by-side compare candidate with `hiperfifo.c`/`ephiperfifo.c`.

## `sources/base-system/curl/docs/examples/externalsocket.c`
- **Purpose:** Demonstrates injecting a pre-connected external socket into libcurl.
- **Important symbols/config:** `CURLOPT_OPENSOCKETFUNCTION`, `CURLOPT_SOCKOPTFUNCTION` returning `CURL_SOCKOPT_ALREADY_CONNECTED`, close callback.
- **Dependencies/integration:** Raw socket setup done by app; curl uses URL metadata but transport socket is user-provided.
- **Risks:** URL/actual endpoint mismatch can break protocol expectations and security assumptions.
- **Study notes:** Advanced hook for integrating custom connection layers.

## `sources/base-system/curl/docs/examples/fileupload.c`
- **Purpose:** Uploads local file to `file://` target and reports upload speed/time.
- **Important symbols/config:** `CURLOPT_UPLOAD`, `CURLOPT_READDATA`, `CURLINFO_SPEED_UPLOAD_T`, `CURLINFO_TOTAL_TIME_T`.
- **Dependencies/integration:** Local filesystem only, no network needed.
- **Risks:** Hardcoded source/target paths; Windows note about needing read callback.
- **Study notes:** Demonstrates non-network URL scheme usage in libcurl.

## `sources/base-system/curl/docs/examples/ftp-delete.c`
- **Purpose:** Deletes FTP file by sending post-transfer command.
- **Important symbols/config:** `CURLOPT_POSTQUOTE` with `"DELE ..."`.
- **Dependencies/integration:** FTP protocol support + slist command list.
- **Risks:** Command executes server-side; no safeguards beyond transfer result.
- **Study notes:** Illustrates FTP command channel customization.

## `sources/base-system/curl/docs/examples/ftp-wildcard.c`
- **Purpose:** FTP wildcard matching and per-file callback control.
- **Important symbols/config:** `CURLOPT_WILDCARDMATCH`, `CURLOPT_CHUNK_BGN_FUNCTION`, `CURLOPT_CHUNK_END_FUNCTION`, selective skip by file size.
- **Dependencies/integration:** FTP wildcard support in libcurl.
- **Risks:** Writes files named from remote entries; path-handling/sanitization concerns in real use.
- **Study notes:** Good for batch pull workflows with filtering.

## `sources/base-system/curl/docs/examples/ftpget.c`
- **Purpose:** Basic FTP download to local file using write callback.
- **Important symbols/config:** `struct FtpFile`, lazy file open in callback.
- **Dependencies/integration:** FTP easy-transfer baseline.
- **Risks:** Placeholder URL and legacy versioned filename; minimal error diagnostics.
- **Study notes:** Canonical minimal pull example.

## `sources/base-system/curl/docs/examples/ftpgetinfo.c`
- **Purpose:** Queries FTP file metadata (mtime and size) without downloading body.
- **Important symbols/config:** `CURLOPT_NOBODY`, `CURLOPT_FILETIME`, `CURLINFO_FILETIME`, `CURLINFO_CONTENT_LENGTH_DOWNLOAD_T`.
- **Dependencies/integration:** FTP HEAD-like metadata path.
- **Risks:** Uses header parsing assumptions and legacy info API semantics.
- **Study notes:** Helpful pattern for preflight checks before transfer.

## `sources/base-system/curl/docs/examples/ftpgetresp.c`
- **Purpose:** FTP listing/download while separately storing response headers/replies.
- **Important symbols/config:** `CURLOPT_HEADERFUNCTION`, `CURLOPT_HEADERDATA` to `ftp-responses`.
- **Dependencies/integration:** Dual-output file handling with libcurl callbacks.
- **Risks:** Writes fixed filenames in cwd; no rotation/safety.
- **Study notes:** Simple split of data channel vs control-response capture.

## `sources/base-system/curl/docs/examples/ftpsget.c`
- **Purpose:** FTP download over explicit TLS (FTPS).
- **Important symbols/config:** `CURLOPT_USE_SSL` set to `CURLUSESSL_ALL`.
- **Dependencies/integration:** FTPS-capable libcurl backend.
- **Risks:** No explicit cert verification customization shown; placeholder credentials/URL.
- **Study notes:** Minimal delta from `ftpget.c` to enable TLS.

## `sources/base-system/curl/docs/examples/ftpupload.c`
- **Purpose:** FTP upload then server-side rename via postquote commands.
- **Important symbols/config:** `RNFR`/`RNTO` in `CURLOPT_POSTQUOTE`, `CURLOPT_UPLOAD`, `CURLOPT_INFILESIZE_LARGE`.
- **Dependencies/integration:** FTP upload flow + local file stat.
- **Risks:** Hardcoded local path and remote targets; rename assumes server permission/state.
- **Study notes:** Good illustration of transactional-ish upload-finalize pattern.

## `sources/base-system/curl/docs/examples/ftpuploadfrommem.c`
- **Purpose:** Uploads in-memory buffer to FTP via custom read callback.
- **Important symbols/config:** `struct WriteThis`, `read_cb`, `CURLOPT_READDATA`, `CURLOPT_INFILESIZE_LARGE`.
- **Dependencies/integration:** No file I/O required; pure memory source.
- **Risks:** Hardcoded credentials and payload; no retry/seek handling.
- **Study notes:** Reference for streaming/generated content uploads.

## `sources/base-system/curl/docs/examples/ftpuploadresume.c`
- **Purpose:** Retry/resume FTP upload in active mode by querying uploaded length.
- **Important symbols/config:** `upload()` retry loop, `CURLOPT_APPEND`, `CURLOPT_NOBODY+HEADER` for SIZE flow, `CURLOPT_FTPPORT`.
- **Dependencies/integration:** FTP server must support resume semantics and active mode callback.
- **Risks:** Header parsing for `Content-Length` is brittle; active mode often blocked by NAT/firewalls.
- **Study notes:** Demonstrates resume strategy but should be modernized for robust parsing.

## `sources/base-system/curl/docs/examples/getinfo.c`
- **Purpose:** Fetches URL then prints response content type.
- **Important symbols/config:** `CURLINFO_CONTENT_TYPE`.
- **Dependencies/integration:** Minimal easy API example.
- **Risks:** No body sink callback, so body goes default sink behavior.
- **Study notes:** Basic `perform` + `getinfo` lifecycle.

## `sources/base-system/curl/docs/examples/getinmemory.c`
- **Purpose:** Downloads response into dynamically growing memory buffer.
- **Important symbols/config:** `struct MemoryStruct`, realloc-based `write_cb`, `CURLOPT_WRITEDATA`.
- **Dependencies/integration:** Easy API callback pattern for in-memory consumers.
- **Risks:** Unbounded memory growth; plain realloc strategy.
- **Study notes:** Foundational sample for API clients that parse body in-process.

## `sources/base-system/curl/docs/examples/getredirect.c`
- **Purpose:** Executes request and inspects redirect target.
- **Important symbols/config:** `CURLINFO_RESPONSE_CODE`, `CURLINFO_REDIRECT_URL`.
- **Dependencies/integration:** Works without enabling follow-location; retrieves computed redirect URL.
- **Risks:** Only checks single response context; redirect chains not handled here.
- **Study notes:** Useful for “discover target without following” logic.

## `sources/base-system/curl/docs/examples/getreferrer.c`
- **Purpose:** Sets Referer and reads it back from handle info.
- **Important symbols/config:** `CURLOPT_REFERER`, `CURLINFO_REFERER`.
- **Dependencies/integration:** Easy API metadata usage.
- **Risks:** Demonstrates local option state, not server-echo validation.
- **Study notes:** Handy for understanding request-header option introspection.

## `sources/base-system/curl/docs/examples/ghiper.c`
- **Purpose:** Multi-socket high-concurrency demo integrated with GLib main loop.
- **Important symbols/config:** `GIOChannel` watchers, `CURLMOPT_SOCKETFUNCTION/TIMERFUNCTION`, FIFO URL feed.
- **Dependencies/integration:** Requires glib-2.x and POSIX FIFO.
- **Risks:** Long-running daemon-style example with manual cleanup; potential event/timer leak edge cases.
- **Study notes:** Shows adapting curl multi_socket API into GLib ecosystem.

## `sources/base-system/curl/docs/examples/headerapi.c`
- **Purpose:** Uses libcurl header API to query/iterate response headers after transfer.
- **Important symbols/config:** `curl_easy_header`, `curl_easy_nextheader`, `CURLH_HEADER`.
- **Dependencies/integration:** Requires newer libcurl header API support.
- **Risks:** Assumes headers exist in latest response context (`-1` request index).
- **Study notes:** Better alternative to manual header callback parsing for many cases.

## `sources/base-system/curl/docs/examples/hiperfifo.c`
- **Purpose:** Multi-socket demo with libevent2 + FIFO-fed URL queue.
- **Important symbols/config:** `event_base`, `sock_cb`, `multi_timer_cb`, `fifo_cb`, stop command handling.
- **Dependencies/integration:** libevent2 + POSIX IPC; central example in “hiper” family.
- **Risks:** Complex async state and cleanup; mostly demo-grade error resilience.
- **Study notes:** Reference architecture for embedding curl multi_socket into external event loop.

## `sources/base-system/curl/docs/examples/hsts-preload.c`
- **Purpose:** Preloads HSTS entries via callbacks and demonstrates forced HTTPS upgrade behavior.
- **Important symbols/config:** `CURLOPT_HSTS_CTRL`, `CURLOPT_HSTSREADFUNCTION`, `CURLOPT_HSTSWRITEFUNCTION`.
- **Dependencies/integration:** Requires libcurl HSTS support.
- **Risks:** Hardcoded future expiry strings and host list; callback data must be carefully bounded.
- **Study notes:** Useful for custom HSTS cache seeding/inspection workflows.

## `sources/base-system/curl/docs/examples/htmltidy.c`
- **Purpose:** Downloads HTML then parses/cleans/traverses DOM using libtidy.
- **Important symbols/config:** `write_cb` to `TidyBuffer`, `tidyParseBuffer`, `tidyCleanAndRepair`, recursive `dumpNode`.
- **Dependencies/integration:** libcurl + libtidy.
- **Risks:** Assumes HTML input and prints potentially huge parse trees.
- **Study notes:** Cross-library callback handoff pattern (network buffer -> parser).

## `sources/base-system/curl/docs/examples/htmltitle.cpp`
- **Purpose:** Fetches webpage and extracts `<title>` using libxml SAX parsing in C++.
- **Important symbols/config:** custom `htmlSAXHandler`, `Context{addTitle,title}`, curl writer into `std::string`.
- **Dependencies/integration:** C++ + libcurl + libxml2 HTML parser.
- **Risks:** Global buffers (`errorBuffer`, `buffer`) and simplistic parsing assumptions.
- **Study notes:** Demonstrates streaming parse callback structure clearly.

## `sources/base-system/curl/docs/examples/http-options.c`
- **Purpose:** Sends `OPTIONS *` request target.
- **Important symbols/config:** `CURLOPT_CUSTOMREQUEST="OPTIONS"`, `CURLOPT_REQUEST_TARGET="*"`, `CURLOPT_QUICK_EXIT`.
- **Dependencies/integration:** HTTP method customization via easy API.
- **Risks:** `CURLOPT_QUICK_EXIT` trades cleanup thoroughness for fast exit on failure.
- **Study notes:** Useful for protocol capability probing.

## `sources/base-system/curl/docs/examples/http-post.c`
- **Purpose:** Minimal HTTP POST with inline form payload.
- **Important symbols/config:** `CURLOPT_POSTFIELDS`.
- **Dependencies/integration:** Simplest easy POST example.
- **Risks:** Plain HTTP URL in sample; fixed literal payload; no explicit content-type.
- **Study notes:** Baseline from which more robust POST variants can evolve.

## `sources/base-system/curl/docs/examples/http2-download.c`
- **Purpose:** Runs multiple HTTP/2 downloads multiplexed over one connection.
- **Important symbols/config:** `struct transfer`, per-transfer debug tracing, `CURL_HTTP_VERSION_2_0`, multi loop + `CURLMOPT_PIPELINING`.
- **Dependencies/integration:** HTTP/2-capable libcurl + local test server URL.
- **Risks:** Uses debug verbosity and insecure localhost assumptions; output file management is simplistic.
- **Study notes:** Good pattern for N concurrent easy handles on one HTTP/2 session.

## `sources/base-system/curl/docs/examples/http2-pushinmemory.c`
- **Purpose:** Handles HTTP/2 server push; stores pushed and primary responses in memory.
- **Important symbols/config:** `CURLMOPT_PUSHFUNCTION`, `server_push_callback`, `files[MAX_FILES]`, `pushindex`.
- **Dependencies/integration:** HTTP/2 push-capable stack; multi interface required.
- **Risks:** Fixed `MAX_FILES`; TLS verification disabled for self-signed local server.
- **Study notes:** Clear ownership model: libcurl creates pushed handles, app must clean them up.

## `sources/base-system/curl/docs/examples/http2-serverpush.c`
- **Purpose:** HTTP/2 server-push demo writing main and pushed streams to files.
- **Important symbols/config:** `server_push_callback`, `curl_pushheader_bynum/byname`, per-push `pushN` file creation.
- **Dependencies/integration:** Requires `CURLPIPE_MULTIPLEX` support.
- **Risks:** Global file pointers and simplistic lifecycle; TLS verification disabled in sample.
- **Study notes:** Strong example of inspecting pseudo-headers (`:path`) on push streams.

## `sources/base-system/curl/docs/examples/http2-upload.c`
- **Purpose:** Multiplexed HTTP/2 uploads (multiple easy handles, one host connection).
- **Important symbols/config:** `struct input`, `read_cb`, debug timestamp trace, `CURLMOPT_MAX_HOST_CONNECTIONS=1`.
- **Dependencies/integration:** HTTP/2 + multi API + local HTTPS upload endpoint.
- **Risks:** Self-signed cert verification disabled; local test assumptions; error cleanup paths are complex.
- **Study notes:** Useful for high-concurrency upload tuning and instrumentation.

## `sources/base-system/curl/docs/examples/http3-present.c`
- **Purpose:** Checks whether libcurl build advertises HTTP/2, HTTP/3, Alt-Svc features.
- **Important symbols/config:** `curl_version_info(CURLVERSION_NOW)`, `CURL_VERSION_*` bitmask checks.
- **Dependencies/integration:** No transfer needed; pure runtime capability introspection.
- **Risks:** Presence of feature bit does not guarantee server/path compatibility.
- **Study notes:** Quick preflight check before enabling advanced protocol paths.

## `sources/base-system/curl/docs/examples/http3.c`
- **Purpose:** Simple GET preferring HTTP/3 with fallback.
- **Important symbols/config:** `CURLOPT_HTTP_VERSION = CURL_HTTP_VERSION_3`.
- **Dependencies/integration:** Requires HTTP/3-capable libcurl build/backend for actual H3 use.
- **Risks:** Silent fallback may mask lack of true H3 path unless verified with verbose/getinfo.
- **Study notes:** Minimal migration pattern from HTTPS to opportunistic H3.

## `sources/base-system/curl/docs/examples/httpcustomheader.c`
- **Purpose:** Demonstrates removing, adding, and modifying HTTP headers.
- **Important symbols/config:** `curl_slist` with `Accept:`, `Another: yes`, `Host: ...`, `X-silly-header;`, `CURLOPT_HTTPHEADER`.
- **Dependencies/integration:** Easy API header customization.
- **Risks:** Overriding `Host` and blank headers can break routing/security assumptions.
- **Study notes:** Good reference for exact header-shaping syntax semantics.

## `sources/base-system/curl/docs/examples/httpput-postfields.c`
- **Purpose:** Sends HTTP PUT using `CURLOPT_POSTFIELDS` + `CURLOPT_CUSTOMREQUEST`.
- **Important symbols/config:** custom `Content-Type`, `CURLOPT_CUSTOMREQUEST="PUT"`.
- **Dependencies/integration:** Easy API method override approach.
- **Risks:** File comments warn `CUSTOMREQUEST` is problematic, especially with redirects.
- **Study notes:** Demonstrates quick PUT body path, but not the most robust PUT method.

## `sources/base-system/curl/docs/examples/httpput.c`
- **Purpose:** Canonical HTTP PUT upload from file with read callback.
- **Important symbols/config:** `read_cb`, `CURLOPT_UPLOAD`, `CURLOPT_READDATA`, `CURLOPT_INFILESIZE_LARGE`.
- **Dependencies/integration:** File I/O + easy API.
- **Risks:** No retry/seek support; assumes URL and local file are valid and accessible.
- **Study notes:** Core template for streaming file uploads.

## `sources/base-system/curl/docs/examples/https.c`
- **Purpose:** Basic HTTPS GET with optional compile-time verification skips.
- **Important symbols/config:** `CURLOPT_SSL_VERIFYPEER`, `CURLOPT_SSL_VERIFYHOST` under `SKIP_*` macros; `CURLOPT_CA_CACHE_TIMEOUT`.
- **Dependencies/integration:** TLS-capable libcurl.
- **Risks:** Compile-time skip macros can intentionally make connection insecure.
- **Study notes:** Highlights security-impacting options with clear cautionary comments.

## `sources/base-system/curl/docs/examples/imap-append.c`
- **Purpose:** Appends (uploads) an RFC 5322 message into IMAP folder.
- **Important symbols/config:** payload text buffer, `read_cb`, `CURLOPT_UPLOAD`, IMAP URL with mailbox path.
- **Dependencies/integration:** IMAP support in libcurl; credentials required.
- **Risks:** Hardcoded credentials/message fields; uses `long` size path with `LONG_MAX` guard.
- **Study notes:** Practical pattern for “save sent mail” flows.

## `sources/base-system/curl/docs/examples/imap-authzid.c`
- **Purpose:** Fetches IMAP mail while acting as another authz identity.
- **Important symbols/config:** `CURLOPT_SASL_AUTHZID`, `CURLOPT_LOGIN_OPTIONS="AUTH=PLAIN"`, mailbox UID URL.
- **Dependencies/integration:** Requires libcurl ≥ 7.66.0 and server support for chosen SASL/authz semantics.
- **Risks:** Forcing PLAIN can be insecure without TLS.
- **Study notes:** Useful for delegated/shared mailbox access testing.

## `sources/base-system/curl/docs/examples/imap-copy.c`
- **Purpose:** Copies a message between IMAP folders using custom request.
- **Important symbols/config:** `CURLOPT_CUSTOMREQUEST = "COPY 1 FOLDER"`.
- **Dependencies/integration:** IMAP server command support.
- **Risks:** Command string is raw protocol text; no response parsing beyond generic curl result.
- **Study notes:** Shows when IMAP operations map to `CUSTOMREQUEST` rather than dedicated options.

## `sources/base-system/curl/docs/examples/imap-create.c`
- **Purpose:** Creates IMAP mailbox/folder via custom IMAP command.
- **Important symbols/config:** `CURLOPT_CUSTOMREQUEST = "CREATE FOLDER"`.
- **Dependencies/integration:** IMAP easy transfer with auth.
- **Risks:** Folder naming/encoding/server policy handling omitted.
- **Study notes:** Minimal template for mailbox administration commands.

