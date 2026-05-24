### `sources/base-system/curl/tests/libtest/lib1973.c`
- **Purpose:** Exercise AWS SigV4 signing on a POST request with explicit JSON content type.
- **Key symbols/config:** `CURLOPT_POSTFIELDS`, `CURLOPT_AWS_SIGV4`, `CURLOPT_USERPWD`, optional `CURLOPT_CONNECT_TO` via `libtest_arg2`.
- **Dependencies/integration/risk notes:** Uses libtest harness helpers (`test_setopt`, `curl_mfprintf`); validates easy-handle setup/cleanup path. Only first `curl_slist_append` result is checked, later list appends are not.

### `sources/base-system/curl/tests/libtest/lib1974.c`
- **Purpose:** Minimal AWS SigV4 signed request path (no custom body/header list).
- **Key symbols/config:** `CURLOPT_AWS_SIGV4`, `CURLOPT_USERPWD`, `CURLOPT_URL`, optional `CURLOPT_CONNECT_TO`.
- **Dependencies/integration/risk notes:** Serves as baseline against 1973/1975 variations; depends on harness globals `libtest_arg2`. No explicit response validation beyond `curl_easy_perform` return.

### `sources/base-system/curl/tests/libtest/lib1975.c`
- **Purpose:** Test signed zero-byte upload behavior (S3-style hash handling).
- **Key symbols/config:** `CURLOPT_UPLOAD`, `CURLOPT_READFUNCTION` returning `0`, explicit `X-Amz-Content-Sha256` empty-body hash header.
- **Dependencies/integration/risk notes:** Extends SigV4 coverage to upload mode; optional `CONNECT_TO`. Second `curl_slist_append` result is not checked, so OOM on that append can be silent.

### `sources/base-system/curl/tests/libtest/lib1977.c`
- **Purpose:** Verify `CURLOPT_CURLU` handle mutability across transfers.
- **Key symbols/config:** `curl_url_set` on `CURLUPART_URL`/`CURLUPART_QUERY`, `CURLU_APPENDQUERY`, `CURLINFO_EFFECTIVE_URL`.
- **Dependencies/integration/risk notes:** Confirms that changing a previously assigned `CURLU` object affects later transfers without re-setting `CURLOPT_CURLU`; good regression test for URL object lifetime semantics.

### `sources/base-system/curl/tests/libtest/lib1978.c`
- **Purpose:** Stress duplicate/custom header merge behavior for SigV4 canonicalization edge cases.
- **Key symbols/config:** Many duplicate/case-variant/no-colon headers in one `curl_slist`, `CURLOPT_UPLOAD`, `CURLOPT_AWS_SIGV4`.
- **Dependencies/integration/risk notes:** Targets header normalization logic under messy inputs. Many `curl_slist_append` calls are unchecked, so list-build failures could reduce test coverage silently.

### `sources/base-system/curl/tests/libtest/lib2023.c`
- **Purpose:** Test auth retry/fallback flows across wrong/right credentials and scheme changes.
- **Key symbols/config:** `parse_auth_name` (`basic`/`digest`/`ntlm`), `CURLOPT_HTTPAUTH`, `CURLOPT_USERPWD`, URL suffix sequencing (`%04d`).
- **Dependencies/integration/risk notes:** Relies on `libtest_arg2`/`libtest_arg3` for scheme selection; validates state transitions when reusing and recreating easy handles.

### `sources/base-system/curl/tests/libtest/lib2032.c`
- **Purpose:** Reproduce/check NTLM connection-stickiness issue in multi mode (known bug mention).
- **Key symbols/config:** `MAX_EASY_HANDLES=3`, callback tracks `CURLINFO_LASTSOCKET` per easy, mixed `CURLAUTH_BASIC`/`CURLAUTH_NTLM`, `CURLOPT_FRESH_CONNECT`.
- **Dependencies/integration/risk notes:** Manual multi loop (`multi_fdset`/`select_test`), timeout watchdog, socket mapping assertions. High value regression for connection reuse/switch bugs.

