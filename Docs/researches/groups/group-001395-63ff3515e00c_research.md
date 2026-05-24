### `sources/base-system/curl/tests/libtest/lib540.c`
- **Purpose:** Replays a proxy-auth request twice over a shared multi handle, with a custom `Host:` header, to validate reuse/cleanup behavior.
- **Key symbols/config:** `t540_curl[2]`, `init()`, `loop()`, `CURLOPT_PROXY*`, `CURLOPT_PROXYAUTH=CURLAUTH_ANY`, custom header via `CURLOPT_HTTPHEADER`.
- **Dependencies/integration:** Uses libtest harness wrappers (`res_easy_setopt`, `res_multi_perform`, timeout helpers) and multi API message draining (`curl_multi_info_read`).
- **Risks/study notes:** Fixed buffer for `Host:` (`char buffer[246]`) is intentionally naive; cleanup loop removes/cleans handles even if already NULL; good file for studying “multi + explicit cleanup sequence”.

### `sources/base-system/curl/tests/libtest/lib541.c`
- **Purpose:** Runs two FTP uploads on one easy handle; second upload intentionally sends no content (file pointer at EOF).
- **Key symbols/config:** `CURLOPT_UPLOAD`, `CURLOPT_READDATA`, file size via `fstat`, second `curl_easy_perform()` without rewind.
- **Dependencies/integration:** Depends on local input file (`libtest_arg2`) and stdio wrappers (`curlx_fopen`, `curlx_fstat`).
- **Risks/study notes:** Confirms behavior when upload source is exhausted; no explicit `CURLOPT_INFILESIZE` set, so server/protocol behavior may vary.

### `sources/base-system/curl/tests/libtest/lib542.c`
- **Purpose:** Exercises FTP request with `NOBODY` enabled and response headers disabled.
- **Key symbols/config:** `CURLOPT_NOBODY=1L`, `CURLOPT_HEADER=0L`, verbose transfer.
- **Dependencies/integration:** Straight easy-interface smoke test.
- **Risks/study notes:** Minimal coverage but useful for HEAD-like FTP control flow differences.

### `sources/base-system/curl/tests/libtest/lib543.c`
- **Purpose:** Regression test for escaping binary and edge-case strings.
- **Key symbols/config:** `curl_easy_escape()` called with binary bytes, empty string, and explicit short length (`" 123", 3`).
- **Dependencies/integration:** No network use (`URL` unused); purely API behavior test.
- **Risks/study notes:** Good reference for length-sensitive escaping semantics and allocation/free expectations.

### `sources/base-system/curl/tests/libtest/lib544.c`
- **Purpose:** Validates `CURLOPT_COPYPOSTFIELDS` copy semantics with embedded NUL and post-dup-handle behavior.
- **Key symbols/config:** `teststring_init` with embedded `'\0'`, optional `CURLOPT_POSTFIELDSIZE` (for test 545), `curl_easy_duphandle`.
- **Dependencies/integration:** Sends one POST after mutating original buffer to `"FAIL"` to detect non-copy bugs.
- **Risks/study notes:** Without `POSTFIELDSIZE`, embedded NUL truncation is expected; this is explicitly part of coverage.

### `sources/base-system/curl/tests/libtest/lib547.c`
- **Purpose:** Proxy-auth POST using read/ioctl callbacks, including rewind via `CURLIOCMD_RESTARTREAD`.
- **Key symbols/config:** `t547_read_cb`, `t547_ioctl_callback`, `CURLOPT_IOCTLFUNCTION`, `CURLOPT_READFUNCTION`, `CURLOPT_POSTFIELDSIZE`.
- **Dependencies/integration:** Proxy credentials from `libtest_arg2/3`; alternate path for test 548 uses static `CURLOPT_POSTFIELDS`.
- **Risks/study notes:** Verifies callback-driven upload restart behavior under proxy auth negotiation.

### `sources/base-system/curl/tests/libtest/lib549.c`
- **Purpose:** Tests proxy transfer mode and optional ASCII transfer mode.
- **Key symbols/config:** `CURLOPT_PROXY_TRANSFER_MODE=1L`, optional `CURLOPT_TRANSFERTEXT`.
- **Dependencies/integration:** Proxy URL from `libtest_arg2`; easy interface.
- **Risks/study notes:** FTP/text-mode behavior can be backend/server specific.

