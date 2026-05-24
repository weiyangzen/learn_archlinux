## `sources/base-system/curl/tests/libtest/lib1545.c`
- **Purpose:** Regression-style smoke test for repeated `curl_easy_perform()` on the same handle after `CURLOPT_HTTPPOST` is set to a missing file form.
- **Key symbols/config:** `curl_formadd(..., CURLFORM_FILE, "missing-file")`, two `curl_easy_perform()` calls, cleanup via `curl_formfree`.
- **Integration/risk notes:** Uses libtest wrappers from `first.h`; intentionally ignores perform return codes, so this test is about stability/crash behavior, not transfer success.

## `sources/base-system/curl/tests/libtest/lib1549.c`
- **Purpose:** Verify cookie engine behavior and `CURLINFO_COOKIELIST` extraction after a request.
- **Key symbols/config:** `CURLOPT_COOKIEFILE` set to `""` (enable in-memory cookie jar), `curl_easy_getinfo(..., CURLINFO_COOKIELIST, ...)`, iterates and frees `curl_slist`.
- **Integration/risk notes:** Depends on response setting cookies; prints cookie count for harness validation.

## `sources/base-system/curl/tests/libtest/lib1550.c`
- **Purpose:** Exercise multi options for pipelining blacklist configuration.
- **Key symbols/config:** `CURLMOPT_PIPELINING_SERVER_BL`, `CURLMOPT_PIPELINING_SITE_BL` with static string arrays.
- **Integration/risk notes:** Legacy API coverage; no transfer performed, focused on option acceptance and cleanup safety.

## `sources/base-system/curl/tests/libtest/lib1551.c`
- **Purpose:** Reuse one easy handle across two transfers with redirects enabled.
- **Key symbols/config:** `CURLOPT_FOLLOWLOCATION`, `CURLOPT_VERBOSE`, second `curl_easy_perform()` after first success.
- **Integration/risk notes:** Checks handle reuse path and redirect state handling across repeated performs.

## `sources/base-system/curl/tests/libtest/lib1552.c`
- **Purpose:** Multi interface loop with bounded wait/perform iterations and info-read result extraction.
- **Key symbols/config:** `curl_multi_wait`, `multi_perform`, `curl_multi_info_read`, timeout guards (`start_test_timing`, `abort_on_test_timeout`).
- **Integration/risk notes:** Uses custom cleanup order comment (“type UA”); tests robustness of multi/easy teardown sequencing.

## `sources/base-system/curl/tests/libtest/lib1553.c`
- **Purpose:** Multi+MIME POST test with progress callback configured to fail fast.
- **Key symbols/config:** MIME API (`curl_mime_*`), `CURLOPT_XFERINFOFUNCTION` returning `1`, `CURLOPT_NOPROGRESS=1L`, debug hooks (`libtest_debug_cb`).
- **Integration/risk notes:** Interesting edge: xferinfo callback is set while progress is disabled, so callback may not execute; test still stresses setup/cleanup and multi flow.

## `sources/base-system/curl/tests/libtest/lib1554.c`
- **Purpose:** Validate shared connection cache behavior via share handle across multiple easy handles.
- **Key symbols/config:** `curl_share_setopt(..., CURL_LOCK_DATA_CONNECT)`, lock/unlock callbacks logging lock data names.
- **Integration/risk notes:** Demonstrates connection reuse via shared pool despite per-iteration easy cleanup.

## `sources/base-system/curl/tests/libtest/lib1555.c`
- **Purpose:** Ensure forbidden API calls from inside callbacks are blocked/safely handled.
- **Key symbols/config:** Old progress callback calls `curl_easy_recv` and `curl_easy_send` on active handle, then returns `1`.
- **Integration/risk notes:** Concurrency/reentrancy safety coverage; callback intentionally violates recommended API usage.

## `sources/base-system/curl/tests/libtest/lib1556.c`
- **Purpose:** Verify header callback receives full headers and can track largest header line.
- **Key symbols/config:** `CURLOPT_HEADERFUNCTION`, `struct headerinfo { size_t largest; }`, prints max header size.
- **Integration/risk notes:** Simple callback accounting test; failure path maps to `TEST_ERR_MAJOR_BAD`.