### `sources/base-system/curl/tests/libtest/lib2082.c`
- **Purpose:** Validate prereq callback behavior (`CURLOPT_PREREQFUNCTION`) including abort and redirect scenarios.
- **Key symbols/config:** `struct prcs`, `prereq_callback`, URL fragment toggles `#ipv6`, `#err`, `#redir`.
- **Dependencies/integration/risk notes:** Tests callback argument formatting and abort path (`CURL_PREREQFUNC_ABORT`). Assumes test server URLs embed behavior selectors.

### `sources/base-system/curl/tests/libtest/lib2301.c`
- **Purpose:** WebSocket raw-mode callback test with manual PING->PONG response.
- **Key symbols/config:** `CURLOPT_WS_OPTIONS = CURLWS_RAW_MODE`, write callback inspects frame bytes, `curl_ws_send` of raw pong bytes.
- **Dependencies/integration/risk notes:** Compiles only when WebSocket support enabled. Callback directly peeks at first byte (`0x89`), so it assumes complete raw frame header availability in callback chunks.

### `sources/base-system/curl/tests/libtest/lib2302.c`
- **Purpose:** Validate WebSocket metadata retrieval in callback mode and frame-boundary aggregation behavior.
- **Key symbols/config:** `curl_ws_meta`, `struct ws_data`, `flush_data`, `RECFLAGS` printing.
- **Dependencies/integration/risk notes:** Buffers up to `1 MiB`; flushes when metadata changes. Good for checking `meta->flags` consistency across fragmented callback deliveries.

### `sources/base-system/curl/tests/libtest/lib2304.c`
- **Purpose:** WebSocket connect-only mode interaction (recv arbitrary frame, ping/pong loop, close).
- **Key symbols/config:** `CURLOPT_CONNECT_ONLY=2L`, `curl_ws_recv`, helper calls `ws_send_ping`, `ws_recv_pong`, `ws_close`.
- **Dependencies/integration/risk notes:** Depends on helper functions from libtest framework. Exercises non-callback ws API after handshake.

### `sources/base-system/curl/tests/libtest/lib2306.c`
- **Purpose:** Ensure easy handle reuse works when second transfer changes URL and may fail.
- **Key symbols/config:** First `curl_easy_perform(URL)`, second perform using `libtest_arg2`.
- **Dependencies/integration/risk notes:** Simple regression for state leakage between sequential performs on one handle.

### `sources/base-system/curl/tests/libtest/lib2308.c`
- **Purpose:** Verify write-callback hard error maps to `CURLE_WRITE_ERROR`.
- **Key symbols/config:** Callback returns `CURL_WRITEFUNC_ERROR`.
- **Dependencies/integration/risk notes:** Test prints expected-vs-actual but always returns `CURLE_OK`; pass/fail likely asserted by expected output matching, not by function return code.

### `sources/base-system/curl/tests/libtest/lib2309.c`
- **Purpose:** Verify `curl_easy_duphandle` preserves behavior/options leading to write error.
- **Key symbols/config:** Source handle sets callback returning `CURL_WRITEFUNC_ERROR`, proxy/netrc options, then perform on duplicated handle.
- **Dependencies/integration/risk notes:** Like 2308, it logs expected result and returns `CURLE_OK`; harness output comparison is critical.

### `sources/base-system/curl/tests/libtest/lib2402.c`
- **Purpose:** Multi/easy sequential HTTP/2 transfer scenario emphasizing connection cache pressure.
- **Key symbols/config:** `NUM_HANDLES`, `CURLMOPT_MAXCONNECTS=1`, per-handle `CURLOPT_PIPEWAIT`, `CURLOPT_RESOLVE`.
- **Dependencies/integration/risk notes:** Uses TLS with verification disabled and static resolve mapping from `libtest_arg2/3`; checks reuse/timing behavior under constrained pool.

### `sources/base-system/curl/tests/libtest/lib2404.c`
- **Purpose:** Same pattern as 2402 plus HTTP/2 stream weight option coverage.
- **Key symbols/config:** `CURLOPT_STREAM_WEIGHT` set to `i+128`.
- **Dependencies/integration/risk notes:** Validates stream-priority option plumbing in multi sequencing path.

