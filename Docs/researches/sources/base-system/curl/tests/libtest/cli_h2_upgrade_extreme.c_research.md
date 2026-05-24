# Research: sources/base-system/curl/tests/libtest/cli_h2_upgrade_extreme.c

Source group: `group-001392-e42a49b66438`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/curl/tests/libtest/.gitignore`
- **Purpose:** Ignore generated test bundle artifacts.
- **Important symbols/config:** `libtests`, `libtests.c`, generated `lib1521.c`.
- **Dependencies:** Build systems that generate these files (`CMakeLists.txt`, `Makefile.am` rules).
- **Integration role:** Keeps generated files out of VCS for reproducible test builds.
- **Risks / study notes:** If generation outputs change names, ignore list can drift and pollute git status.

## `sources/base-system/curl/tests/libtest/CMakeLists.txt`
- **Purpose:** CMake build wiring for the `libtests` executable bundle.
- **Important symbols/config:** `curl_transform_makefile_inc`, `BUNDLE`, generated `lib1521.c`, `mk-unity.pl`, `_CURL_TESTS_CONCAT`, clang-tidy target logic.
- **Dependencies:** Perl, `Makefile.inc`, curl headers, curl internal utility sources (`CURLX_C`, `TOOLX_C`), selected libcurl target.
- **Integration role:** CMake-side equivalent of autotools logic; composes many test sources into one executable.
- **Risks / study notes:** Conditional inclusion of `CURLX_C` (static vs shared) is easy to misconfigure; generated bundle complicates debugging per-test compile issues.

## `sources/base-system/curl/tests/libtest/Makefile.am`
- **Purpose:** Autotools recipe for building/running libtest bundle.
- **Important symbols/config:** `AM_CPPFLAGS` include ordering, `include Makefile.inc`, `$(BUNDLE).c` generation via `mk-unity.pl`, `lib1521.c` generation, `checksrc`.
- **Dependencies:** Automake/perl scripts, libcurl build artifacts (`libcurl.la`, generated `curl_config.h`).
- **Integration role:** Primary non-CMake test build path; enforces source checks in non-CI builds.
- **Risks / study notes:** Include path order is deliberate to avoid accidentally picking system-installed curl headers.

## `sources/base-system/curl/tests/libtest/Makefile.inc`
- **Purpose:** Shared manifest of bundle name and source lists for both build systems.
- **Important symbols/config:** `BUNDLE=libtests`, `FIRST_C/H`, `UTILS_C/H`, `CURLX_C`, `TOOLX_C`, large `TESTS_C` list.
- **Dependencies:** Internal curl sources under `lib/` and `src/toolx/`.
- **Integration role:** Single source-of-truth for what gets compiled into the monolithic test executable.
- **Risks / study notes:** Adding/removing tests requires this list update; stale entries break generation/build in both CMake and autotools.

## `sources/base-system/curl/tests/libtest/cli_ftp_upload.c`
- **Purpose:** CLI-style FTP upload multi-interface test with custom read callback.
- **Important symbols/config:** `test_cli_ftp_upload_read`, `CURLOPT_UPLOAD`, `CURLOPT_FTPPORT`, optional `-r` via `CURLOPT_RESOLVE`.
- **Dependencies:** FTP-enabled libcurl, `cgetopt` globals, `cli_debug_cb`.
- **Integration role:** Exercises FTP active mode + upload loop behavior in libtest harness.
- **Risks / study notes:** Uses raw `select`; timeout reuse is simplistic; contains suspicious log typo (“hang herel”), indicating this targets hang/regression behavior.

## `sources/base-system/curl/tests/libtest/cli_h2_pausing.c`
- **Purpose:** Reproduces/guards HTTP/2 (or h1/h3) paused write callback behavior across multiple easy handles.
- **Important symbols/config:** `handle` struct state machine, write callback returns `CURL_WRITEFUNC_PAUSE` then `CURL_WRITEFUNC_ERROR`, `-V` protocol switch.
- **Dependencies:** multi API, URL parsing (`CURLU`), forced resolve to localhost.
- **Integration role:** Validates pause/resume/error transitions and expected per-handle counters.
- **Risks / study notes:** Tight correctness assumptions (`paused==1`, `errored==1`) make it sensitive to backend/protocol timing changes.

## `sources/base-system/curl/tests/libtest/cli_h2_serverpush.c`
- **Purpose:** HTTP/2 server-push acceptance and pushed stream handling test.
- **Important symbols/config:** `server_push_callback`, `CURLMOPT_PUSHFUNCTION`, per-push output files (`pushN`).
- **Dependencies:** HTTP/2 support, multiplexing, debug callbacks.
- **Integration role:** Confirms libcurl push callback plumbing and cleanup of parent/pushed easy handles.
- **Risks / study notes:** Uses global file pointers (`out_push`), so concurrent/multi-push file management is simplistic.

## `sources/base-system/curl/tests/libtest/cli_h2_upgrade_extreme.c`
- **Purpose:** Stress test many short HTTP/2 range requests through one multi handle.
- **Important symbols/config:** starts 200 transfers, range `0-16384`, tolerates send/recv errors due to GOAWAY races.
- **Dependencies:** multi API and connection reuse behavior.
- **Integration role:** Catches upgrade/reuse edge cases under heavy churn.
- **Risks / study notes:** Long poll timeout and aggressive loop can make flaky timing in slow environments.

## `sources/base-system/curl/tests/libtest/cli_hx_download.c`
- **Purpose:** Parameterized high-concurrency download exerciser (h1/h2/h3), including pause/fail/abort/early data behaviors.
- **Important symbols/config:** `transfer_d` state, `-m/-n/-P/-A/-F/-e/-f/-x/-M/-T/-V/-6`, TLS backend introspection via `CURLINFO_TLS_SSL_PTR`.
- **Dependencies:** share handle (`COOKIE`, `DNS`, `SSL_SESSION`, etc.), optional TLS backend headers.
- **Integration role:** Broad protocol/runtime stress harness for download path and connection management.
- **Risks / study notes:** Global mutable state (`transfer_count_d`, `forbid_reuse_d`) and assert-heavy checks can fail across backend differences.

## `sources/base-system/curl/tests/libtest/cli_hx_upload.c`
- **Purpose:** Upload counterpart to `cli_hx_download`, supporting PUT/POST/MIME with pause/abort/fail and parallelism.
- **Important symbols/config:** `transfer_u`, read/write/progress callbacks, `-M` method, `-R` easy-handle reuse mode, `-l` announce length.
- **Dependencies:** multi API, share handle, MIME API.
- **Integration role:** Exercises upload semantics, callback control flow, and connection reuse under different protocols.
- **Risks / study notes:** Validation is mostly behavioral/log-based; mixed pause + reuse options intentionally constrained.

## `sources/base-system/curl/tests/libtest/cli_tls_session_reuse.c`
- **Purpose:** Verifies TLS session objects are observed while running multiple transfers with shared SSL session cache.
- **Important symbols/config:** `tse_found_tls_session`, `CURLSHOPT_SHARE` with `CURL_LOCK_DATA_SSL_SESSION`, protocol arg `h2/h3`.
- **Dependencies:** multi API, URL parser, resolve-to-localhost, TLS-enabled backend.
- **Integration role:** Regression coverage around TLS session reuse plumbing and `CURLINFO_TLS_SSL_PTR`.
- **Risks / study notes:** Accepts some send/recv errors (GOAWAY race), so failures must be interpreted carefully.

## `sources/base-system/curl/tests/libtest/cli_upload_pausing.c`
- **Purpose:** Repro for upload read-callback pausing behavior (issue-driven test).
- **Important symbols/config:** `read_callback` pauses after 1 byte; optional `-V` protocol selection.
- **Dependencies:** easy API, URL parser, resolve override.
- **Integration role:** Focused behavioral check for paused uploads and progress callback interactions.
- **Risks / study notes:** Intentionally minimal payload; relies on timing/network behavior and can be sensitive to server implementation.

## `sources/base-system/curl/tests/libtest/cli_ws_data.c`
- **Purpose:** WebSocket data echo tests for both mode 2 (`ws_send/ws_recv`) and mode 1 (read/write callback frame API).
- **Important symbols/config:** frame validation (`offset`, `bytesleft`, flags), `test_ws_m1_ctx`, options `-1/-2/-c/-m/-M`.
- **Dependencies:** websocket-enabled libcurl, helper functions in `first.c`.
- **Integration role:** Deep protocol correctness checks for framing/chunking/pause/EAGAIN loops.
- **Risks / study notes:** Complex state machine; easy to introduce off-by-one regressions in frame accounting.

## `sources/base-system/curl/tests/libtest/cli_ws_pingpong.c`
- **Purpose:** WebSocket ping/pong payload round-trip test.
- **Important symbols/config:** `pingpong()`, `ws_send_ping`, retry loop on `CURLE_AGAIN`, required payload arg.
- **Dependencies:** websocket support + helper ws functions.
- **Integration role:** Small focused test on control frame path.
- **Risks / study notes:** Fixed retry count/time may fail on slow environments.

## `sources/base-system/curl/tests/libtest/first.c`
- **Purpose:** Entry-point runtime for bundled tests; argument routing, common globals, utility helpers.
- **Important symbols/config:** `cgetopt`, `select_wrapper`, `libtest_arg2..5`, `s_entries` dispatch, memory debug init, websocket helpers.
- **Dependencies:** `first.h`, generated entry table, curlx utilities, optional platform/TLS/websocket features.
- **Integration role:** Core harness runtime used by all tests in bundle.
- **Risks / study notes:** Global mutable state means tests must be careful with side effects; return code capped to 125 for shell semantics.

## `sources/base-system/curl/tests/libtest/first.h`
- **Purpose:** Shared test harness API + macro framework for robust error handling and cleanup patterns.
- **Important symbols/config:** `TEST_ERR_*`, `easy_*`/`multi_*` helper macros, extern globals, websocket helper declarations.
- **Dependencies:** internal `curl_setup.h`, many `curlx/*` headers.
- **Integration role:** Standardizes test coding style and failure reporting across hundreds of test files.
- **Risks / study notes:** Macros assume `result` variable and `test_cleanup` label conventions; misuse causes subtle control-flow bugs.

## `sources/base-system/curl/tests/libtest/lib1156.c`
- **Purpose:** Matrix test for range/resume vs fail-on-error vs HTTP 416 vs Content-Range behavior.
- **Important symbols/config:** flag matrix (`F_*`), expected `CURLcode` table, body-presence assertions.
- **Dependencies:** easy API plus server fixtures keyed by URL suffix.
- **Integration role:** Regression coverage for nuanced HTTP range semantics.
- **Risks / study notes:** Depends on controlled server responses; mismatched fixtures invalidate expectations.

## `sources/base-system/curl/tests/libtest/lib1301.c`
- **Purpose:** Verifies case-insensitive string compare APIs (`curl_strequal`, `curl_strnequal`).
- **Important symbols/config:** `t1301_fail_unless` assertions.
- **Dependencies:** pure libcurl utility APIs; no network use.
- **Integration role:** Low-level API correctness sanity test.
- **Risks / study notes:** Minimal surface, mostly stable.

## `sources/base-system/curl/tests/libtest/lib1308.c`
- **Purpose:** Tests legacy `curl_formadd`/`curl_formget` behavior and output sizing.
- **Important symbols/config:** callback-based serialization byte totals (expected 518/899), pointer equality checks.
- **Dependencies:** deprecated form API; file path from `URL`.
- **Integration role:** Regression guard for old multipart API behavior.
- **Risks / study notes:** Hard-coded output size expectations can shift if multipart formatting changes.

## `sources/base-system/curl/tests/libtest/lib1485.c`
- **Purpose:** Validates header callback timing/info access around status and content-length.
- **Important symbols/config:** checks `CURLINFO_RESPONSE_CODE` and `CURLINFO_CONTENT_LENGTH_DOWNLOAD_T` at end-of-headers.
- **Dependencies:** easy API callbacks.
- **Integration role:** Ensures info retrieval is valid during callback phases.
- **Risks / study notes:** Assumes 2xx replies should have known content-length in this fixture.

## `sources/base-system/curl/tests/libtest/lib1500.c`
- **Purpose:** Basic multi transfer lifecycle + timeout guard using `curl_multi_wait`.
- **Important symbols/config:** undocumented cleanup sequence “UA”; timeout macros.
- **Dependencies:** easy+multi APIs.
- **Integration role:** Regression around multi perform/wait completion and message extraction.
- **Risks / study notes:** Tests cleanup ordering behavior implicitly.

## `sources/base-system/curl/tests/libtest/lib1501.c`
- **Purpose:** Ensures `curl_multi_perform` calls are not excessively blocked.
- **Important symbols/config:** max blocked time threshold 500ms, manual `select` loop, timing via `curlx_now`.
- **Dependencies:** multi fdset/select path.
- **Integration role:** Performance/responsiveness regression test for event loop integration.
- **Risks / study notes:** Timing-based threshold can be noisy on overloaded/slow systems.

## `sources/base-system/curl/tests/libtest/lib1502.c`
- **Purpose:** Repro for historic `CURLOPT_RESOLVE` leak with multi + duphandle; also cleanup-order permutations.
- **Important symbols/config:** `testnum` switch for 1502–1505 cleanup sequences (UA/PA/UB/PB).
- **Dependencies:** DNS slist injection, multi event loop.
- **Integration role:** Memory/resource lifecycle regression coverage.
- **Risks / study notes:** Cleanup-order tests are intentionally unusual; failures can indicate ownership regressions.

## `sources/base-system/curl/tests/libtest/lib1506.c`
- **Purpose:** Multi-handle DNS-resolve stress with limited max connects.
- **Important symbols/config:** fake `serverN.example.com` resolves, `CURLMOPT_MAXCONNECTS=3`, per-handle sequential run.
- **Dependencies:** multi API + resolve entries from args.
- **Integration role:** Tests connection-cache and host mapping behavior under constrained pool.
- **Risks / study notes:** Relies on deterministic local test DNS mapping.

## `sources/base-system/curl/tests/libtest/lib1507.c`
- **Purpose:** SMTP upload test where read callback aborts immediately.
- **Important symbols/config:** `t1507_read_cb` returns `CURL_READFUNC_ABORT`, mail sender/recipient setup, multi timeout loop.
- **Dependencies:** SMTP-capable build, multi/select loop.
- **Integration role:** Validates abort path handling in mail upload flows.
- **Risks / study notes:** Loop breaks mostly on timeout/termination; limited explicit result assertions.

## `sources/base-system/curl/tests/libtest/lib1508.c`
- **Purpose:** Minimal global+multi init/cleanup smoke test.
- **Important symbols/config:** `multi_init`, cleanup sequence, prints completion.
- **Dependencies:** basic libcurl runtime only.
- **Integration role:** Guards against trivial init/teardown regressions.
- **Risks / study notes:** Low coverage by design.

## `sources/base-system/curl/tests/libtest/lib1509.c`
- **Purpose:** Compares `CURLINFO_HEADER_SIZE` against actual accumulated header bytes via callback.
- **Important symbols/config:** proxy tunnel path, `WriteHeader` counter, `CURLINFO_HEADER_SIZE`.
- **Dependencies:** proxy endpoint from `libtest_arg2`.
- **Integration role:** Ensures header-size accounting correctness through CONNECT/proxy flows.
- **Risks / study notes:** Proxy behavior differences can influence header count expectations.

## `sources/base-system/curl/tests/libtest/lib1510.c`
- **Purpose:** Single easy handle reused across multiple hostnames with resolve list and max connect cap.
- **Important symbols/config:** `CURLOPT_MAXCONNECTS=3`, dynamic URL loop.
- **Dependencies:** fake DNS entries via args.
- **Integration role:** Tests easy-handle connection cache trimming/reuse semantics.
- **Risks / study notes:** Assumes controlled fixture hosts; verbose logs are primary observability.

## `sources/base-system/curl/tests/libtest/lib1511.c`
- **Purpose:** Verifies `CURLINFO_CONDITION_UNMET` for time-conditioned requests.
- **Important symbols/config:** `CURLOPT_TIMECONDITION=IFMODSINCE`, future/past `CURLOPT_TIMEVALUE`.
- **Dependencies:** HTTP fixture with known modification behavior.
- **Integration role:** Checks conditional request reporting path.
- **Risks / study notes:** Hard-coded epoch values can age poorly if fixture semantics change.

## `sources/base-system/curl/tests/libtest/lib1512.c`
- **Purpose:** Tests deprecated global DNS cache usage and resolve propagation.
- **Important symbols/config:** `CURLOPT_DNS_USE_GLOBAL_CACHE`, first transfer seeds cache via `CURLOPT_RESOLVE`.
- **Dependencies:** two easy handles, controlled host mapping.
- **Integration role:** Legacy behavior compatibility coverage.
- **Risks / study notes:** Deprecated API path; behavior may vary in constrained/threaded environments.

## `sources/base-system/curl/tests/libtest/lib1513.c`
- **Purpose:** Regression for progress-callback abort returning correct error (`CURLE_ABORTED_BY_CALLBACK` path).
- **Important symbols/config:** legacy `CURLOPT_PROGRESSFUNCTION`, callback returns `1`.
- **Dependencies:** easy API with timeout/nosignal.
- **Integration role:** Protects callback-abort error mapping.
- **Risks / study notes:** Uses deprecated progress option (not XFERINFO), intentionally for legacy path.

## `sources/base-system/curl/tests/libtest/lib1514.c`
- **Purpose:** Ensures unknown-size POST does not emit invalid `Content-Length: -1`.
- **Important symbols/config:** read callback byte-at-a-time, intentionally omits `CURLOPT_POSTFIELDSIZE`, optional HTTP/1.0 branch via `testnum`.
- **Dependencies:** HTTP request formatting path.
- **Integration role:** Regression test for request-header generation.
- **Risks / study notes:** Verification is indirect (server-side fixture expected behavior).

## `sources/base-system/curl/tests/libtest/lib1515.c`
- **Purpose:** Confirms `CURLOPT_RESOLVE` entries are not purged by DNS timeout or dead-connection handling.
- **Important symbols/config:** `DNS_TIMEOUT=1`, two requests separated by sleep, per-request helper with multi loop.
- **Dependencies:** resolve mapping args, `libtest_debug_cb`.
- **Integration role:** Cache persistence regression guard.
- **Risks / study notes:** Timing-driven (sleep) and debug-trace dependent for diagnosis.

## `sources/base-system/curl/tests/libtest/lib1517.c`
- **Purpose:** Slow POST read callback (1s delay) test.
- **Important symbols/config:** `t1517_read_cb` sleeps then returns payload chunks; fixed `POSTFIELDSIZE`.
- **Dependencies:** easy HTTP POST path.
- **Integration role:** Exercises delayed upload body production.
- **Risks / study notes:** Sleep makes test slower; potential flakiness under strict time budgets.

## `sources/base-system/curl/tests/libtest/lib1518.c`
- **Purpose:** Checks response/redirect/effective URL info behavior (and `CURLOPT_CURLU` variant for test 1543).
- **Important symbols/config:** `CURLINFO_RESPONSE_CODE`, `REDIRECT_COUNT`, `EFFECTIVE_URL`, `REDIRECT_URL`; optional `CURLU` parsing path.
- **Dependencies:** URL API + easy info APIs.
- **Integration role:** Regression for redirect metadata consistency.
- **Risks / study notes:** Prints diagnostics but has limited strict assertions except perform success.

## `sources/base-system/curl/tests/libtest/lib1520.c`
- **Purpose:** SMTP payload dot-stuffing and body handling test through read callback sequence.
- **Important symbols/config:** `payload_text` array includes dot-lines, mail sender/recipient options.
- **Dependencies:** SMTP upload path.
- **Integration role:** Guards mail upload framing/escaping edge cases.
- **Risks / study notes:** Fixture/server must interpret message body as expected.

## `sources/base-system/curl/tests/libtest/lib1522.c`
- **Purpose:** POST large body with reduced socket send buffer and no `Expect: 100-continue`; verify upload size accounting.
- **Important symbols/config:** `CURLOPT_SOCKOPTFUNCTION`, 40KB body, `CURLINFO_SIZE_UPLOAD_T`.
- **Dependencies:** socket options support, HTTP POST path.
- **Integration role:** Regression for partial-send/accounting issues.
- **Risks / study notes:** Uses printed PASS/size diagnostics rather than strict test failure on mismatch.

## `sources/base-system/curl/tests/libtest/lib1523.c`
- **Purpose:** Validates low-speed timeout handling across two limit/time settings.
- **Important symbols/config:** `CURLOPT_LOW_SPEED_LIMIT/TIME`, expects second run to return `CURLE_OPERATION_TIMEDOUT`.
- **Dependencies:** progress callback and write callback wiring.
- **Integration role:** Throughput timeout behavior regression coverage.
- **Risks / study notes:** Highly environment-dependent network speed can affect reproducibility.

## `sources/base-system/curl/tests/libtest/lib1525.c`
- **Purpose:** Proxy tunnel PUT with unified server/proxy headers.
- **Important symbols/config:** shared header list for `CURLOPT_HTTPHEADER` and `CURLOPT_PROXYHEADER`, `CURLHEADER_UNIFIED`.
- **Dependencies:** HTTP proxy endpoint from args.
- **Integration role:** Header routing behavior through proxy tunnel.
- **Risks / study notes:** Proxy/server fixture must validate where headers appear.

## `sources/base-system/curl/tests/libtest/lib1526.c`
- **Purpose:** Proxy tunnel PUT with separate header sets for server vs proxy.
- **Important symbols/config:** distinct `hhl` vs `phl`, `CURLHEADER_SEPARATE`, proxy `Expect:` suppression.
- **Dependencies:** proxy handling path.
- **Integration role:** Confirms header separation semantics.
- **Risks / study notes:** Memory management of multiple slists is a common maintenance hotspot.

## `sources/base-system/curl/tests/libtest/lib1527.c`
- **Purpose:** Proxy tunnel PUT using unified headers including explicit `Expect: 100-continue`.
- **Important symbols/config:** single header list, `CURLHEADER_UNIFIED`.
- **Dependencies:** proxy tunnel + upload path.
- **Integration role:** Complements 1525/1526 for header strategy matrix.
- **Risks / study notes:** Behavior varies by proxy support for `Expect`.

## `sources/base-system/curl/tests/libtest/lib1528.c`
- **Purpose:** Tests separate proxy header (`Proxy-User-Agent`) with normal HTTP header.
- **Important symbols/config:** `CURLOPT_PROXYHEADER`, `CURLHEADER_SEPARATE`.
- **Dependencies:** proxy transport.
- **Integration role:** Validates proxy-specific header emission.
- **Risks / study notes:** If proxy chain normalizes headers, assertion must rely on fixture logs.

## `sources/base-system/curl/tests/libtest/lib1529.c`
- **Purpose:** Malformed URL/proxy request robustness test.
- **Important symbols/config:** constructs `bURL` embedding HTTP syntax into URL string.
- **Dependencies:** proxy parsing and request path sanitization.
- **Integration role:** Negative test around request-line injection/odd URL handling.
- **Risks / study notes:** Primarily behavior-observation; expected failure mode is fixture-dependent.

## `sources/base-system/curl/tests/libtest/lib1530.c`
- **Purpose:** Tests failure handling when custom open-socket callback returns `CURL_SOCKET_BAD`.
- **Important symbols/config:** `CURLOPT_OPENSOCKETFUNCTION = opensocket`.
- **Dependencies:** socket open callback path.
- **Integration role:** Error-path coverage for connection creation failures.
- **Risks / study notes:** Uses unroutable static URL; failures should come from callback path first.

## `sources/base-system/curl/tests/libtest/lib1531.c`
- **Purpose:** Multi interface POST with binary data (including NUL) and manual event loop.
- **Important symbols/config:** `CURLOPT_POSTFIELDSIZE_LARGE`, `curl_multi_fdset`/`select` fallback handling (`maxfd==-1`).
- **Dependencies:** multi API, timeout loops.
- **Integration role:** Validates binary POST correctness and event loop pattern.
- **Risks / study notes:** Manual loop robustness relies on correct timeout/select handling.

## `sources/base-system/curl/tests/libtest/lib1532.c`
- **Purpose:** Validates `CURLINFO_RESPONSE_CODE` after request and after `curl_easy_reset`.
- **Important symbols/config:** expects 200 before reset, 0 after reset.
- **Dependencies:** easy perform/getinfo/reset path.
- **Integration role:** Regression guard for stale response code state.
- **Risks / study notes:** Assumes fixture returns 200.

## `sources/base-system/curl/tests/libtest/lib1533.c`
- **Purpose:** Tests `CURLOPT_KEEP_SENDING_ON_ERROR` and whether connection remains reusable after early server error.
- **Important symbols/config:** paused read until response headers arrive, checks `CURLINFO_NUM_CONNECTS` across repeated requests.
- **Dependencies:** callback-driven POST path.
- **Integration role:** Ensures body-drain behavior impacts connection reuse as designed.
- **Risks / study notes:** Connection-count expectation is subtle; backend/proxy differences can affect reuse.

## `sources/base-system/curl/tests/libtest/lib1534.c`
- **Purpose:** Verifies `CURLINFO_FILETIME` initialization/reset/duphandle behavior and HTTP filetime retrieval.
- **Important symbols/config:** expected `-1` init/reset/dupe; expected fixture filetime `30`.
- **Dependencies:** `CURLOPT_FILETIME`, getinfo lifecycle.
- **Integration role:** State-management regression test for filetime metadata.
- **Risks / study notes:** Relies on fixture timestamp contract.

## `sources/base-system/curl/tests/libtest/lib1535.c`
- **Purpose:** Verifies `CURLINFO_PROTOCOL` lifecycle semantics.
- **Important symbols/config:** expected `0` before transfer/reset/dupe; expected `CURLPROTO_HTTP` after HTTP fetch.
- **Dependencies:** protocol info reporting.
- **Integration role:** Metadata reset/initialization regression coverage.
- **Risks / study notes:** Depends on URL scheme/fixture staying HTTP.

## `sources/base-system/curl/tests/libtest/lib1536.c`
- **Purpose:** Verifies `CURLINFO_SCHEME` lifecycle semantics.
- **Important symbols/config:** expected `NULL` before transfer/reset/dupe; expected `"http"` after transfer.
- **Dependencies:** scheme info reporting.
- **Integration role:** Complements protocol/filetime info-state tests.
- **Risks / study notes:** Uses `memcmp(..., "http", 5)` (includes terminator), which is strict but intentional.

## `sources/base-system/curl/tests/libtest/lib1537.c`
- **Purpose:** Tests escape/unescape APIs (new and deprecated) including odd lengths.
- **Important symbols/config:** `curl_easy_escape`, `curl_escape`, `curl_easy_unescape`, `curl_unescape`.
- **Dependencies:** utility string APIs only.
- **Integration role:** Encoding/decoding correctness and API compatibility check.
- **Risks / study notes:** Uses binary-like input and `strlen` on deprecated unescape output; primarily diagnostic.

## `sources/base-system/curl/tests/libtest/lib1538.c`
- **Purpose:** Enumerates and prints strerror mappings for easy/multi/share/url codes, including out-of-range casts.
- **Important symbols/config:** loops from enum start to `*_LAST`, intentional `INT_MAX/-INT_MAX` casts.
- **Dependencies:** error-string APIs.
- **Integration role:** Guards against crashes/UB in strerror handling.
- **Risks / study notes:** Not strict pass/fail on message content; mostly smoke safety.

## `sources/base-system/curl/tests/libtest/lib1540.c`
- **Purpose:** Tests paused write callback resumed later from xferinfo callback.
- **Important symbols/config:** write callback returns `CURL_WRITEFUNC_PAUSE` once; xferinfo unpauses on second callback while halted.
- **Dependencies:** progress callback path + pause API.
- **Integration role:** Ensures pause/resume interplay across callback types works.
- **Risks / study notes:** Assumes xferinfo continues firing while paused.

## `sources/base-system/curl/tests/libtest/lib1541.c`
- **Purpose:** Validates timing/info metrics availability during first header callback and after completion.
- **Important symbols/config:** checks `CONNECT/PRETRANSFER/STARTTRANSFER/TOTAL/SPEED/APPCONNECT/POSTTRANSFER` `_TIME_T`/speed infos.
- **Dependencies:** getinfo timing internals.
- **Integration role:** Regression for early `CURLINFO_*` access correctness (notably issue context in comments).
- **Risks / study notes:** No TLS expected in fixture (`APPCONNECT==0`), so HTTPS fixture would invalidate assumptions.

## `sources/base-system/curl/tests/libtest/lib1542.c`
- **Purpose:** Tests `CURLOPT_MAXLIFETIME_CONN` connection aging and forced reconnect behavior.
- **Important symbols/config:** four sequential performs, 2s wait before setting max lifetime to 1s.
- **Dependencies:** connection cache reuse logic, debug trace output.
- **Integration role:** Validates connection lifetime policy enforcement.
- **Risks / study notes:** Timing-dependent; behavior assumes connection age tracking granularity and stable fixture responsiveness.