## `sources/base-system/curl/tests/libtest/lib1557.c`
- **Purpose:** Reproduce/remove handles in multi pending-connect scenarios.
- **Key symbols/config:** `CURLMOPT_MAX_HOST_CONNECTIONS=1`, add two handles to same URL, remove second then first.
- **Integration/risk notes:** Targets crash risk when a handle is still in connect-pending list during removal.

## `sources/base-system/curl/tests/libtest/lib1558.c`
- **Purpose:** Validate `CURLINFO_PROTOCOL` retrieval after successful transfer.
- **Key symbols/config:** `curl_easy_getinfo(..., CURLINFO_PROTOCOL, &protocol)` and printed hex protocol bit.
- **Integration/risk notes:** Confirms getinfo path and proper error handling around perform/getinfo.

## `sources/base-system/curl/tests/libtest/lib1559.c`
- **Purpose:** Stress very large input handling for URL/data setters and URL API parts.
- **Key symbols/config:** 10MB buffer, `CURLOPT_URL`, `CURLOPT_POSTFIELDS`, `curl_url_set` for `URL/SCHEME/USER`.
- **Integration/risk notes:** Bounds/validation coverage; ensures large strings don’t crash and return proper errors.

## `sources/base-system/curl/tests/libtest/lib1560.c`
- **Purpose:** Comprehensive URL API conformance/regression suite (`curl_url_set/get`, normalization, encoding, error codes).
- **Key symbols/config:** Large static case tables (`get_parts_list`, `get_url_list`, `set_parts_list`, etc.), helper validators (`checkparts`, `checkurl`, `updateurl`), dedicated subtests (`append`, `scopeid`, `huge`, `urldup`, `clear_url`, `test_api_errors`).
- **Integration/risk notes:** Central parser behavior testbed across many edge cases (IDN/punycode, IPv4/IPv6, schemes, auth, query/fragment semantics); high maintenance risk due to expectation brittleness but high regression value.

## `sources/base-system/curl/tests/libtest/lib1564.c`
- **Purpose:** Verify `curl_multi_poll` wakeup semantics and non-sticky wake behavior.
- **Key symbols/config:** `res_multi_wakeup`, timing checks around `multi_poll`, `WAKEUP_NUM`.
- **Integration/risk notes:** Timing-threshold based; can be flaky on overloaded CI but guarded with generous test timeout helpers.

## `sources/base-system/curl/tests/libtest/lib1565.c`
- **Purpose:** Multi-threaded producer/consumer test for adding easy handles to multi from another thread + wakeups.
- **Key symbols/config:** `pthread`, shared pending array guarded by mutex, `res_multi_wakeup`, `curl_multi_info_read`.
- **Integration/risk notes:** Tests thread-safe orchestration and lifecycle cleanup; race/ordering sensitivity is primary risk.

## `sources/base-system/curl/tests/libtest/lib1567.c`
- **Purpose:** Repeat-perform test using `CURLOPT_CURLU` (URL object) instead of string URL.
- **Key symbols/config:** `curl_url_set(..., CURLUPART_URL, URL)`, `CURLOPT_CURLU`, two performs.
- **Integration/risk notes:** Covers easy-handle reuse when URL source is `CURLU` object.

## `sources/base-system/curl/tests/libtest/lib1568.c`
- **Purpose:** Digest auth request with explicit port from `libtest_arg2`.
- **Key symbols/config:** `curlx_str_number` parse, `CURLOPT_HTTPAUTH=CURLAUTH_DIGEST`, `CURLOPT_PORT`.
- **Integration/risk notes:** Argument-driven integration test; ensures auth/redirect/port interplay works.

## `sources/base-system/curl/tests/libtest/lib1569.c`
- **Purpose:** Reuse same easy handle for two different URLs sequentially.
- **Key symbols/config:** second URL from `libtest_arg2`, verbose+header enabled.
- **Integration/risk notes:** Validates state reset between requests when only URL is changed.

## `sources/base-system/curl/tests/libtest/lib1571.c`
- **Purpose:** Redirect + custom method behavior matrix across multiple test numbers.
- **Key symbols/config:** `CURLOPT_CUSTOMREQUEST="IGLOO"`, conditional POST fields, `CURLOPT_POSTREDIR`, follow mode toggles between `CURLFOLLOW_FIRSTONLY` and `CURLFOLLOW_OBEYCODE`.
- **Integration/risk notes:** Shared source for several tests (`1571/1572/1574/1575/1581`), so behavior is testnum-dependent.