### `sources/base-system/curl/tests/libtest/lib2405.c`
- **Purpose:** API-level validation of `curl_multi_waitfds` semantics and error codes.
- **Key symbols/config:** Tests bad-argument cases, capacity queries (`ufds=NULL,size=0`), OOM cases, expected fd-count differences for HTTP1/HTTP2/multiplex.
- **Dependencies/integration/risk notes:** Branches by `testnum` (`2405` vs `2407`, `USE_HTTP2`). Strong contract test for new waitfds API behavior.

### `sources/base-system/curl/tests/libtest/lib2502.c`
- **Purpose:** Multi transfer test over HTTP/3-only connections with controlled DNS and cert.
- **Key symbols/config:** `CURL_HTTP_VERSION_3ONLY`, `CURLOPT_CAINFO` from `libtest_arg4`, debug callback from `testtrace.h`.
- **Dependencies/integration/risk notes:** Similar structure to 240x tests but QUIC path; useful for reuse/connect churn behavior in H3.

### `sources/base-system/curl/tests/libtest/lib2504.c`
- **Purpose:** Cookie handling across requests when first request uses forged `Host:` header and second does not.
- **Key symbols/config:** `CURLOPT_COOKIEFILE=""`, custom header list, `CURLINFO_COOKIELIST` dumping.
- **Dependencies/integration/risk notes:** Security-relevant cookie domain/host isolation regression check.

### `sources/base-system/curl/tests/libtest/lib2505.c`
- **Purpose:** Check handle behavior when toggling redirect-following and autoreferer across requests.
- **Key symbols/config:** `CURLOPT_AUTOREFERER=1`, `CURLOPT_FOLLOWLOCATION` on then off.
- **Dependencies/integration/risk notes:** Exercises persistence/reset of redirect-related internal state.

### `sources/base-system/curl/tests/libtest/lib2506.c`
- **Purpose:** Validate proxy+netrc+redirect auth interactions.
- **Key symbols/config:** `CURLOPT_PROXY=URL`, target `libtest_arg2`, netrc file `libtest_arg3`, `CURLOPT_UNRESTRICTED_AUTH=1`.
- **Dependencies/integration/risk notes:** Explicit comment states unrestricted auth should not affect netrc-driven creds; good policy regression case.

### `sources/base-system/curl/tests/libtest/lib2700.c`
- **Purpose:** Deep WebSocket frame-loopback verifier using connect-only API and frame metadata assertions.
- **Key symbols/config:** Helpers `recv_header/recv_chunk/send_header/send_chunk`, assertions on `meta->flags/offset/bytesleft`, optional `CURLWS_NOAUTOPONG`.
- **Dependencies/integration/risk notes:** High-signal protocol conformance test; heavy use of `assert` means behavior differs in non-assert builds.

### `sources/base-system/curl/tests/libtest/lib3010.c`
- **Purpose:** Validate `CURLINFO_RETRY_AFTER` and redirect URL retrieval/reset behavior.
- **Key symbols/config:** `CURLINFO_REDIRECT_URL`, `CURLINFO_RETRY_AFTER`, `curl_easy_reset`.
- **Dependencies/integration/risk notes:** Ensures info fields are meaningful after transfer and cleared/reinitialized after reset.

### `sources/base-system/curl/tests/libtest/lib3025.c`
- **Purpose:** Test custom HTTP 200 aliases.
- **Key symbols/config:** `CURLOPT_HTTP200ALIASES` with `"ICY 200 OK"`.
- **Dependencies/integration/risk notes:** Legacy/streaming server compatibility path coverage.

### `sources/base-system/curl/tests/libtest/lib3026.c`
- **Purpose:** Stress concurrent `curl_global_init`/`curl_global_cleanup` thread safety.
- **Key symbols/config:** `NUM_THREADS=100`, platform-specific thread code, verifies `CURL_VERSION_THREADSAFE`.
- **Dependencies/integration/risk notes:** Cross-platform compile-time branches (Win32/pthreads/none); validates feature flag consistency with actual behavior.

### `sources/base-system/curl/tests/libtest/lib3027.c`
- **Purpose:** Ensure failed FTP filetime lookup yields `filetime == -1`.
- **Key symbols/config:** `CURLOPT_FILETIME`, `CURLINFO_FILETIME`, comment references MDTM 550.
- **Dependencies/integration/risk notes:** Protocol-specific expectation; returns non-OK sentinel if filetime unexpectedly set.