### `sources/base-system/curl/tests/libtest/lib552.c`
- **Purpose:** Large POST (>64K) through proxy with callback upload and rewind handling.
- **Key symbols/config:** `databuf[70000]`, `t552_read_cb`, `ioctl_callback` resets `current_offset`, `CURLOPT_PROXYAUTH=CURLAUTH_ANY`.
- **Dependencies/integration:** Uses `testtrace` debug callback for protocol traces.
- **Risks/study notes:** Global static offset means statefulness; intended to catch auth-replay/rewind bugs for large initial POST bodies.

### `sources/base-system/curl/tests/libtest/lib553.c`
- **Purpose:** Stress test with very large request headers plus upload body.
- **Key symbols/config:** `NUM_HEADERS=8`, `SIZE_HEADERS=5000`, custom `Expect:` suppression header, `POSTLEN=40960`.
- **Dependencies/integration:** Callback `myreadfunc` provides upload bytes.
- **Risks/study notes:** Targets parser/buffer robustness around oversized headers and request composition.

### `sources/base-system/curl/tests/libtest/lib554.c`
- **Purpose:** Multipart form upload coverage using callback streams, old/new `curl_formadd` length options, plus abort callback variant.
- **Key symbols/config:** `t554_read_cb` (1 byte at a time), `t587_read_cb` returns `CURL_READFUNC_ABORT`, `t554_test_once(oldstyle)`.
- **Dependencies/integration:** Uses deprecated `curl_formadd`/`CURLOPT_HTTPPOST` API family.
- **Risks/study notes:** Legacy form API regression coverage; cross-links to test 587 abort-path behavior.

### `sources/base-system/curl/tests/libtest/lib555.c`
- **Purpose:** Multi-interface analogue of lib547 (proxy-auth POST with rewind callbacks).
- **Key symbols/config:** `t555_read_cb`, `t555_ioctl_callback`, manual `select` loop around `multi_perform`.
- **Dependencies/integration:** Uses harness multi wrappers and timeout guards.
- **Risks/study notes:** Good comparison point versus easy-interface behavior in 547.

### `sources/base-system/curl/tests/libtest/lib556.c`
- **Purpose:** Tests `CONNECT_ONLY` then raw HTTP request/response via `curl_easy_send/recv`.
- **Key symbols/config:** `CURLOPT_CONNECT_ONLY`, manual send/recv loop, optional second transfer when `testnum==696`.
- **Dependencies/integration:** Writes received bytes directly to stdout (`write`).
- **Risks/study notes:** Busy polling and partial I/O handling are intentional; useful for studying low-level socket-like libcurl API.

### `sources/base-system/curl/tests/libtest/lib557.c`
- **Purpose:** Comprehensive regression suite for internal `curl_mprintf` formatting behavior.
- **Key symbols/config:** Massive typed test matrices; checks for signed/unsigned widths, positional args, float limits, `curl_off_t`, oct/hex, return codes; caps like float width/precision 325 and max parameters 128.
- **Dependencies/integration:** Locale forced to `"C"` for numeric consistency.
- **Risks/study notes:** Architecture-dependent branches (`SIZEOF_LONG`); high-value file for portability and formatting parser edge cases.

### `sources/base-system/curl/tests/libtest/lib558.c`
- **Purpose:** Simple API smoke test for `curl_easy_escape(NULL, ...)` and allocation/free helpers.
- **Key symbols/config:** `curlx_malloc(558)`, `curlx_safefree`, escaping binary byte array.
- **Dependencies/integration:** No transfer performed.
- **Risks/study notes:** Validates null-handle escape usage and memory utility wrappers.

### `sources/base-system/curl/tests/libtest/lib559.c`
- **Purpose:** Exercises tiny receive buffer setting.
- **Key symbols/config:** `CURLOPT_BUFFERSIZE=1L`, `CURLOPT_HEADER=1L`.
- **Dependencies/integration:** Single easy transfer.
- **Risks/study notes:** Stresses internal buffering boundaries.

### `sources/base-system/curl/tests/libtest/lib560.c`
- **Purpose:** HTTPS download via multi interface (historical regression guard around 7.19.1-era issue).
- **Key symbols/config:** `CURLOPT_SSL_VERIFYPEER=0`, `CURLOPT_SSL_VERIFYHOST=0`, `multi_fdset/select` loop.
- **Dependencies/integration:** Uses harness timeout abort.
- **Risks/study notes:** Local test server may not reproduce latency-sensitive historical bug (noted in source comment).