## `sources/base-system/curl/tests/libtest/lib1576.c`
- **Purpose:** Upload with custom read+seek callbacks under redirect/custom request variants.
- **Key symbols/config:** `CURLOPT_UPLOAD`, `CURLOPT_READFUNCTION`, `CURLOPT_SEEKFUNCTION`, `CURLOPT_CUSTOMREQUEST="CURL"`, strips `Expect:` header.
- **Integration/risk notes:** Exercises rewind/seek paths relevant to redirected uploads.

## `sources/base-system/curl/tests/libtest/lib1582.c`
- **Purpose:** Negotiate (SPNEGO) auth request setup smoke test.
- **Key symbols/config:** `CURLOPT_HTTPAUTH=CURLAUTH_NEGOTIATE`, `CURLOPT_USERPWD=":"`, TLS verify disabled.
- **Integration/risk notes:** Mostly integration with auth stack; security options disabled for test environment only.

## `sources/base-system/curl/tests/libtest/lib1587.c`
- **Purpose:** Validate TLS session introspection APIs with OpenSSL backend.
- **Key symbols/config:** `CURLINFO_TLS_SESSION`, `CURLINFO_TLS_SSL_PTR`, reads/sets SSL options via OpenSSL pointers.
- **Integration/risk notes:** Compiled only under `USE_OPENSSL`; backend-specific ABI assumptions are key risk area.

## `sources/base-system/curl/tests/libtest/lib1588.c`
- **Purpose:** Proxy digest auth test using hostname remapping and two proxy identities.
- **Key symbols/config:** `CURLOPT_RESOLVE`, `CURLOPT_PROXY`, `CURLOPT_PROXYUSERPWD`, `CURLOPT_PROXYAUTH=CURLAUTH_DIGEST`, two runs.
- **Integration/risk notes:** Verifies proxy credential/session behavior across proxy target switches.

## `sources/base-system/curl/tests/libtest/lib1589.c`
- **Purpose:** Similar to 1588 but switches proxy ports on same host.
- **Key symbols/config:** `CURLOPT_PROXYPORT`, two perform passes with different ports from args.
- **Integration/risk notes:** Exercises proxy connection/auth cache partitioning by endpoint.

## `sources/base-system/curl/tests/libtest/lib1591.c`
- **Purpose:** PUT upload with HTTP trailers callback and OOM-safe trailer list building.
- **Key symbols/config:** `CURLOPT_UPLOAD`, read callback with incremental data, `CURLOPT_TRAILERFUNCTION`.
- **Integration/risk notes:** Trailer callback ownership/memory handling is primary focus.

## `sources/base-system/curl/tests/libtest/lib1592.c`
- **Purpose:** Check whether `curl_multi_remove_handle` blocks during async DNS resolution.
- **Key symbols/config:** sets possibly nonresponsive DNS (`CURLOPT_DNS_SERVERS=0.0.0.0`), timeout logic varies by resolver capability.
- **Integration/risk notes:** Resolver-backend dependent behavior (c-ares vs threaded/blocking); timing expectations adapted accordingly.

## `sources/base-system/curl/tests/libtest/lib1593.c`
- **Purpose:** Ensure user-suppressed `If-Modified-Since:` header still preserves condition logic.
- **Key symbols/config:** `CURLOPT_TIMECONDITION`, `CURLOPT_TIMEVALUE`, custom header `"If-Modified-Since:"`, checks `CURLINFO_CONDITION_UNMET`.
- **Integration/risk notes:** Distinguishes wire-header suppression from internal conditional state evaluation.

## `sources/base-system/curl/tests/libtest/lib1594.c`
- **Purpose:** Test `Retry-After` parser exposure via `CURLINFO_RETRY_AFTER`.
- **Key symbols/config:** performs request then fetches `curl_off_t retry`.
- **Integration/risk notes:** Relies on server response carrying retry semantics.

## `sources/base-system/curl/tests/libtest/lib1597.c`
- **Purpose:** Validate `CURLOPT_PROTOCOLS_STR` parsing and error handling.
- **Key symbols/config:** protocol test table with expected `CURLcode*`, runtime protocol list via `curl_version_info`.
- **Integration/risk notes:** Expectations adapt to built-in protocol support (`http`/`https` may be unsupported in special builds).