### `sources/base-system/curl/tests/libtest/lib3033.c`
- **Purpose:** Verify `CURLMOPT_NETWORK_CHANGED` clears connection pool and affects reuse as expected.
- **Key symbols/config:** `CURLMNWC_CLEAR_CONNS`, `CURLINFO_NUM_CONNECTS`, repeated request helper `t3033_req_test`.
- **Dependencies/integration/risk notes:** Strong integration check for network-change signaling semantics across three request phases.

### `sources/base-system/curl/tests/libtest/lib3034.c`
- **Purpose:** Confirm rewind-failure state from redirected upload is cleared by `curl_easy_reset`.
- **Key symbols/config:** Upload with `CURLOPT_READFUNCTION` only (no seek), expects `CURLE_SEND_FAIL_REWIND`, then reset and plain second request.
- **Dependencies/integration/risk notes:** Regression for stale error/transfer-state carryover across resets.

### `sources/base-system/curl/tests/libtest/lib3100.c`
- **Purpose:** RTSP DESCRIBE request with auth configuration.
- **Key symbols/config:** `CURLOPT_RTSP_STREAM_URI`, `CURLOPT_RTSP_REQUEST=CURL_RTSPREQ_DESCRIBE`, username/password.
- **Dependencies/integration/risk notes:** Protocol-specific easy API coverage; maps non-OK transfer to test major error.

### `sources/base-system/curl/tests/libtest/lib3101.c`
- **Purpose:** Authenticated request with redirect protocol restriction.
- **Key symbols/config:** `CURLOPT_REDIR_PROTOCOLS_STR="https"`, `CURLAUTH_ANY`, user/pass.
- **Dependencies/integration/risk notes:** Security-oriented redirect policy test.

### `sources/base-system/curl/tests/libtest/lib3102.c`
- **Purpose:** Check certificate chain ordering using certificate metadata.
- **Key symbols/config:** `CURLOPT_CERTINFO`, `CURLINFO_CERTINFO`, issuer/subject parsing in `is_chain_in_order`.
- **Dependencies/integration/risk notes:** Verification is string-based and tolerant of `CURLE_GOT_NOTHING`; good for backend TLS cert list ordering regressions.

### `sources/base-system/curl/tests/libtest/lib3103.c`
- **Purpose:** Cookie-sharing regression with share object and proxy path.
- **Key symbols/config:** `curl_share_setopt(..., CURL_LOCK_DATA_COOKIE)`, injected session cookie via `CURLOPT_COOKIELIST`.
- **Dependencies/integration/risk notes:** Exercises shared cookie store behavior when performing through proxy URL.

### `sources/base-system/curl/tests/libtest/lib3104.c`
- **Purpose:** Load Netscape-format cookie into shared cookie storage and perform proxied request.
- **Key symbols/config:** `CURLOPT_COOKIELIST` tab-delimited cookie line for `example.com`.
- **Dependencies/integration/risk notes:** Complements 3103 with alternate cookie injection format.

### `sources/base-system/curl/tests/libtest/lib3105.c`
- **Purpose:** Check behavior of removing same easy handle from multi twice.
- **Key symbols/config:** `curl_multi_remove_handle` called twice; failure flags unexpected behavior.
- **Dependencies/integration/risk notes:** Targets API robustness/idempotency edge case.

### `sources/base-system/curl/tests/libtest/lib3207.c`
- **Purpose:** Stress shared SSL session cache across many threaded transfers.
- **Key symbols/config:** `THREAD_SIZE=16`, `PER_THREAD_SIZE=8`, share object with `CURL_LOCK_DATA_SSL_SESSION`, custom lock/unlock callbacks.
- **Dependencies/integration/risk notes:** Uses `curl_threads.h` abstractions; critical for thread-safe share locking correctness and session reuse stability.

### `sources/base-system/curl/tests/libtest/lib3208.c`
- **Purpose:** Verify a single easy handle can be used in sequence: easy->multi->easy.
- **Key symbols/config:** First `curl_easy_perform`, then `multi_add_handle` + multi loop, then third `curl_easy_perform`.
- **Dependencies/integration/risk notes:** Exercises handle state transitions across APIs and unconventional cleanup ordering.