### `sources/base-system/curl/tests/libtest/lib562.c`
- **Purpose:** Regression for FTP URL `;type=` handling when `CURLOPT_PORT` is set.
- **Key symbols/config:** Port parsed from `libtest_arg2` via `curlx_str_number`, sets `CURLOPT_PORT`.
- **Dependencies/integration:** Easy FTP transfer with verbose logging.
- **Risks/study notes:** Focused on URL parser/path parameter preservation.

### `sources/base-system/curl/tests/libtest/lib564.c`
- **Purpose:** Multi-interface transfer through SOCKS4 proxy with trace timing.
- **Key symbols/config:** `CURLOPT_PROXYTYPE=CURLPROXY_SOCKS4`, debug callback from `testtrace`.
- **Dependencies/integration:** Standard `multi_perform + select` loop.
- **Risks/study notes:** Primarily integration coverage for SOCKS proxy path and multi state machine.

### `sources/base-system/curl/tests/libtest/lib566.c`
- **Purpose:** Fetch content and persist `CURLINFO_CONTENT_LENGTH_DOWNLOAD` to output file.
- **Key symbols/config:** `curl_easy_getinfo(...CONTENT_LENGTH_DOWNLOAD...)`, writes `CL <value>`.
- **Dependencies/integration:** Output path from `libtest_arg2`.
- **Risks/study notes:** Uses `double`-typed content length info (legacy API); precision/unknown-length semantics matter.

### `sources/base-system/curl/tests/libtest/lib567.c`
- **Purpose:** RTSP `OPTIONS` request with custom RTSP header.
- **Key symbols/config:** `CURLOPT_RTSP_REQUEST=CURL_RTSPREQ_OPTIONS`, `CURLOPT_RTSPHEADER`, `User-Agent: test567`.
- **Dependencies/integration:** Dumps protocol to stdout.
- **Risks/study notes:** Basic RTSP request wiring test.

### `sources/base-system/curl/tests/libtest/lib568.c`
- **Purpose:** RTSP `ANNOUNCE` coverage in both upload (PUT-style file) and POST-style modes, with follow-up normal requests.
- **Key symbols/config:** `tutil_suburl()`, `CURL_RTSPREQ_ANNOUNCE/DESCRIBE/OPTIONS`, `CURLOPT_UPLOAD`, `CURLOPT_POSTFIELDS`.
- **Dependencies/integration:** Reads SDP-like input file from `libtest_arg2`; uses RTSP headers list.
- **Risks/study notes:** State transition test across multiple RTSP methods on reused handle.

### `sources/base-system/curl/tests/libtest/lib569.c`
- **Purpose:** Captures/validates RTSP Session ID lifecycle over repeated SETUP/TEARDOWN cycles.
- **Key symbols/config:** `CURLINFO_RTSP_SESSION_ID`, explicit reset via `CURLOPT_RTSP_SESSION_ID=NULL`.
- **Dependencies/integration:** Writes captured IDs to file (`libtest_arg2`), uses `tutil_suburl`.
- **Risks/study notes:** Also checks required transport semantics by expecting initial SETUP failure without `Transport:`.

### `sources/base-system/curl/tests/libtest/lib570.c`
- **Purpose:** Negative RTSP checks for CSeq mismatch and Session mismatch detection.
- **Key symbols/config:** expects `CURLE_RTSP_CSEQ_ERROR`, sets `CURLOPT_RTSP_CLIENT_CSEQ=999`, later expects `CURLE_RTSP_SESSION_ERROR`.
- **Dependencies/integration:** Sequence: OPTIONS → SETUP → PLAY with sub-URLs.
- **Risks/study notes:** Explicitly asserts error-code correctness, not only transfer failure.

### `sources/base-system/curl/tests/libtest/lib571.c`
- **Purpose:** RTSP interleaved RTP-over-TCP receive path validation.
- **Key symbols/config:** `CURLOPT_INTERLEAVEFUNCTION=rtp_write`, packet channel/length macros, `RTP_DATA_SIZE`, loop with `CURL_RTSPREQ_RECEIVE`.
- **Dependencies/integration:** Uses `SETUP` (`interleaved=0-1`), then PLAY/DESCRIBE/PLAY; protocol dump to file.
- **Risks/study notes:** Payload corruption checks are logged but failure returns are conditionally disabled (`#if 0`), so it is observational in places.