## `sources/base-system/curl/tests/libtest/lib1598.c`
- **Purpose:** POST with chunked transfer + trailers callback (parallel to 1591 but POST body path).
- **Key symbols/config:** `Transfer-Encoding: chunked`, static post data, `CURLOPT_TRAILERFUNCTION`.
- **Integration/risk notes:** Exercises trailer emission with chunked POST framing.

## `sources/base-system/curl/tests/libtest/lib1599.c`
- **Purpose:** Netrc-required authentication using explicit netrc file path.
- **Key symbols/config:** `CURLOPT_NETRC=CURL_NETRC_REQUIRED`, `CURLOPT_NETRC_FILE=libtest_arg2`.
- **Integration/risk notes:** File-format/content driven; validates credentials loading path.

## `sources/base-system/curl/tests/libtest/lib1647.c`
- **Purpose:** Proxy digest auth over two URLs with different proxy credentials.
- **Key symbols/config:** `CURLOPT_PROXYUSERPWD`, proxy TLS verify disabled, sequential `run1647`.
- **Integration/risk notes:** Tests credential switching and proxy auth state isolation across requests.

## `sources/base-system/curl/tests/libtest/lib1648.c`
- **Purpose:** Verify clearing proxy auth between requests to different proxy aliases.
- **Key symbols/config:** `CURLOPT_RESOLVE` maps `firstproxy/secondproxy`, first request with `CURLOPT_PROXYUSERPWD`, second with `NULL`.
- **Integration/risk notes:** Ensures auth data does not leak when credentials are unset.

## `sources/base-system/curl/tests/libtest/lib1662.c`
- **Purpose:** MIME upload via callback with unknown size (`-1`) and broad option mix.
- **Key symbols/config:** `curl_mime_data_cb`, `CURLOPT_HTTP_VERSION=CURL_HTTP_VERSION_2TLS`, keepalive, follow redirects.
- **Integration/risk notes:** Covers callback-upload + MIME + HTTP/2 negotiation path robustness.

## `sources/base-system/curl/tests/libtest/lib1900.c`
- **Purpose:** Duphandle regression with HSTS file option set twice.
- **Key symbols/config:** `CURLOPT_HSTS` set to two filenames before `curl_easy_duphandle`.
- **Integration/risk notes:** Focuses on internal ownership/copy semantics for repeated HSTS option assignment.

## `sources/base-system/curl/tests/libtest/lib1901.c`
- **Purpose:** Chunked POST read-callback path where `POSTFIELDSIZE` is deliberately wrong and should be ignored.
- **Key symbols/config:** `CURLOPT_POSTFIELDS=NULL`, `CURLOPT_READFUNCTION`, manual chunked headers.
- **Integration/risk notes:** Validates runtime body streaming behavior over conflicting size hints.

## `sources/base-system/curl/tests/libtest/lib1902.c`
- **Purpose:** Cookie file/jar set without calling perform (lifecycle regression).
- **Key symbols/config:** `CURLOPT_COOKIEFILE` + `CURLOPT_COOKIEJAR` both set to `URL`.
- **Integration/risk notes:** Explicitly targets init/cleanup-only path where no network I/O occurs.

## `sources/base-system/curl/tests/libtest/lib1903.c`
- **Purpose:** Cookie engine behavior across `curl_easy_reset` and reconfiguration.
- **Key symbols/config:** first perform with `COOKIEFILE`, reset, second perform with `COOKIEFILE` + `COOKIEJAR`.
- **Integration/risk notes:** Ensures reset clears runtime state but allows clean re-setup.

## `sources/base-system/curl/tests/libtest/lib1905.c`
- **Purpose:** Shared-cookie + multi transfer + explicit `COOKIELIST FLUSH` path.
- **Key symbols/config:** share handle with `CURL_LOCK_DATA_COOKIE`, manual `select` loop, detach share before cleanup.
- **Integration/risk notes:** Stresses cookie flush and ownership boundaries between easy/share/multi.

## `sources/base-system/curl/tests/libtest/lib1906.c`
- **Purpose:** Verify `CURLOPT_PORT` override and reset when URL is provided via `CURLOPT_CURLU`.
- **Key symbols/config:** first perform forced failure on port 1, then `CURLOPT_PORT=0` and retry; prints URL from `CURLU`.
- **Integration/risk notes:** Tests separation between mutable transfer port and underlying URL object representation.