### `sources/base-system/curl/tests/libtest/lib500.c`
- **Purpose:** General transfer/timing ordering test plus optional socket open/close callback accounting.
- **Key symbols/config:** `tst_opensocket`/`tst_closesocket`, `CURLINFO_PRIMARY_IP`, multiple `*_TIME_T` infos written to file `libtest_arg2`.
- **Dependencies/integration/risk notes:** Multi-test utility file (`testnum`-gated behavior like active FTP/callback setup); verifies monotonic timing relationships, not absolute times.

### `sources/base-system/curl/tests/libtest/lib501.c`
- **Purpose:** Validate `CURLOPT_MAXREDIRS=-1` is accepted.
- **Key symbols/config:** Sets `CURLOPT_HEADER`, `CURLOPT_MAXREDIRS` only.
- **Dependencies/integration/risk notes:** Minimal option-path test; no explicit URL assignment in snippet suggests harness/default context dependence.

### `sources/base-system/curl/tests/libtest/lib502.c`
- **Purpose:** Basic single-transfer multi-interface loop.
- **Key symbols/config:** `multi_perform` + `multi_fdset` + `select_test`, proper cleanup sequence type PA.
- **Dependencies/integration/risk notes:** Foundational reference for many later multi tests.

### `sources/base-system/curl/tests/libtest/lib503.c`
- **Purpose:** Reproduce HTTPS-over-proxy-with-auth scenario from historical bug report.
- **Key symbols/config:** Proxy URL (`libtest_arg2`), `CURLOPT_HTTPPROXYTUNNEL`, proxy user/pass with encoded characters.
- **Dependencies/integration/risk notes:** Regression for proxy auth/tunneling behavior in multi event loop.

### `sources/base-system/curl/tests/libtest/lib504.c`
- **Purpose:** Ensure no hang when proxy port is bad/unreachable.
- **Key symbols/config:** Bad proxy from `libtest_arg2`, multi loop with explicit `curl_multi_wait` phase.
- **Dependencies/integration/risk notes:** Historical hang regression; expected completion path checks `curl_multi_info_read`.

### `sources/base-system/curl/tests/libtest/lib505.c`
- **Purpose:** FTP upload followed by server-side rename via `POSTQUOTE`.
- **Key symbols/config:** Local file open/stat (`libtest_arg2`), `CURLOPT_POSTQUOTE` commands `RNFR`/`RNTO`, `CURLOPT_INFILESIZE_LARGE`.
- **Dependencies/integration/risk notes:** Covers upload + FTP command sequencing and file-precondition error handling.

### `sources/base-system/curl/tests/libtest/lib506.c`
- **Purpose:** Share interface locking/cookie+DNS sharing exercise with simulated threaded runs and cookie persistence.
- **Key symbols/config:** `CURLSHOPT_LOCKFUNC/UNLOCKFUNC/USERDATA`, cookie injection (`ALL/SESS/FLUSH/RELOAD`), expected share cleanup-in-use failure path.
- **Dependencies/integration/risk notes:** Strong integration test for shared state lifecycle; thread routine is called directly here (simulated, not actual concurrent threads).

### `sources/base-system/curl/tests/libtest/lib507.c`
- **Purpose:** Multi transfer completion and message retrieval test with unconventional cleanup ordering.
- **Key symbols/config:** Standard multi loop, retrieves result via `curl_multi_info_read`.
- **Dependencies/integration/risk notes:** Explicitly tagged “undocumented cleanup sequence - type UA” to test robustness to cleanup order.

### `sources/base-system/curl/tests/libtest/lib508.c`
- **Purpose:** POST upload with custom read callback returning one byte at a time.
- **Key symbols/config:** `CURLOPT_POSTFIELDSIZE`, `CURLOPT_READFUNCTION`, `CURLOPT_READDATA`.
- **Dependencies/integration/risk notes:** Verifies libcurl handles tiny incremental producer correctly.

### `sources/base-system/curl/tests/libtest/lib509.c`
- **Purpose:** Validate `curl_global_init_mem` custom allocator hooks are used.
- **Key symbols/config:** Custom `malloc/free/realloc/strdup/calloc`, `seen` counter, `curl_easy_escape` to force allocations.
- **Dependencies/integration/risk notes:** Memory API presence/activation test, not a leak or correctness stress test.