### `sources/base-system/curl/tests/libtest/lib572.c`
- **Purpose:** RTSP `GET_PARAMETER` in upload-style, heartbeat (empty), and POST-style variants.
- **Key symbols/config:** `CURL_RTSPREQ_GET_PARAMETER`, upload from file via `CURLOPT_UPLOAD+READDATA`, later `CURLOPT_POSTFIELDS`.
- **Dependencies/integration:** RTSP session setup and subsequent OPTIONS sanity check.
- **Risks/study notes:** `custom_headers` declared but unused in active flow.

### `sources/base-system/curl/tests/libtest/lib573.c`
- **Purpose:** Multi transfer and post-check that connect time is nonzero (greater than machine epsilon).
- **Key symbols/config:** epsilon computation loop; `CURLINFO_CONNECT_TIME`.
- **Dependencies/integration:** `multi_fdset/select` event loop with debug trace.
- **Risks/study notes:** Connect-time threshold test can be sensitive on ultra-fast/local paths but uses epsilon-level bound.

### `sources/base-system/curl/tests/libtest/lib574.c`
- **Purpose:** Wildcard match callback invocation test across two performs.
- **Key symbols/config:** `CURLOPT_WILDCARDMATCH`, `CURLOPT_FNMATCH_FUNCTION=new_fnmatch`, timeout.
- **Dependencies/integration:** Callback always returns `CURL_FNMATCHFUNC_MATCH`.
- **Risks/study notes:** Functional behavior mostly around callback plumbing, not match correctness.

### `sources/base-system/curl/tests/libtest/lib575.c`
- **Purpose:** Triple wildcard download path: easy twice, then duplicated handle via multi.
- **Key symbols/config:** `curl_easy_duphandle`, `CURLOPT_WILDCARDMATCH`, multi loop.
- **Dependencies/integration:** Tests option/state survival across repeated perform and duplication.
- **Risks/study notes:** Uses undocumented cleanup sequence label `UA` (intentional internal policy coverage).

### `sources/base-system/curl/tests/libtest/lib576.c`
- **Purpose:** Wildcard/chunk callbacks metadata test for FTP listings/content streaming.
- **Key symbols/config:** `chunk_bgn`, `chunk_end`, `CURLOPT_CHUNK_BGN_FUNCTION`, `CURL_CHUNK_BGN_FUNC_SKIP`.
- **Dependencies/integration:** Prints `curl_fileinfo` fields and selectively skips `someothertext.txt`.
- **Risks/study notes:** Good study target for wildcard transfer hooks and per-file decision control.

### `sources/base-system/curl/tests/libtest/lib578.c`
- **Purpose:** Verifies upload progress callback reports full expected posted size.
- **Key symbols/config:** `CURLOPT_PROGRESSFUNCTION`, `CURLOPT_NOPROGRESS=0`, fixed POST body/size.
- **Dependencies/integration:** Writes verdict to file (`libtest_arg2`).
- **Risks/study notes:** Relies on legacy progress callback API (`double` args).

### `sources/base-system/curl/tests/libtest/lib579.c`
- **Purpose:** Chunked POST upload with digest auth plus progress lifecycle logging.
- **Key symbols/config:** custom read callback emitting string chunks, `Transfer-Encoding: chunked` header, progress callback with start/end reporting.
- **Dependencies/integration:** Appends progress logs to file (`libtest_arg2`).
- **Risks/study notes:** Uses globals (`started`, `last_ul`) across callbacks; explicit final-report call ensures terminal record even if callback pattern varies.

### `sources/base-system/curl/tests/libtest/lib582.c`
- **Purpose:** Full custom socket-driven multi loop (socket/timer callbacks) for upload, likely SFTP/SSH credential flow.
- **Key symbols/config:** `CURLMOPT_SOCKETFUNCTION`, `CURLMOPT_TIMERFUNCTION`, fd tracking arrays, `curl_multi_socket_action`.
- **Dependencies/integration:** Upload file + SSH keys (`test_argv[4]/[5]`) + user (`libtest_arg3`); manual select loop.
- **Risks/study notes:** Complex event orchestration; memory for fd arrays is manual; good reference for embedding libcurl in external event loops.