## `sources/base-system/curl/tests/libtest/lib1907.c`
- **Purpose:** Failure-path test that still queries `CURLINFO_EFFECTIVE_URL`.
- **Key symbols/config:** performs request expected to fail, then calls `curl_easy_getinfo(...EFFECTIVE_URL...)`.
- **Integration/risk notes:** Ensures effective URL info remains accessible post-failure.

## `sources/base-system/curl/tests/libtest/lib1908.c`
- **Purpose:** Alt-Svc persistence behavior with duphandle and cleanup order.
- **Key symbols/config:** `CURLOPT_ALTSVC` file, perform with original + duplicate handle, comments about overwrite race.
- **Integration/risk notes:** Targets file write/clobber sequencing when multiple handles share same Alt-Svc cache path.

## `sources/base-system/curl/tests/libtest/lib1910.c`
- **Purpose:** Redirect/auth robustness with credentials containing newlines.
- **Key symbols/config:** `CURLOPT_USERPWD="user\nname:pass\nword"`, `CURLOPT_FOLLOWLOCATION`.
- **Integration/risk notes:** Input sanitization/encoding edge case for auth headers.

## `sources/base-system/curl/tests/libtest/lib1911.c`
- **Purpose:** Fuzz-like boundary check for oversize string inputs across all string `CURLOPT_*`.
- **Key symbols/config:** iterates `curl_easy_option_next`, sets ~8MB+ string, expects limited set of error codes.
- **Integration/risk notes:** Strong API contract guard for max input length handling; excludes unsafe options from abuse list.

## `sources/base-system/curl/tests/libtest/lib1912.c`
- **Purpose:** Validate GCC/clang compile-time typecheck macros against runtime option metadata.
- **Key symbols/config:** `curlcheck_*_option()` vs `curl_easy_option_next()->type`.
- **Integration/risk notes:** Compile-guarded by `CURLINC_TYPECHECK_GCC_H`; ensures header macro maintenance stays consistent.

## `sources/base-system/curl/tests/libtest/lib1913.c`
- **Purpose:** NOBODY request, optionally with FILETIME depending on test case.
- **Key symbols/config:** `CURLOPT_NOBODY`, conditional `CURLOPT_FILETIME` when `libtest_arg2` present.
- **Integration/risk notes:** Shared source for test1913/1914; behavior gated by argument presence.

## `sources/base-system/curl/tests/libtest/lib1915.c`
- **Purpose:** HSTS cache callback read/write workflow including callback-failure path.
- **Key symbols/config:** `CURLOPT_HSTSREADFUNCTION`, `CURLOPT_HSTSWRITEFUNCTION`, `CURLOPT_HSTS_CTRL=CURLHSTS_ENABLE`; preload hosts list.
- **Integration/risk notes:** Tests both successful preload and explicit `CURLSTS_FAIL`; important for callback contract and persistence logic.

## `sources/base-system/curl/tests/libtest/lib1916.c`
- **Purpose:** POST setup edge case: explicit POST with no fields vs empty postfields string.
- **Key symbols/config:** branch on `testnum==1917` chooses `CURLOPT_POST` only; else `CURLOPT_POSTFIELDS=""`.
- **Integration/risk notes:** Distinguishes API semantics for “POST with no body source” vs empty body.

## `sources/base-system/curl/tests/libtest/lib1918.c`
- **Purpose:** Consistency check between option enumeration and lookup helpers.
- **Key symbols/config:** `curl_easy_option_next`, `curl_easy_option_by_name`, `curl_easy_option_by_id`.
- **Integration/risk notes:** Metadata integrity test for generated option tables.

## `sources/base-system/curl/tests/libtest/lib1919.c`
- **Purpose:** Bearer auth + SASL authzid over connection reuse.
- **Key symbols/config:** `CURLOPT_HTTPAUTH=CURLAUTH_BEARER`, `CURLOPT_XOAUTH2_BEARER`, `CURLOPT_SASL_AUTHZID`, two performs.
- **Integration/risk notes:** Confirms auth state works across reused connection.

## `sources/base-system/curl/tests/libtest/lib1920.c`
- **Purpose:** Cookie jar persistence expectations across `curl_easy_reset`.
- **Key symbols/config:** initial request with cookie file/jar; after reset re-set only `COOKIEJAR`.
- **Integration/risk notes:** Ensures reset doesn’t inadvertently alter already loaded cookie data slated for flush.