### `sources/base-system/curl/tests/libtest/lib510.c`
- **Purpose:** Chunked transfer POST with callback-supplied chunks.
- **Key symbols/config:** Header `"Transfer-Encoding: chunked"`, staged read callback payloads, optional digest auth for `testnum==565`.
- **Dependencies/integration/risk notes:** Exercises chunked upload framing and optional auth interplay.

### `sources/base-system/curl/tests/libtest/lib511.c`
- **Purpose:** HEAD-like request (`NOBODY`) plus filetime query behavior.
- **Key symbols/config:** `CURLOPT_FILETIME`, `CURLOPT_NOBODY`, verbose mode.
- **Dependencies/integration/risk notes:** Simple option combination regression.

### `sources/base-system/curl/tests/libtest/lib512.c`
- **Purpose:** Validate `curl_easy_duphandle` works after setting base options on original handle.
- **Key symbols/config:** Dup from handle with verbose/header options, set URL on dup, perform dup.
- **Dependencies/integration/risk notes:** Returns custom numeric codes cast to `CURLcode`; harness must interpret non-standard return mapping.

### `sources/base-system/curl/tests/libtest/lib513.c`
- **Purpose:** Ensure aborted read callback path is handled.
- **Key symbols/config:** Read callback returns `CURL_READFUNC_ABORT` during POST.
- **Dependencies/integration/risk notes:** Upload-abort error propagation regression.

### `sources/base-system/curl/tests/libtest/lib514.c`
- **Purpose:** Reproduce option-transition bug class: configure POST then switch to HEAD (`NOBODY`) before perform.
- **Key symbols/config:** `CURLOPT_POSTFIELDS`, `CURLOPT_POSTFIELDSIZE`, `CURLOPT_POST`, then `CURLOPT_NOBODY=1`.
- **Dependencies/integration/risk notes:** Checks that stale POST state does not corrupt later method selection.

### `sources/base-system/curl/tests/libtest/lib515.c`
- **Purpose:** Zero-byte POST via `POSTFIELDS=NULL` and size `0`.
- **Key symbols/config:** `CURLOPT_POSTFIELDSIZE=0L`, verbose/header.
- **Dependencies/integration/risk notes:** Validates empty body handling without read callback.

### `sources/base-system/curl/tests/libtest/lib516.c`
- **Purpose:** Zero-byte form post behavior via legacy `CURLOPT_HTTPPOST=NULL`.
- **Key symbols/config:** `CURLOPT_HTTPPOST` legacy API.
- **Dependencies/integration/risk notes:** Primarily backward-compat path coverage.

### `sources/base-system/curl/tests/libtest/lib517.c`
- **Purpose:** Large parser conformance suite for `curl_getdate`.
- **Key symbols/config:** Extensive date corpus, expected epoch outputs including malformed strings, timezone variants, 32/64-bit `time_t` conditionals.
- **Dependencies/integration/risk notes:** High-value deterministic parser regression test; some expectations intentionally reflect parser quirks (not strict RFC-only behavior).

### `sources/base-system/curl/tests/libtest/lib518.c`
- **Purpose:** Stress transfer behavior with very high number of open FDs (including >`FD_SETSIZE` contexts).
- **Key symbols/config:** `getrlimit/setrlimit`, bulk `dup`, precheck mode when URL is `"check"`, platform-specific `/dev/null` handling.
- **Dependencies/integration/risk notes:** Environment-sensitive and heavy; many guarded skip/fail paths. Validates libcurl behavior under FD pressure and stdio/select limitations.

### `sources/base-system/curl/tests/libtest/lib519.c`
- **Purpose:** Verify credential updates on reused easy handle apply to subsequent transfer.
- **Key symbols/config:** Two sequential performs with different `CURLOPT_USERPWD`.
- **Dependencies/integration/risk notes:** State replacement regression for auth fields.

### `sources/base-system/curl/tests/libtest/lib520.c`
- **Purpose:** Basic FILETIME-enabled request path.
- **Key symbols/config:** `CURLOPT_FILETIME`, verbose mode.
- **Dependencies/integration/risk notes:** Lightweight option plumbing check.