### `sources/base-system/curl/tests/libtest/lib583.c`
- **Purpose:** Ensures immediate `curl_multi_remove_handle` after initial `multi_perform` is safe.
- **Key symbols/config:** upload mode with SSH key auth; checks `curl_multi_remove_handle` return.
- **Dependencies/integration:** Based on mailing-list recipe for historical bug.
- **Risks/study notes:** Focused lifecycle correctness test, minimal data-plane coverage.

### `sources/base-system/curl/tests/libtest/lib586.c`
- **Purpose:** Share-handle locking/unlocking behavior test (SSL session sharing), including cleanup-while-in-use failure case.
- **Key symbols/config:** `CURLSHOPT_LOCKFUNC/UNLOCKFUNC/USERDATA`, `CURL_LOCK_DATA_SSL_SESSION`, simulated worker runs via direct function calls.
- **Dependencies/integration:** Not truly threaded despite comments; sequentially simulates contention/use.
- **Risks/study notes:** Validates callback wiring and share lifetime rules; not a true race/concurrency stress test.

### `sources/base-system/curl/tests/libtest/lib589.c`
- **Purpose:** MIME POST then “zero-byte POST” after clearing `CURLOPT_MIMEPOST`.
- **Key symbols/config:** optional initial mime setup for test 584, then `CURLOPT_MIMEPOST=NULL` and second perform.
- **Dependencies/integration:** Easy POST with verbose/header.
- **Risks/study notes:** Checks transition from mime upload state back to plain request behavior.

### `sources/base-system/curl/tests/libtest/lib590.c`
- **Purpose:** Proxy auth negotiation regression: disallow Negotiate and ensure NTLM can still be selected.
- **Key symbols/config:** `CURLOPT_PROXYAUTH = BASIC|DIGEST|NTLM`, proxy credentials set via both split and combined options, `CURLINFO_PROXYAUTH_USED`.
- **Dependencies/integration:** Proxy endpoint from `libtest_arg2`.
- **Risks/study notes:** `usedauth` mismatch only prints warning, does not force failure.

### `sources/base-system/curl/tests/libtest/lib591.c`
- **Purpose:** Active FTP upload in multi interface with configurable `ACCEPTTIMEOUT_MS`.
- **Key symbols/config:** `CURLOPT_FTPPORT="-"`, `CURLOPT_ACCEPTTIMEOUT_MS`, message result from `curl_multi_info_read`.
- **Dependencies/integration:** Input file from `libtest_arg3`, timeout value from `libtest_arg2`.
- **Risks/study notes:** Useful for server-data-connection timeout behavior and active-mode edge cases.

### `sources/base-system/curl/tests/libtest/lib597.c`
- **Purpose:** Verifies `CONNECT_ONLY` with FTP under multi does not hang and yields completion message.
- **Key symbols/config:** `CURLOPT_CONNECT_ONLY`, standard multi wait loop and final `curl_multi_info_read`.
- **Dependencies/integration:** Explicit remove handle before cleanup.
- **Risks/study notes:** Regression-style control-flow test, not data transfer.

### `sources/base-system/curl/tests/libtest/lib598.c`
- **Purpose:** Confirms `curl_easy_reset` clears previously set headers/metadata options.
- **Key symbols/config:** first request sets referer/user-agent/cookie; reset; second request sets only URL/header/verbose.
- **Dependencies/integration:** Two sequential performs on same easy handle.
- **Risks/study notes:** Good targeted test for option persistence/reset semantics.

### `sources/base-system/curl/tests/libtest/lib599.c`
- **Purpose:** Progress callback sanity test (`dlnow` should not exceed `dltotal`) across redirect-following transfer.
- **Key symbols/config:** `CURLOPT_PROGRESSFUNCTION`, `CURLOPT_FOLLOWLOCATION`, writes final content length to file.
- **Dependencies/integration:** Output file from `libtest_arg2`.
- **Risks/study notes:** Handles unknown `dltotal` by conditional check; callback aborts with `-1` on invalid condition.

### `sources/base-system/curl/tests/libtest/lib643.c`
- **Purpose:** MIME API successor coverage for old/new multipart style plus cyclic subpart rejection.
- **Key symbols/config:** `curl_mime_data_cb` with known/unknown sizes, `t643_cyclic_add()` expects `CURLE_BAD_FUNCTION_ARGUMENT`.
- **Dependencies/integration:** Two upload passes (`oldstyle` boolean), then standalone cyclic graph test.
- **Risks/study notes:** High-value for MIME tree ownership/validation rules.