## `sources/base-system/curl/tests/libtest/lib1921.c`
- **Purpose:** URL API relative-set behavior when scheme is unset but host/path exist.
- **Key symbols/config:** sets host/path parts, then sets `CURLUPART_URL` to relative `"/newpath"` with `CURLU_DEFAULT_SCHEME`.
- **Integration/risk notes:** Targets redirect/url-merge logic in partially constructed URL objects.

## `sources/base-system/curl/tests/libtest/lib1933.c`
- **Purpose:** AWS SigV4 basic config test with optional `CONNECT_TO`.
- **Key symbols/config:** `CURLOPT_AWS_SIGV4="xxx"`, JSON content-type header, optional host override.
- **Integration/risk notes:** Verifies signer activation and request path, mostly integration-level.

## `sources/base-system/curl/tests/libtest/lib1934.c`
- **Purpose:** AWS SigV4 variant with explicit provider and credentials.
- **Key symbols/config:** `CURLOPT_AWS_SIGV4="xxx:yyy"`, `CURLOPT_USERPWD="xxx:yyy"`.
- **Integration/risk notes:** Checks parsing/signature behavior when provider/service tuple is extended.

## `sources/base-system/curl/tests/libtest/lib1935.c`
- **Purpose:** AWS SigV4 variant with three-part signature spec.
- **Key symbols/config:** `CURLOPT_AWS_SIGV4="xxx:yyy:rrr"`, user credentials + headers.
- **Integration/risk notes:** Signature parameter parsing coverage across formats.

## `sources/base-system/curl/tests/libtest/lib1936.c`
- **Purpose:** AWS SigV4 full four-part parameter format test.
- **Key symbols/config:** `CURLOPT_AWS_SIGV4="xxx:yyy:rrr:sss"`.
- **Integration/risk notes:** Completes format matrix for signer configuration parsing.

## `sources/base-system/curl/tests/libtest/lib1937.c`
- **Purpose:** AWS SigV4 signing for POST with textual payload.
- **Key symbols/config:** `CURLOPT_POST`, `CURLOPT_POSTFIELDS="postData"`, sigv4 + credentials.
- **Integration/risk notes:** Exercises payload hash/signing path for normal string body.

## `sources/base-system/curl/tests/libtest/lib1938.c`
- **Purpose:** AWS SigV4 POST signing with binary payload containing NUL byte.
- **Key symbols/config:** binary `data[]`, `CURLOPT_POSTFIELDSIZE`.
- **Integration/risk notes:** Validates canonical request hashing for non-text/binary-safe input.

## `sources/base-system/curl/tests/libtest/lib1939.c`
- **Purpose:** Regression for double-free scenario with HTTPS+proxy when easy handle is cleaned before multi.
- **Key symbols/config:** start transfer via multi once, then `curl_easy_cleanup` before `curl_multi_cleanup`.
- **Integration/risk notes:** Pure lifecycle crash test; deliberately unusual teardown order.

## `sources/base-system/curl/tests/libtest/lib1940.c`
- **Purpose:** Test new header API (`curl_easy_header`) across origins and request indices.
- **Key symbols/config:** `t1940_showem` queries names with `CURLH_HEADER`, `CURLH_CONNECT`, `CURLH_1XX`, `CURLH_TRAILER`.
- **Integration/risk notes:** Covers multi-response history/redirect handling and proxy CONNECT header visibility.

## `sources/base-system/curl/tests/libtest/lib1945.c`
- **Purpose:** Iterate all headers using `curl_easy_nextheader`.
- **Key symbols/config:** origin mask includes connect/header/trailer/1xx; iteration via `prev` cursor.
- **Integration/risk notes:** Complements 1940 by testing full traversal API rather than keyed lookup.

## `sources/base-system/curl/tests/libtest/lib1947.c`
- **Purpose:** Ensure header history is reset/updated correctly between consecutive requests on same handle.
- **Key symbols/config:** counts request blocks via `curl_easy_nextheader(..., request=index, ...)`; first with redirects, second without.
- **Integration/risk notes:** Detects stale header history leakage across performs.