### `sources/base-system/curl/tests/libtest/lib521.c`
- **Purpose:** Validate custom port option setting from CLI arg parsing.
- **Key symbols/config:** `curlx_str_number` parse `libtest_arg2`, `CURLOPT_PORT`, `CURLOPT_USERPWD`.
- **Dependencies/integration/risk notes:** Includes bounds guard (`<=0xffff`); returns major-bad on parse/init failures.

### `sources/base-system/curl/tests/libtest/lib523.c`
- **Purpose:** Exercise interaction between proxy use and explicit destination port override.
- **Key symbols/config:** `CURLOPT_PROXY=libtest_arg2`, `CURLOPT_PORT=19999`.
- **Dependencies/integration/risk notes:** Proxy routing/target port handling regression.

### `sources/base-system/curl/tests/libtest/lib524.c`
- **Purpose:** Minimal upload-mode request with no payload source configured.
- **Key symbols/config:** `CURLOPT_UPLOAD=1`, verbose.
- **Dependencies/integration/risk notes:** Likely tests default read behavior/error path for upload without provided data.

### `sources/base-system/curl/tests/libtest/lib525.c`
- **Purpose:** FTP upload via multi interface; also validates cleanup sequence variants (`525` vs `529`).
- **Key symbols/config:** Upload file from `libtest_arg2`, active FTP (`CURLOPT_FTPPORT "-"`), multi loop.
- **Dependencies/integration/risk notes:** Combines file I/O prechecks with API-lifecycle ordering coverage.

### `sources/base-system/curl/tests/libtest/lib526.c`
- **Purpose:** Serial multi transfers across many handles to verify persistent connection reuse and lifecycle edge cases.
- **Key symbols/config:** Variant behavior by `testnum` (`526`,`527`,`528`,`532`), optional handle reset/re-add path.
- **Dependencies/integration/risk notes:** Intentionally includes abusive cleanup pattern in `527` (cleanup without remove) to ensure robustness.

### `sources/base-system/curl/tests/libtest/lib530.c`
- **Purpose:** Ensure transfer abort behavior is correct when multi socket/timer callbacks return errors.
- **Key symbols/config:** Custom `CURLMOPT_SOCKETFUNCTION`/`CURLMOPT_TIMERFUNCTION`, configurable fail-at call counters, manual fd tracking arrays.
- **Dependencies/integration/risk notes:** Comprehensive event-loop integration test for multi_socket API error propagation; intentionally runs several failure scenarios.

### `sources/base-system/curl/tests/libtest/lib533.c`
- **Purpose:** Reuse one easy handle in multi for two sequential URLs, both with `FAILONERROR`.
- **Key symbols/config:** remove/reset/re-add handle pattern, second URL from `libtest_arg2`.
- **Dependencies/integration/risk notes:** Tests reset correctness and handle reuse after an initial transfer.

### `sources/base-system/curl/tests/libtest/lib536.c`
- **Purpose:** Validate `NOPROXY` bypass logic and report proxy usage status.
- **Key symbols/config:** `CURLOPT_PROXY=URL`, `CURLOPT_NOPROXY="goingdirect.com"`, `CURLINFO_USED_PROXY`, `CURLOPT_RESOLVE`.
- **Dependencies/integration/risk notes:** Useful integration check for proxy decision engine with deterministic DNS mapping via `libtest_arg3`.

### `sources/base-system/curl/tests/libtest/lib537.c`
- **Purpose:** Stress behavior near file-descriptor exhaustion (different from 518’s higher-FD focus).
- **Key symbols/config:** rlimit probing, many `dup` opens leaving safety margin, precheck mode on URL `"check"`.
- **Dependencies/integration/risk notes:** Very environment-dependent and can be expensive; contains skip logic for extreme soft limits and select/poll constraints.

### `sources/base-system/curl/tests/libtest/lib539.c`
- **Purpose:** Regression around FTP directory-state handling when switching `FTP_FILEMETHOD` between requests.
- **Key symbols/config:** First transfer `CURLFTPMETHOD_SINGLECWD`, second `CURLFTPMETHOD_NOCWD` + `CURLOPT_QUOTE "SYST"` + new URL from `libtest_arg2`.
- **Dependencies/integration/risk notes:** Targets internal FTP path-depth bookkeeping (`dirdepth`/`dirs`) after method switch on reused handle.