### `sources/base-system/curl/tests/libtest/lib650.c`
- **Purpose:** Broad legacy `curl_formadd` feature coverage not hit elsewhere.
- **Key symbols/config:** copy vs pointer content/name options, header injection per part, multifile parts, file content parts, `curl_formget` length count, stdin file `"-"`.
- **Dependencies/integration:** Requires local file (`libtest_arg2`), redirects with `CURLOPT_POSTREDIR`.
- **Risks/study notes:** Uses deprecated form API; includes pointer-backed field mutation to verify non-copy semantics.

### `sources/base-system/curl/tests/libtest/lib651.c`
- **Purpose:** Large multipart text field (>16KB) with legacy form API.
- **Key symbols/config:** generated patterned `testbuf[17000]`, `CURLFORM_COPYCONTENTS`.
- **Dependencies/integration:** Basic POST form submit.
- **Risks/study notes:** Boundary-focused for large in-memory form part handling.

### `sources/base-system/curl/tests/libtest/lib652.c`
- **Purpose:** SMTP-style MIME mail with large base64-encoded attachment and custom upload buffer size.
- **Key symbols/config:** MIME part filename/type/data/encoder, mail sender/recipient options, `CURLOPT_UPLOAD_BUFFERSIZE=16411`.
- **Dependencies/integration:** Requires mail-capable URL and recipient list.
- **Risks/study notes:** Good for encoder + upload buffer chunking behavior.

### `sources/base-system/curl/tests/libtest/lib653.c`
- **Purpose:** Reuse same MIME structure after modifying part data length, then resubmit.
- **Key symbols/config:** single part changed from `"short value"` to longer string between performs.
- **Dependencies/integration:** Validates dynamic recomputation of body sizing/state.
- **Risks/study notes:** Targets stale-length/cache bugs in repeated MIME sends.

### `sources/base-system/curl/tests/libtest/lib654.c`
- **Purpose:** MIME ownership/copy semantics when easy handle is duplicated and original MIME is freed.
- **Key symbols/config:** callback part with `free_callback`, duplicated handle perform, expects `freecount == 2`.
- **Dependencies/integration:** Mixes static, file, headered, and callback mime parts.
- **Risks/study notes:** Strong lifetime test for deep-copy correctness in `curl_easy_duphandle`.

### `sources/base-system/curl/tests/libtest/lib655.c`
- **Purpose:** Tests resolver-start callback abort and success flows.
- **Key symbols/config:** `CURLOPT_RESOLVER_START_FUNCTION`, `CURLOPT_RESOLVER_START_DATA`, callbacks return fail/pass and verify userdata string.
- **Dependencies/integration:** Two performs on one handle with different URLs and callback behavior.
- **Risks/study notes:** Uses global `cb_count`; callback hard-exits on bad userdata, so it doubles as contract check.

### `sources/base-system/curl/tests/libtest/lib658.c`
- **Purpose:** Validates `CURLU` URL object usage and precedence over a previously set `CURLOPT_URL`.
- **Key symbols/config:** `curl_url_set(CURLUPART_URL, URL)`, then set plain URL to example.com, then set `CURLOPT_CURLU`.
- **Dependencies/integration:** Easy perform with verbose output.
- **Risks/study notes:** Good direct evidence of URL-source override order.

### `sources/base-system/curl/tests/libtest/lib659.c`
- **Purpose:** Builds URL from individual `CURLU` parts (scheme/host/port, no path) and performs through proxy.
- **Key symbols/config:** `curl_url_set` per component, `CURLOPT_CURLU`, `CURLOPT_PROXY=URL`.
- **Dependencies/integration:** Tests interaction between target CURLU URL and proxy setting.
- **Risks/study notes:** Omits path intentionally to verify default path handling.

### `sources/base-system/curl/tests/libtest/lib661.c`
- **Purpose:** FTP filemethod behavior regression matrix (`SINGLECWD` vs `NOCWD`) across absolute/home-relative paths, handle reuse/reset.
- **Key symbols/config:** repeated URL remaps to `/folderA/661` and `/folderB/661`, expects `CURLE_REMOTE_FILE_NOT_FOUND`; uses `CURLOPT_QUOTE` with `SYST`.
- **Dependencies/integration:** Exercises login/path state on reused handles and after `curl_easy_reset`.
- **Risks/study notes:** Valuable for FTP path-state caching bugs; asserts specific errors rather than content.