## `sources/base-system/curl/tests/libtest/lib1948.c`
- **Purpose:** Sequential PUT then POST on same easy handle.
- **Key symbols/config:** first `CURLOPT_UPLOAD` + read callback + size, then switch to POST with `POSTFIELDS`.
- **Integration/risk notes:** Transition between upload modes on reused handle is core coverage.

## `sources/base-system/curl/tests/libtest/lib1955.c`
- **Purpose:** AWS SigV4 signed-headers canonicalization test with unusual user headers.
- **Key symbols/config:** headers include `name;`, `name:`, bare `name`, mixed whitespace/case.
- **Integration/risk notes:** Validates which headers are included/excluded and normalization rules in signer.

## `sources/base-system/curl/tests/libtest/lib1956.c`
- **Purpose:** AWS SigV4 behavior when user provides explicit content hash header with canonical SHA-256 empty hash.
- **Key symbols/config:** custom `X-Xxx-Content-Sha256` header.
- **Integration/risk notes:** Confirms signer respects/preprocesses supplied hash header.

## `sources/base-system/curl/tests/libtest/lib1957.c`
- **Purpose:** AWS SigV4 with arbitrary non-hash `X-Xxx-Content-Sha256` value.
- **Key symbols/config:** same setup as 1956 but header value `arbitrary`.
- **Integration/risk notes:** Negative/edge validation for content-hash header acceptance/usage.

## `sources/base-system/curl/tests/libtest/lib1958.c`
- **Purpose:** AWS SigV4 header normalization with tab/space-padded content-hash header.
- **Key symbols/config:** `X-Xxx-Content-Sha256: \tarbitrary `.
- **Integration/risk notes:** Whitespace trimming/canonicalization behavior in signing input.

## `sources/base-system/curl/tests/libtest/lib1959.c`
- **Purpose:** AWS SigV4 handling of overlong content-hash header value.
- **Key symbols/config:** doubled SHA-256 hex string in custom header.
- **Integration/risk notes:** Robustness against invalid-length hash inputs.

## `sources/base-system/curl/tests/libtest/lib1960.c`
- **Purpose:** Provide pre-connected socket to libcurl and mark as already connected.
- **Key symbols/config:** custom `OPENSOCKETFUNCTION`, `SOCKOPTFUNCTION` returning `CURL_SOCKOPT_ALREADY_CONNECTED`, custom close callback.
- **Integration/risk notes:** Platform-gated (`HAVE_INET_PTON`); validates external socket handoff path and ownership semantics.

## `sources/base-system/curl/tests/libtest/lib1964.c`
- **Purpose:** AWS SigV4 signing with explicit date header and optional connect override.
- **Key symbols/config:** `CURLOPT_AWS_SIGV4="xxx"`, `X-Xxx-Date: 19700101T000000Z`.
- **Integration/risk notes:** Tests signer behavior when timestamp is user-supplied.

## `sources/base-system/curl/tests/libtest/lib1965.c`
- **Purpose:** Scheme validation matrix for `curl_url_set(...CURLUPART_SCHEME...)` under `CURLU_NON_SUPPORT_SCHEME`.
- **Key symbols/config:** list of accepted/rejected scheme strings, prints decision per input.
- **Integration/risk notes:** Useful for parser policy drift detection (length, allowed chars, leading chars).

## `sources/base-system/curl/tests/libtest/lib1970.c`
- **Purpose:** AWS SigV4 with empty upload body (`INFILESIZE=0`) for S3-style config.
- **Key symbols/config:** `CURLOPT_UPLOAD`, `CURLOPT_AWS_SIGV4="aws:amz:us-east-1:s3"`.
- **Integration/risk notes:** Covers canonical empty-payload signing for upload verb path.

## `sources/base-system/curl/tests/libtest/lib1971.c`
- **Purpose:** AWS SigV4 upload where read callback immediately returns EOF.
- **Key symbols/config:** `CURLOPT_READFUNCTION` returns `0`, upload enabled.
- **Integration/risk notes:** Similar to 1970 but exercises callback-driven empty stream path.

## `sources/base-system/curl/tests/libtest/lib1972.c`
- **Purpose:** AWS SigV4 request with MIME form body.
- **Key symbols/config:** constructs MIME part (`foo=bar`), sets `CURLOPT_MIMEPOST`, SigV4 + credentials.
- **Integration/risk notes:** Ensures signer handles multipart/form-data body generation path.