### `sources/base-system/curl/tests/libtest/lib666.c`
- **Purpose:** Huge pseudo-binary MIME part with `binary` transfer encoder.
- **Key symbols/config:** `testbuf[17000]` with periodic newlines, `curl_mime_encoder(part, "binary")`, short upload buffer.
- **Dependencies/integration:** Multipart POST.
- **Risks/study notes:** Stresses large encoded multipart streaming boundaries.

### `sources/base-system/curl/tests/libtest/lib667.c`
- **Purpose:** MIME base64 encoding correctness when callback provides one byte per read and unknown total length (chunked).
- **Key symbols/config:** `curl_mime_data_cb(..., -1, t667_read_cb, ...)`, `curl_mime_encoder("base64")`.
- **Dependencies/integration:** Single-field MIME POST.
- **Risks/study notes:** Targets encoder state handling under tiny incremental source chunks.

### `sources/base-system/curl/tests/libtest/lib668.c`
- **Purpose:** Early end-of-data detection across MIME part types with known/unknown sizes.
- **Key symbols/config:** callback part with explicit length (`field1`), callback part with unknown length (`field2`), file part (`field3`).
- **Dependencies/integration:** MIME POST including file from `libtest_arg2`.
- **Risks/study notes:** Explicitly contrasts where libcurl can detect short reads early vs chunked/unknown-size limitations.

### `sources/base-system/curl/tests/libtest/lib670.c`
- **Purpose:** Pause/unpause behavior from read callbacks for MIME and legacy form, using easy or multi interface variants by `testnum`.
- **Key symbols/config:** `t670_read_cb` returns `CURL_READFUNC_PAUSE`, unpause after `PAUSE_TIME` via progress callback (easy) or loop logic (multi).
- **Dependencies/integration:** Matrix:
  - 670/671 use MIME,
  - 672/673 use form API,
  - 670/672 use multi,
  - 671/673 use easy.
- **Risks/study notes:** Detects drain/unpause failures with timeout heuristics; strong regression case for paused upload state machines.

### `sources/base-system/curl/tests/libtest/lib674.c`
- **Purpose:** Confirms `CURLOPT_CURLU` survives handle duplication.
- **Key symbols/config:** set URL through `CURLU`, perform, `curl_easy_duphandle`, perform on duplicate.
- **Dependencies/integration:** Simple easy-interface URL API integration.
- **Risks/study notes:** Targets duplicate-handle propagation of URL-object-backed state.

### `sources/base-system/curl/tests/libtest/lib676.c`
- **Purpose:** Cookie engine behavior when cookie file is later cleared (`CURLOPT_COOKIEFILE=NULL`).
- **Key symbols/config:** first perform with cookie file, second perform after clearing.
- **Dependencies/integration:** Requires cookie file path in `libtest_arg2`.
- **Risks/study notes:** Focused on reset semantics without reinitializing handle.

### `sources/base-system/curl/tests/libtest/lib677.c`
- **Purpose:** CONNECT_ONLY + multi + `curl_multi_wait` flow with manual IMAP-like command I/O (`A1 IDLE`).
- **Key symbols/config:** retrieves active socket via `CURLINFO_ACTIVESOCKET`, alternates `curl_easy_send`/`curl_easy_recv`, state machine with timeout window.
- **Dependencies/integration:** Uses `curl_waitfd` polling and reads CURLMSG completion.
- **Risks/study notes:** Good practical sample for event-driven connect-only sessions; partial I/O handling is central.

### `sources/base-system/curl/tests/libtest/lib678.c`
- **Purpose:** Tests `CURLOPT_CAINFO_BLOB` support and blob-based CA cert loading from file.
- **Key symbols/config:** `loadfile()`, `struct curl_blob` with `CURL_BLOB_COPY`, optional `"check"` mode to probe option support.
- **Dependencies/integration:** Uses TLS options (`CURLSSLOPT_REVOKE_BEST_EFFORT`) and user-agent marker.
- **Risks/study notes:** File load helper does manual seek/read checks; `"check"` path is capability probe rather than transfer test.
