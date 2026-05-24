# Research: sources/base-system/curl/docs/libcurl/opts/CURLMOPT_CONTENT_LENGTH_PENALTY_SIZE.md

Source group: `group-001325-e2ad81eaf746`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CMakeLists.txt`
- **Purpose:** Build/install libcurl option manpages for this subdirectory.
- **Key symbols/config:** `curl_transform_makefile_inc`, `man_MANS`, `curl_add_manual_pages`, target `curl-opts-man`, install guard `CURL_DISABLE_INSTALL`.
- **Dependencies/integration:** Feeds into top-level `curl-man`; reads `Makefile.inc`, generates pages in build dir, installs to `${CMAKE_INSTALL_MANDIR}/man3`.
- **Risks/study notes:** Breakage if `Makefile.inc`/`man_MANS` drift; verify generated list matches markdown sources.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLINFO_ACTIVESOCKET.md`
- **Purpose:** Document how to fetch active socket fd/handle after transfer.
- **Key symbols/config:** `CURLINFO_ACTIVESOCKET`, `curl_socket_t`, `CURL_SOCKET_BAD`; replacement for `CURLINFO_LASTSOCKET`.
- **Dependencies/integration:** Usually paired with `CURLOPT_CONNECT_ONLY` and `curl_easy_getinfo`.
- **Risks/study notes:** Socket lifetime owned by libcurl; avoid closing/freeing directly.

## FILE: `.../CURLINFO_APPCONNECT_TIME.md`
- **Purpose:** TLS/SSH handshake timing metric in seconds.
- **Key symbols/config:** `CURLINFO_APPCONNECT_TIME` (`double`), redirect times are cumulative.
- **Dependencies/integration:** Read after `curl_easy_perform`; compare with `CURLINFO_PRETRANSFER_TIME`.
- **Risks/study notes:** Multiplexing can delay pretransfer relative to appconnect.

## FILE: `.../CURLINFO_APPCONNECT_TIME_T.md`
- **Purpose:** Microsecond variant of app-connect timing.
- **Key symbols/config:** `CURLINFO_APPCONNECT_TIME_T` (`curl_off_t`).
- **Dependencies/integration:** Timing family with `_TIME_T` counters.
- **Risks/study notes:** Prefer `_T` APIs for precision/type safety.

## FILE: `.../CURLINFO_CAINFO.md`
- **Purpose:** Get built-in default CA bundle file path.
- **Key symbols/config:** `CURLINFO_CAINFO` -> `char **path`; can be `NULL`.
- **Dependencies/integration:** Complements `CURLOPT_CAINFO`; backend capability caveat in multi-SSL builds.
- **Risks/study notes:** Returned path may not apply to currently selected TLS backend.

## FILE: `.../CURLINFO_CAPATH.md`
- **Purpose:** Get built-in default CA directory path.
- **Key symbols/config:** `CURLINFO_CAPATH`; backend-limited support list.
- **Dependencies/integration:** Complements `CURLOPT_CAPATH`.
- **Risks/study notes:** Non-supporting backend can still return string in multi-backend builds.

## FILE: `.../CURLINFO_CERTINFO.md`
- **Purpose:** Access parsed certificate chain details.
- **Key symbols/config:** `CURLINFO_CERTINFO`, `struct curl_certinfo`, requires `CURLOPT_CERTINFO=1`.
- **Dependencies/integration:** Per-cert `curl_slist` records vary by TLS backend.
- **Risks/study notes:** Parsing format is textual/backend-dependent; do not assume stable fields.

## FILE: `.../CURLINFO_CONDITION_UNMET.md`
- **Purpose:** Tell whether time condition / 304 made transfer conditional-miss.
- **Key symbols/config:** `CURLINFO_CONDITION_UNMET` (`long` 0/1).
- **Dependencies/integration:** Used with `CURLOPT_TIMECONDITION` / `CURLOPT_TIMEVALUE`.
- **Risks/study notes:** `1` may also come from custom conditional headers yielding HTTP 304.

## FILE: `.../CURLINFO_CONNECT_TIME.md`
- **Purpose:** Time to complete connection in seconds.
- **Key symbols/config:** `CURLINFO_CONNECT_TIME` (`double`), cumulative over redirects.
- **Dependencies/integration:** Timing breakdown metric.
- **Risks/study notes:** Includes proxy connect path where relevant.

## FILE: `.../CURLINFO_CONNECT_TIME_T.md`
- **Purpose:** Microsecond connect-time metric.
- **Key symbols/config:** `CURLINFO_CONNECT_TIME_T` (`curl_off_t`).
- **Dependencies/integration:** Pair with `CURLOPT_CONNECTTIMEOUT`.
- **Risks/study notes:** Prefer `_T` over floating-point variant.

## FILE: `.../CURLINFO_CONN_ID.md`
- **Purpose:** Expose last-used connection identifier.
- **Key symbols/config:** `CURLINFO_CONN_ID` (`curl_off_t`, `-1` if none).
- **Dependencies/integration:** Unique within shared connection cache / multi handle.
- **Risks/study notes:** ID scope is cache-local, not global process-wide.

## FILE: `.../CURLINFO_CONTENT_LENGTH_DOWNLOAD.md`
- **Purpose:** Read response `Content-Length` as `double`.
- **Key symbols/config:** Deprecated; unknown size `-1`.
- **Dependencies/integration:** Legacy alongside `_T` replacement.
- **Risks/study notes:** Precision/type issues; migrate to `_DOWNLOAD_T`.

## FILE: `.../CURLINFO_CONTENT_LENGTH_DOWNLOAD_T.md`
- **Purpose:** Read response `Content-Length` as `curl_off_t`.
- **Key symbols/config:** `CURLINFO_CONTENT_LENGTH_DOWNLOAD_T`, unknown `-1`.
- **Dependencies/integration:** Better for large payload handling.
- **Risks/study notes:** Header value can be absent/wrong for compressed/chunked responses.

## FILE: `.../CURLINFO_CONTENT_LENGTH_UPLOAD.md`
- **Purpose:** Read declared upload size as `double`.
- **Key symbols/config:** Deprecated since 7.55.0.
- **Dependencies/integration:** Legacy counterpart to `_UPLOAD_T`.
- **Risks/study notes:** Use `_T` APIs to avoid overflow/precision loss.

## FILE: `.../CURLINFO_CONTENT_LENGTH_UPLOAD_T.md`
- **Purpose:** Read declared upload size as `curl_off_t`.
- **Key symbols/config:** `CURLINFO_CONTENT_LENGTH_UPLOAD_T`, unknown `-1`.
- **Dependencies/integration:** Upload diagnostics.
- **Risks/study notes:** Reports specified size, not necessarily accepted bytes.

## FILE: `.../CURLINFO_CONTENT_TYPE.md`
- **Purpose:** Get response `Content-Type`.
- **Key symbols/config:** `CURLINFO_CONTENT_TYPE` -> private `char*` memory; do not free.
- **Dependencies/integration:** HTTP metadata; `curl_easy_header` is newer path.
- **Risks/study notes:** Can be `NULL` if absent/invalid.

## FILE: `.../CURLINFO_COOKIELIST.md`
- **Purpose:** Export all known cookies from engine.
- **Key symbols/config:** returns `struct curl_slist*`; caller must `curl_slist_free_all`.
- **Dependencies/integration:** Requires cookie engine enabled.
- **Risks/study notes:** Includes expired cookies; imported Set-Cookie without domain not exported.

## FILE: `.../CURLINFO_EARLYDATA_SENT_T.md`
- **Purpose:** Inspect TLS 1.3 early data byte count.
- **Key symbols/config:** `CURLINFO_EARLYDATA_SENT_T` (`curl_off_t`), negative means rejected bytes.
- **Dependencies/integration:** Requires `CURLSSLOPT_EARLYDATA`; GnuTLS backend.
- **Risks/study notes:** Nonzero does not guarantee server acceptance.

## FILE: `.../CURLINFO_EFFECTIVE_METHOD.md`
- **Purpose:** Get final HTTP method used (after redirects/auth flows).
- **Key symbols/config:** `CURLINFO_EFFECTIVE_METHOD` -> private `char*`.
- **Dependencies/integration:** Useful with `CURLOPT_FOLLOWLOCATION` and custom methods.
- **Risks/study notes:** Final method may differ from initial request intent.

## FILE: `.../CURLINFO_EFFECTIVE_URL.md`
- **Purpose:** Get final URL after redirects.
- **Key symbols/config:** `CURLINFO_EFFECTIVE_URL` -> private `char*`.
- **Dependencies/integration:** Core redirect reporting metric.
- **Risks/study notes:** Memory reused/freed by handle lifecycle.

## FILE: `.../CURLINFO_FILETIME.md`
- **Purpose:** Get remote file timestamp (`long`, epoch seconds).
- **Key symbols/config:** requires `CURLOPT_FILETIME=1`; unknown `-1`.
- **Dependencies/integration:** Works for HTTP/FTP/SFTP.
- **Risks/study notes:** 32-bit `long` year-2038 limitations; prefer `_FILETIME_T`.

## FILE: `.../CURLINFO_FILETIME_T.md`
- **Purpose:** 64-bit-safe remote file timestamp retrieval.
- **Key symbols/config:** `CURLINFO_FILETIME_T` (`curl_off_t`), requires `CURLOPT_FILETIME`.
- **Dependencies/integration:** Alternative to `CURLINFO_FILETIME`.
- **Risks/study notes:** `-1` still ambiguous (unknown/unsupported/hidden).

## FILE: `.../CURLINFO_FTP_ENTRY_PATH.md`
- **Purpose:** Report server entry/home path after FTP/SFTP login.
- **Key symbols/config:** `CURLINFO_FTP_ENTRY_PATH` -> private `char*`.
- **Dependencies/integration:** Post-login environment introspection.
- **Risks/study notes:** `NULL` on errors; path semantics server-dependent.

## FILE: `.../CURLINFO_HEADER_SIZE.md`
- **Purpose:** Total received header bytes.
- **Key symbols/config:** `CURLINFO_HEADER_SIZE` (`long`), includes suppressed CONNECT headers.
- **Dependencies/integration:** Useful for accounting/debugging.
- **Risks/study notes:** Includes all response headers across protocol behavior.

## FILE: `.../CURLINFO_HTTPAUTH_AVAIL.md`
- **Purpose:** Bitmask of auth methods offered by server.
- **Key symbols/config:** `CURLINFO_HTTPAUTH_AVAIL` (`long` bitmask).
- **Dependencies/integration:** Map bits per `CURLOPT_HTTPAUTH`.
- **Risks/study notes:** Meaningful only when challenge/401 observed.

## FILE: `.../CURLINFO_HTTPAUTH_USED.md`
- **Purpose:** Report actual HTTP auth method used.
- **Key symbols/config:** `CURLINFO_HTTPAUTH_USED`, zero or one bit set.
- **Dependencies/integration:** Post-transfer auth auditing.
- **Risks/study notes:** Newer API (8.12.0); check version availability.

## FILE: `.../CURLINFO_HTTP_CONNECTCODE.md`
- **Purpose:** Response code from proxy CONNECT handshake.
- **Key symbols/config:** `CURLINFO_HTTP_CONNECTCODE`.
- **Dependencies/integration:** Separate from `CURLINFO_RESPONSE_CODE`.
- **Risks/study notes:** Zero when no CONNECT used or unavailable.

## FILE: `.../CURLINFO_HTTP_VERSION.md`
- **Purpose:** HTTP version used for last transfer.
- **Key symbols/config:** returns `CURL_HTTP_VERSION_*` enum values.
- **Dependencies/integration:** Negotiation diagnostics for H1/H2/H3.
- **Risks/study notes:** `0` means undetermined.

## FILE: `.../CURLINFO_LASTSOCKET.md`
- **Purpose:** Legacy socket getter.
- **Key symbols/config:** Deprecated; returns `long` socket, `-1` invalid.
- **Dependencies/integration:** Replaced by `CURLINFO_ACTIVESOCKET`.
- **Risks/study notes:** Broken on win64 due type width mismatch.

## FILE: `.../CURLINFO_LOCAL_IP.md`
- **Purpose:** Local endpoint IP used by recent connection.
- **Key symbols/config:** `CURLINFO_LOCAL_IP` -> private `char*`.
- **Dependencies/integration:** Network diagnostics (multi-homed/IPv6).
- **Risks/study notes:** Copy string if needed across subsequent transfers.

## FILE: `.../CURLINFO_LOCAL_PORT.md`
- **Purpose:** Local TCP/UDP port used.
- **Key symbols/config:** `CURLINFO_LOCAL_PORT` (`long`), `-1` if none.
- **Dependencies/integration:** Works with QUIC (UDP) and TCP.
- **Risks/study notes:** No meaning for protocols without ports.

## FILE: `.../CURLINFO_NAMELOOKUP_TIME.md`
- **Purpose:** DNS lookup duration in seconds.
- **Key symbols/config:** `CURLINFO_NAMELOOKUP_TIME` (`double`), redirect-cumulative.
- **Dependencies/integration:** Timing analysis.
- **Risks/study notes:** Includes all redirects; not per-hop unless manually tracked.

## FILE: `.../CURLINFO_NAMELOOKUP_TIME_T.md`
- **Purpose:** DNS lookup duration in microseconds.
- **Key symbols/config:** `CURLINFO_NAMELOOKUP_TIME_T` (`curl_off_t`).
- **Dependencies/integration:** Precision timing family.
- **Risks/study notes:** Prefer for stable numeric handling.

## FILE: `.../CURLINFO_NUM_CONNECTS.md`
- **Purpose:** Count successful new connections created for transfer.
- **Key symbols/config:** `CURLINFO_NUM_CONNECTS` (`long`).
- **Dependencies/integration:** Combine with redirect count to reason about reuse.
- **Risks/study notes:** Only successful connects counted.

## FILE: `.../CURLINFO_OS_ERRNO.md`
- **Purpose:** Fetch saved OS errno from network failure paths.
- **Key symbols/config:** `CURLINFO_OS_ERRNO`; relevant CURLE_* list documented.
- **Dependencies/integration:** Low-level error diagnostics.
- **Risks/study notes:** Behavior changed in 8.8.0 (saved errno now cleared before transfer).

## FILE: `.../CURLINFO_POSTTRANSFER_TIME_T.md`
- **Purpose:** Time until last byte sent (upload-side milestone).
- **Key symbols/config:** `CURLINFO_POSTTRANSFER_TIME_T` microseconds.
- **Dependencies/integration:** Useful for request transmit latency profiling.
- **Risks/study notes:** Added 8.10.0; version-gate if targeting older libcurl.

## FILE: `.../CURLINFO_PRETRANSFER_TIME.md`
- **Purpose:** Time until transfer is about to start.
- **Key symbols/config:** `CURLINFO_PRETRANSFER_TIME` (`double`), includes protocol setup.
- **Dependencies/integration:** Compared with connect/appconnect/starttransfer.
- **Risks/study notes:** Multiplexing/queueing can shift interpretation.

## FILE: `.../CURLINFO_PRETRANSFER_TIME_T.md`
- **Purpose:** Microsecond pretransfer timing.
- **Key symbols/config:** `CURLINFO_PRETRANSFER_TIME_T`.
- **Dependencies/integration:** Timing family `_T` precision variant.
- **Risks/study notes:** Same semantic caveats as non-`_T`.

## FILE: `.../CURLINFO_PRIMARY_IP.md`
- **Purpose:** Remote peer IP of latest connection.
- **Key symbols/config:** `CURLINFO_PRIMARY_IP` -> private `char*`.
- **Dependencies/integration:** Endpoint diagnostics.
- **Risks/study notes:** Copy immediately if persistence needed.

## FILE: `.../CURLINFO_PRIMARY_PORT.md`
- **Purpose:** Remote destination port actually used.
- **Key symbols/config:** `CURLINFO_PRIMARY_PORT`; proxy port if proxied; `-1` if none.
- **Dependencies/integration:** Distinguishes URL vs proxy endpoint.
- **Risks/study notes:** QUIC uses UDP semantics.

## FILE: `.../CURLINFO_PRIVATE.md`
- **Purpose:** Retrieve app-private pointer set on easy handle.
- **Key symbols/config:** `CURLINFO_PRIVATE` (typed as `char**`, logically `void*`).
- **Dependencies/integration:** Handle-to-app context mapping.
- **Risks/study notes:** Type-cast carefully to avoid strict-aliasing confusion.

## FILE: `.../CURLINFO_PROTOCOL.md`
- **Purpose:** Legacy numeric scheme indicator.
- **Key symbols/config:** `CURLINFO_PROTOCOL` returns `CURLPROTO_*`.
- **Dependencies/integration:** Deprecated in favor of `CURLINFO_SCHEME`.
- **Risks/study notes:** Cannot represent all schemes; avoid in new code.

## FILE: `.../CURLINFO_PROXYAUTH_AVAIL.md`
- **Purpose:** Bitmask of proxy auth methods advertised.
- **Key symbols/config:** `CURLINFO_PROXYAUTH_AVAIL`.
- **Dependencies/integration:** Interpret via `CURLOPT_PROXYAUTH` constants.
- **Risks/study notes:** Meaningful only after proxy auth challenge.

## FILE: `.../CURLINFO_PROXYAUTH_USED.md`
- **Purpose:** Actual proxy auth method used.
- **Key symbols/config:** `CURLINFO_PROXYAUTH_USED`, zero/one bit.
- **Dependencies/integration:** Security auditing and telemetry.
- **Risks/study notes:** Added 8.12.0; requires runtime feature awareness.

## FILE: `.../CURLINFO_PROXY_ERROR.md`
- **Purpose:** Fine-grained proxy failure code for `CURLE_PROXY`.
- **Key symbols/config:** `CURLINFO_PROXY_ERROR`, `CURLproxycode` enum (`CURLPX_*`).
- **Dependencies/integration:** SOCKS/proxy troubleshooting beyond generic CURLcode.
- **Risks/study notes:** Zero means no detailed code available.

## FILE: `.../CURLINFO_PROXY_SSL_VERIFYRESULT.md`
- **Purpose:** TLS cert verification result for HTTPS proxy.
- **Key symbols/config:** `CURLINFO_PROXY_SSL_VERIFYRESULT`; `0` success.
- **Dependencies/integration:** Tied to `CURLOPT_PROXY_SSL_VERIFYPEER`.
- **Risks/study notes:** Only meaningful for HTTPS proxy paths.

## FILE: `.../CURLINFO_QUEUE_TIME_T.md`
- **Purpose:** Time transfer waited queued before real start.
- **Key symbols/config:** `CURLINFO_QUEUE_TIME_T` microseconds.
- **Dependencies/integration:** Multi-handle resource/limit contention analysis.
- **Risks/study notes:** High values usually indicate connection limit or resolve backlog.

## FILE: `.../CURLINFO_REDIRECT_COUNT.md`
- **Purpose:** Number of redirects actually followed.
- **Key symbols/config:** `CURLINFO_REDIRECT_COUNT` (`long`).
- **Dependencies/integration:** Requires follow behavior to be relevant.
- **Risks/study notes:** Count is followed redirects, not merely offered.

## FILE: `.../CURLINFO_REDIRECT_TIME.md`
- **Purpose:** Total time spent in redirect hops (seconds).
- **Key symbols/config:** `CURLINFO_REDIRECT_TIME` (`double`).
- **Dependencies/integration:** Related to count/url/time_t redirect metrics.
- **Risks/study notes:** Aggregated timing includes connect/name lookup/pretransfer.

## FILE: `.../CURLINFO_REDIRECT_TIME_T.md`
- **Purpose:** Microsecond redirect timing aggregate.
- **Key symbols/config:** `CURLINFO_REDIRECT_TIME_T`.
- **Dependencies/integration:** Use with redirect count to profile chains.
- **Risks/study notes:** No per-hop breakdown.

## FILE: `.../CURLINFO_REDIRECT_URL.md`
- **Purpose:** URL that redirect would target (even if not followed).
- **Key symbols/config:** `CURLINFO_REDIRECT_URL` -> private `char*`.
- **Dependencies/integration:** Custom redirect policy implementations.
- **Risks/study notes:** Also set when max-redirect limit blocks follow.

## FILE: `.../CURLINFO_REFERER.md`
- **Purpose:** Get referrer header actually used in last request.
- **Key symbols/config:** `CURLINFO_REFERER` -> private `char*`.
- **Dependencies/integration:** Complements `CURLOPT_REFERER`/`CURLOPT_AUTOREFERER`.
- **Risks/study notes:** HTTP-only; value may be absent.

## FILE: `.../CURLINFO_REQUEST_SIZE.md`
- **Purpose:** Total sent request size (currently HTTP focused).
- **Key symbols/config:** `CURLINFO_REQUEST_SIZE` (`long`).
- **Dependencies/integration:** Includes multiple requests if redirects followed.
- **Risks/study notes:** Not full payload accounting for all protocols.

## FILE: `.../CURLINFO_RESPONSE_CODE.md`
- **Purpose:** Last server response code (HTTP/FTP/SMTP/LDAP).
- **Key symbols/config:** `CURLINFO_RESPONSE_CODE`, legacy alias `CURLINFO_HTTP_CODE`.
- **Dependencies/integration:** General status handling; separate from proxy CONNECT code.
- **Risks/study notes:** Zero if no response code received.

## FILE: `.../CURLINFO_RETRY_AFTER.md`
- **Purpose:** Parse `Retry-After` into seconds.
- **Key symbols/config:** `CURLINFO_RETRY_AFTER` (`curl_off_t`), default 0.
- **Dependencies/integration:** Backoff/retry controllers.
- **Risks/study notes:** Since 8.12.0 negative parsed dates are clamped to 0.

## FILE: `.../CURLINFO_RTSP_CLIENT_CSEQ.md`
- **Purpose:** Next RTSP client CSeq expected.
- **Key symbols/config:** `CURLINFO_RTSP_CLIENT_CSEQ`.
- **Dependencies/integration:** RTSP session sequencing logic.
- **Risks/study notes:** Specialized; only meaningful in RTSP workflows.

## FILE: `.../CURLINFO_RTSP_CSEQ_RECV.md`
- **Purpose:** Last received RTSP CSeq.
- **Key symbols/config:** `CURLINFO_RTSP_CSEQ_RECV`.
- **Dependencies/integration:** Diagnose `CURLE_RTSP_CSEQ_ERROR`.
- **Risks/study notes:** Value interpretation requires RTSP state context.

## FILE: `.../CURLINFO_RTSP_SERVER_CSEQ.md`
- **Purpose:** Next server CSeq expected by app.
- **Key symbols/config:** `CURLINFO_RTSP_SERVER_CSEQ`.
- **Dependencies/integration:** Session resume across connections.
- **Risks/study notes:** Server-initiated requests not implemented.

## FILE: `.../CURLINFO_RTSP_SESSION_ID.md`
- **Purpose:** Obtain latest RTSP Session-ID.
- **Key symbols/config:** `CURLINFO_RTSP_SESSION_ID` -> private `char*`.
- **Dependencies/integration:** Needed for RTSP session migration/resume.
- **Risks/study notes:** Must copy if needed after handle cleanup.

## FILE: `.../CURLINFO_SCHEME.md`
- **Purpose:** Return actual scheme string used.
- **Key symbols/config:** `CURLINFO_SCHEME` -> private `char*`; case-insensitive compare.
- **Dependencies/integration:** Replacement for deprecated numeric protocol info.
- **Risks/study notes:** Case can vary by backend/path.

## FILE: `.../CURLINFO_SIZE_DELIVERED.md`
- **Purpose:** Count bytes delivered to write callback.
- **Key symbols/config:** `CURLINFO_SIZE_DELIVERED` (`curl_off_t`), reset per transfer.
- **Dependencies/integration:** Differs from download size when auto-decompression enabled.
- **Risks/study notes:** Includes headers only if `CURLOPT_HEADER` set.

## FILE: `.../CURLINFO_SIZE_DOWNLOAD.md`
- **Purpose:** Legacy downloaded-body byte count (`double`).
- **Key symbols/config:** Deprecated; excludes metadata/headers.
- **Dependencies/integration:** Superseded by `_SIZE_DOWNLOAD_T`.
- **Risks/study notes:** Precision limits for large transfers.

## FILE: `.../CURLINFO_SIZE_DOWNLOAD_T.md`
- **Purpose:** Downloaded-body byte count (`curl_off_t`).
- **Key symbols/config:** `CURLINFO_SIZE_DOWNLOAD_T`.
- **Dependencies/integration:** Preferred payload accounting.
- **Risks/study notes:** Represents compressed transfer size unless using delivered metric.

## FILE: `.../CURLINFO_SIZE_UPLOAD.md`
- **Purpose:** Legacy uploaded byte count (`double`).
- **Key symbols/config:** Deprecated since 7.55.0.
- **Dependencies/integration:** Replaced by `_SIZE_UPLOAD_T`.
- **Risks/study notes:** Avoid for exact accounting.

## FILE: `.../CURLINFO_SIZE_UPLOAD_T.md`
- **Purpose:** Uploaded byte count (`curl_off_t`).
- **Key symbols/config:** `CURLINFO_SIZE_UPLOAD_T`.
- **Dependencies/integration:** Upload telemetry.
- **Risks/study notes:** Semantics are total uploaded bytes, not necessarily accepted data.

## FILE: `.../CURLINFO_SPEED_DOWNLOAD.md`
- **Purpose:** Legacy average download speed (`double` B/s).
- **Key symbols/config:** Deprecated in favor of `_T`.
- **Dependencies/integration:** Post-transfer perf summary.
- **Risks/study notes:** Floating-point rounding.

## FILE: `.../CURLINFO_SPEED_DOWNLOAD_T.md`
- **Purpose:** Average download speed as integer B/s.
- **Key symbols/config:** `CURLINFO_SPEED_DOWNLOAD_T` (`curl_off_t`).
- **Dependencies/integration:** Better for metrics storage/aggregation.
- **Risks/study notes:** Average hides burstiness/latency spikes.

## FILE: `.../CURLINFO_SPEED_UPLOAD.md`
- **Purpose:** Legacy average upload speed (`double` B/s).
- **Key symbols/config:** Deprecated.
- **Dependencies/integration:** Replaced by `_SPEED_UPLOAD_T`.
- **Risks/study notes:** Prefer `_T`.

## FILE: `.../CURLINFO_SPEED_UPLOAD_T.md`
- **Purpose:** Average upload speed as integer B/s.
- **Key symbols/config:** `CURLINFO_SPEED_UPLOAD_T`.
- **Dependencies/integration:** Upload performance reporting.
- **Risks/study notes:** Average-only metric.

## FILE: `.../CURLINFO_SSL_ENGINES.md`
- **Purpose:** Enumerate OpenSSL engine names.
- **Key symbols/config:** returns `curl_slist*`; caller frees list.
- **Dependencies/integration:** Relevant only on OpenSSL backend.
- **Risks/study notes:** Listed engines may not all be runtime-loadable.

## FILE: `.../CURLINFO_SSL_VERIFYRESULT.md`
- **Purpose:** Server certificate verification result.
- **Key symbols/config:** `CURLINFO_SSL_VERIFYRESULT`; `0` good.
- **Dependencies/integration:** Tied to `CURLOPT_SSL_VERIFYPEER`.
- **Risks/study notes:** Nonzero is backend-specific verify code mapping.

## FILE: `.../CURLINFO_STARTTRANSFER_TIME.md`
- **Purpose:** Time-to-first-byte in seconds.
- **Key symbols/config:** `CURLINFO_STARTTRANSFER_TIME`, includes pretransfer+server think time.
- **Dependencies/integration:** Latency SLI/SLO candidate.
- **Risks/study notes:** Aggregates across redirects.

## FILE: `.../CURLINFO_STARTTRANSFER_TIME_T.md`
- **Purpose:** Microsecond TTFB metric.
- **Key symbols/config:** `CURLINFO_STARTTRANSFER_TIME_T`.
- **Dependencies/integration:** High-resolution latency measurement.
- **Risks/study notes:** Same aggregate semantics as non-`_T`.

## FILE: `.../CURLINFO_TLS_SESSION.md`
- **Purpose:** Legacy access to TLS session internals.
- **Key symbols/config:** Deprecated; differs from TLS_SSL_PTR for OpenSSL/wolfSSL pointer type.
- **Dependencies/integration:** Compatibility bridge with older code.
- **Risks/study notes:** Prefer `CURLINFO_TLS_SSL_PTR` for safer modern usage.

## FILE: `.../CURLINFO_TLS_SSL_PTR.md`
- **Purpose:** Expose backend + live TLS session pointer.
- **Key symbols/config:** `struct curl_tlssessioninfo { backend, internals }`.
- **Dependencies/integration:** Advanced integration with backend APIs (OpenSSL, GnuTLS, etc.).
- **Risks/study notes:** Documented limitations for manual cert validation/renegotiation/multi-channel FTP.

## FILE: `.../CURLINFO_TOTAL_TIME.md`
- **Purpose:** Total transfer time in seconds.
- **Key symbols/config:** `CURLINFO_TOTAL_TIME` (`double`), redirect-cumulative.
- **Dependencies/integration:** End-to-end elapsed metric.
- **Risks/study notes:** Includes queue/connect/transfer phases together.

## FILE: `.../CURLINFO_TOTAL_TIME_T.md`
- **Purpose:** Total transfer time in microseconds.
- **Key symbols/config:** `CURLINFO_TOTAL_TIME_T`.
- **Dependencies/integration:** Preferred precision for instrumentation.
- **Risks/study notes:** Same cumulative semantics.

## FILE: `.../CURLINFO_USED_PROXY.md`
- **Purpose:** Boolean: whether proxy actually used.
- **Key symbols/config:** `CURLINFO_USED_PROXY` (`long` 0/nonzero).
- **Dependencies/integration:** Works with `CURLOPT_PROXY` + `CURLOPT_NOPROXY`.
- **Risks/study notes:** Good for policy audit and debugging bypass behavior.

## FILE: `.../CURLINFO_XFER_ID.md`
- **Purpose:** Per-transfer identifier within connection cache scope.
- **Key symbols/config:** `CURLINFO_XFER_ID` (`curl_off_t`, `-1` before start).
- **Dependencies/integration:** Correlate events/logs for concurrent transfers.
- **Risks/study notes:** Scope is cache/multi-local, not global.

## FILE: `.../CURLMINFO_XFERS_ADDED.md`
- **Purpose:** Cumulative count of easy handles ever added to multi.
- **Key symbols/config:** `curl_multi_get_offt(..., CURLMINFO_XFERS_ADDED, ...)`.
- **Dependencies/integration:** Includes internal handles (e.g., DoH).
- **Risks/study notes:** Not current in-flight count.

## FILE: `.../CURLMINFO_XFERS_CURRENT.md`
- **Purpose:** Current number of handles managed by multi.
- **Key symbols/config:** `CURLMINFO_XFERS_CURRENT`.
- **Dependencies/integration:** Includes internal handles.
- **Risks/study notes:** Different from running/pending/done subsets.

## FILE: `.../CURLMINFO_XFERS_DONE.md`
- **Purpose:** Finished handles waiting to be consumed by `curl_multi_info_read`.
- **Key symbols/config:** `CURLMINFO_XFERS_DONE`.
- **Dependencies/integration:** Event-loop/message-drain monitoring.
- **Risks/study notes:** Can grow if app fails to drain info queue.

## FILE: `.../CURLMINFO_XFERS_PENDING.md`
- **Purpose:** Count handles queued, not yet started.
- **Key symbols/config:** `CURLMINFO_XFERS_PENDING`.
- **Dependencies/integration:** Reflects connection/dns/multiplex gating.
- **Risks/study notes:** Useful to tune connection limits and thread resolver.

## FILE: `.../CURLMINFO_XFERS_RUNNING.md`
- **Purpose:** Count actively running transfers.
- **Key symbols/config:** `CURLMINFO_XFERS_RUNNING`.
- **Dependencies/integration:** Runtime load signal.
- **Risks/study notes:** Distinct from current (which includes pending/internal).

## FILE: `.../CURLMOPT_CHUNK_LENGTH_PENALTY_SIZE.md`
- **Purpose:** Historical pipelining chunk penalty threshold.
- **Key symbols/config:** `CURLMOPT_CHUNK_LENGTH_PENALTY_SIZE`.
- **Dependencies/integration:** No-op since pipelining removal (7.62.0).
- **Risks/study notes:** Legacy option; avoid relying on it.

## FILE: `.../CURLMOPT_CONTENT_LENGTH_PENALTY_SIZE.md`
- **Purpose:** Historical pipelining length penalty threshold.
- **Key symbols/config:** `CURLMOPT_CONTENT_LENGTH_PENALTY_SIZE`.
- **Dependencies/integration:** No function since 7.62.0.
- **Risks/study notes:** Keep only for backward-compat code paths.

## FILE: `.../CURLMOPT_MAXCONNECTS.md`
- **Purpose:** Cap connection cache size for multi.
- **Key symbols/config:** `CURLMOPT_MAXCONNECTS` (`long` max).
- **Dependencies/integration:** Works with connection reuse/pooling; separate from active-connection limit.
- **Risks/study notes:** Lowering value affects future reuse, not active transfers.

## FILE: `.../CURLMOPT_MAX_CONCURRENT_STREAMS.md`
- **Purpose:** Max concurrent streams per H2/H3 connection.
- **Key symbols/config:** `CURLMOPT_MAX_CONCURRENT_STREAMS`, default 100.
- **Dependencies/integration:** Multiplex behavior tuning.
- **Risks/study notes:** Subject to peer/resource constraints; high values can stress app/backends.

## FILE: `.../CURLMOPT_MAX_HOST_CONNECTIONS.md`
- **Purpose:** Per-host simultaneous connection cap.
- **Key symbols/config:** `CURLMOPT_MAX_HOST_CONNECTIONS`; default unlimited.
- **Dependencies/integration:** Queues excess transfers; includes proxy-as-host case.
- **Risks/study notes:** Queue wait counts against timeout/connect-timeout budgets.

## FILE: `.../CURLMOPT_MAX_PIPELINE_LENGTH.md`
- **Purpose:** Historical max pipeline depth.
- **Key symbols/config:** `CURLMOPT_MAX_PIPELINE_LENGTH`.
- **Dependencies/integration:** No function since pipelining removal.
- **Risks/study notes:** Legacy no-op for modern versions.

## FILE: `.../CURLMOPT_MAX_TOTAL_CONNECTIONS.md`
- **Purpose:** Global simultaneous connection cap for multi.
- **Key symbols/config:** `CURLMOPT_MAX_TOTAL_CONNECTIONS`; default 0 (no explicit cap).
- **Dependencies/integration:** Excess transfers queued; impacts timeout behavior.
- **Risks/study notes:** Over-tight caps can starve queued transfers.

## FILE: `.../CURLMOPT_NETWORK_CHANGED.md`
- **Purpose:** Trigger connection/DNS cache clearing after network changes.
- **Key symbols/config:** `CURLMNWC_CLEAR_ALL`, `_CLEAR_CONNS`, `_CLEAR_DNS`.
- **Dependencies/integration:** Affects only multi-owned caches, not shared-handle caches.
- **Risks/study notes:** One-shot trigger semantics; ongoing transfers continue.

## FILE: `.../CURLMOPT_NOTIFYDATA.md`
- **Purpose:** User pointer for multi notification callback.
- **Key symbols/config:** `CURLMOPT_NOTIFYDATA`.
- **Dependencies/integration:** Consumed by `CURLMOPT_NOTIFYFUNCTION`.
- **Risks/study notes:** Lifetime must outlive callback invocations.

## FILE: `.../CURLMOPT_NOTIFYFUNCTION.md`
- **Purpose:** Register callback for multi-handle notifications.
- **Key symbols/config:** notifications like `CURLMNOTIFY_INFO_READ`, `CURLMNOTIFY_EASY_DONE`.
- **Dependencies/integration:** Works with `curl_multi_notify_enable/disable`.
- **Risks/study notes:** Callback may fire during cleanup; can include internal handles.

## FILE: `.../CURLMOPT_PIPELINING.md`
- **Purpose:** Control multiplex/pipelining behavior.
- **Key symbols/config:** `CURLPIPE_MULTIPLEX` default on; `CURLPIPE_HTTP1` deprecated/no-op.
- **Dependencies/integration:** Multi transfer scheduling for shared connections.
- **Risks/study notes:** Terminology historical; HTTP/1 pipelining removed.

## FILE: `.../CURLMOPT_PIPELINING_SERVER_BL.md`
- **Purpose:** Legacy server blocklist for HTTP pipelining.
- **Key symbols/config:** `CURLMOPT_PIPELINING_SERVER_BL`.
- **Dependencies/integration:** No function since 7.62.0.
- **Risks/study notes:** Kept for compatibility only.

## FILE: `.../CURLMOPT_PIPELINING_SITE_BL.md`
- **Purpose:** Legacy site blocklist for HTTP pipelining.
- **Key symbols/config:** `CURLMOPT_PIPELINING_SITE_BL`.
- **Dependencies/integration:** No function since pipelining removal.
- **Risks/study notes:** Modern code should not depend on this.

## FILE: `.../CURLMOPT_PUSHDATA.md`
- **Purpose:** User pointer passed to HTTP/2 server-push callback.
- **Key symbols/config:** `CURLMOPT_PUSHDATA`.
- **Dependencies/integration:** Used with `CURLMOPT_PUSHFUNCTION`.
- **Risks/study notes:** Pointer lifetime must cover push callback activity.

## FILE: `.../CURLMOPT_PUSHFUNCTION.md`
- **Purpose:** Decide accept/deny/error for incoming server pushes.
- **Key symbols/config:** callback returns `CURL_PUSH_OK`, `CURL_PUSH_DENY`, `CURL_PUSH_ERROROUT`.
- **Dependencies/integration:** Access PUSH_PROMISE headers via `curl_pushheader_*`.
- **Risks/study notes:** Callback policy affects parent stream behavior.

## FILE: `.../CURLMOPT_QUICK_EXIT.md`
- **Purpose:** Allow faster shutdown by skipping expensive cleanup on timeout recovery.
- **Key symbols/config:** `CURLMOPT_QUICK_EXIT` (`1L` enable).
- **Dependencies/integration:** Multi-level analog to easy option.
- **Risks/study notes:** Docs show suspicious default (`20`) and title typo (`CURLOPT_...`); verify against source/man generation.

## FILE: `.../CURLMOPT_RESOLVE_THREADS_MAX.md`
- **Purpose:** Cap threaded DNS resolver pool size.
- **Key symbols/config:** `CURLMOPT_RESOLVE_THREADS_MAX`, default 20.
- **Dependencies/integration:** Only relevant with threaded resolver builds.
- **Risks/study notes:** Too-low cap increases pending resolves/queue latency.

## FILE: `.../CURLMOPT_SOCKETDATA.md`
- **Purpose:** User pointer passed to socket callback.
- **Key symbols/config:** `CURLMOPT_SOCKETDATA`.
- **Dependencies/integration:** Used with `CURLMOPT_SOCKETFUNCTION`.
- **Risks/study notes:** Must remain valid while multi may invoke callback.

## FILE: `.../CURLMOPT_SOCKETFUNCTION.md`
- **Purpose:** Event-loop integration callback for socket state changes.
- **Key symbols/config:** receives `CURL_POLL_IN/OUT/INOUT/REMOVE`.
- **Dependencies/integration:** Central with `curl_multi_socket_action` model.
- **Risks/study notes:** Returning error aborts all active transfers.

## FILE: `.../CURLMOPT_TIMERDATA.md`
- **Purpose:** User pointer for timer callback.
- **Key symbols/config:** `CURLMOPT_TIMERDATA`.
- **Dependencies/integration:** Paired with `CURLMOPT_TIMERFUNCTION`.
- **Risks/study notes:** Pointer lifetime across multi operations.

## FILE: `.../CURLMOPT_TIMERFUNCTION.md`
- **Purpose:** Receive next timeout deadline for multi processing.
- **Key symbols/config:** callback gets `timeout_ms` (`-1` delete timer, `0` immediate).
- **Dependencies/integration:** Drives periodic `curl_multi_socket_action`/`curl_multi_perform`.
- **Risks/study notes:** Do not call libcurl directly in zero-time callback to avoid recursion.

## FILE: `.../CURLOPT_ABSTRACT_UNIX_SOCKET.md`
- **Purpose:** Connect using abstract Unix domain socket namespace.
- **Key symbols/config:** `CURLOPT_ABSTRACT_UNIX_SOCKET`, shared storage with `CURLOPT_UNIX_SOCKET_PATH`.
- **Dependencies/integration:** Overrides TCP host connect path.
- **Risks/study notes:** Platform support varies; non-supporting platforms fail gracefully.

## FILE: `.../CURLOPT_ACCEPTTIMEOUT_MS.md`
- **Purpose:** Set active FTP server connect-back timeout.
- **Key symbols/config:** `CURLOPT_ACCEPTTIMEOUT_MS`, default 60000 ms.
- **Dependencies/integration:** Only meaningful in active FTP (`CURLOPT_FTPPORT` style).
- **Risks/study notes:** No effect in passive FTP.

## FILE: `.../CURLOPT_ACCEPT_ENCODING.md`
- **Purpose:** Advertise/enable automatic HTTP content decoding.
- **Key symbols/config:** `CURLOPT_ACCEPT_ENCODING` (`""` = all built-in, `NULL` disable).
- **Dependencies/integration:** Depends on build features (zlib/brotli/zstd); affects size metrics semantics.
- **Risks/study notes:** Decompression can amplify tiny inputs massively; apply size/safety limits.

## FILE: `.../CURLOPT_ADDRESS_SCOPE.md`
- **Purpose:** Set IPv6 scope-id for connections.
- **Key symbols/config:** `CURLOPT_ADDRESS_SCOPE` (`long`, nonnegative).
- **Dependencies/integration:** Useful for link-local IPv6.
- **Risks/study notes:** Wrong scope causes connect failures; returns bad-argument on negative.

## FILE: `.../CURLOPT_ALTSVC.md`
- **Purpose:** Configure Alt-Svc cache file path.
- **Key symbols/config:** `CURLOPT_ALTSVC`, empty string for no-load, `NULL` disable.
- **Dependencies/integration:** Works with `CURLOPT_ALTSVC_CTRL`; reads/writes cache unless readonly bit set.
- **Risks/study notes:** File permission and directory-write attacks are explicit security concerns.

## FILE: `.../CURLOPT_ALTSVC_CTRL.md`
- **Purpose:** Enable/limit Alt-Svc behavior via bitmask.
- **Key symbols/config:** `CURLALTSVC_READONLYFILE`, `_H1`, `_H2`, `_H3`.
- **Dependencies/integration:** Engine enabled when any bit set; defaults activate protocols when `CURLOPT_ALTSVC` set.
- **Risks/study notes:** Only HTTPS-origin alt-svc accepted; HTTP2/3 bits ignored if backend lacks support.

## FILE: `.../CURLOPT_APPEND.md`
- **Purpose:** Append uploads to remote file.
- **Key symbols/config:** `CURLOPT_APPEND=1`.
- **Dependencies/integration:** FTP/SFTP upload flows (`CURLOPT_UPLOAD`).
- **Risks/study notes:** Server-side append semantics/permissions vary.

## FILE: `.../CURLOPT_AUTOREFERER.md`
- **Purpose:** Auto-set `Referer` on redirects.
- **Key symbols/config:** `CURLOPT_AUTOREFERER=1`.
- **Dependencies/integration:** Works with `CURLOPT_FOLLOWLOCATION`; inspect via `CURLINFO_REFERER`.
- **Risks/study notes:** Can leak full prior URL across origins/protocol downgrades.

## FILE: `.../CURLOPT_AWS_SIGV4.md`
- **Purpose:** Enable AWS SigV4-style request signing.
- **Key symbols/config:** `CURLOPT_AWS_SIGV4` parameter format `provider1[:provider2[:region[:service]]]`.
- **Dependencies/integration:** Forces `CURLOPT_HTTPAUTH` to `CURLAUTH_AWS_SIGV4`; relies on credentials via `CURLOPT_USERPWD`.
- **Risks/study notes:** Overrides other auth types; payload hash/header handling needs careful correctness.

## FILE: `.../CURLOPT_BUFFERSIZE.md`
- **Purpose:** Request receive buffer size.
- **Key symbols/config:** `CURLOPT_BUFFERSIZE` min 1024, max `CURL_MAX_READ_SIZE` (10MB), default 16KB.
- **Dependencies/integration:** Affects callback chunking and some protocol throughput.
- **Risks/study notes:** Do not set during active transfer; since 8.7.0 buffer is per-multi shared.

## FILE: `.../CURLOPT_CAINFO.md`
- **Purpose:** Set CA bundle file for peer verification.
- **Key symbols/config:** `CURLOPT_CAINFO` path string; default build/system-specific.
- **Dependencies/integration:** Used with TLS verify options; discover default via `CURLINFO_CAINFO`.
- **Risks/study notes:** Backend/platform nuances (Schannel behavior differs by Windows version).

## FILE: `.../CURLOPT_CAINFO_BLOB.md`
- **Purpose:** Provide CA bundle from in-memory PEM blob.
- **Key symbols/config:** `CURLOPT_CAINFO_BLOB` with `struct curl_blob` and `CURL_BLOB_COPY`.
- **Dependencies/integration:** Overrides file-based `CURLOPT_CAINFO`.
- **Risks/study notes:** Backend support is version-dependent; verify target runtime matrix.

## FILE: `.../CURLOPT_CAPATH.md`
- **Purpose:** Set directory containing CA cert files.
- **Key symbols/config:** `CURLOPT_CAPATH` (OpenSSL-style hashed dir expectations).
- **Dependencies/integration:** Complements verify-peer flow; default discoverable via `CURLINFO_CAPATH`.
- **Risks/study notes:** Not supported by all backends/platforms (notably Windows/OpenSSL caveat).

## FILE: `.../CURLOPT_CA_CACHE_TIMEOUT.md`
- **Purpose:** Set lifetime for cached in-memory CA stores.
- **Key symbols/config:** `CURLOPT_CA_CACHE_TIMEOUT` seconds; `0` disable cache, `-1` forever, default 86400.
- **Dependencies/integration:** Speeds repeated TLS setup from CA file/blob.
- **Risks/study notes:** Too-long cache may delay CA rotation effects.

## FILE: `.../CURLOPT_CERTINFO.md`
- **Purpose:** Enable certificate chain info collection.
- **Key symbols/config:** `CURLOPT_CERTINFO=1`.
- **Dependencies/integration:** Data retrieved later via `CURLINFO_CERTINFO`.
- **Risks/study notes:** Extra processing/data volume; backend-specific detail fidelity.

## FILE: `.../CURLOPT_CHUNK_BGN_FUNCTION.md`
- **Purpose:** Callback before wildcard FTP chunk/file transfer.
- **Key symbols/config:** `CURLOPT_CHUNK_BGN_FUNCTION`, returns `CURL_CHUNK_BGN_FUNC_*`.
- **Dependencies/integration:** Used with `CURLOPT_WILDCARDMATCH`; receives `curl_fileinfo`.
- **Risks/study notes:** Callback decides skip/fail per chunk; must manage file/resource setup carefully.

## FILE: `.../CURLOPT_CHUNK_DATA.md`
- **Purpose:** User pointer for wildcard chunk begin/end callbacks.
- **Key symbols/config:** `CURLOPT_CHUNK_DATA`.
- **Dependencies/integration:** Consumed by `CURLOPT_CHUNK_BGN_FUNCTION` and `_END_FUNCTION`.
- **Risks/study notes:** Lifetime must cover callback execution window.

## FILE: `.../CURLOPT_CHUNK_END_FUNCTION.md`
- **Purpose:** Callback after wildcard FTP chunk transfer/skip completes.
- **Key symbols/config:** returns `CURL_CHUNK_END_FUNC_OK` or `_FAIL`.
- **Dependencies/integration:** Cleanup/completion hook paired with begin callback.
- **Risks/study notes:** Failure return aborts transfer sequence.

## FILE: `.../CURLOPT_CLOSESOCKETDATA.md`
- **Purpose:** User pointer for custom socket-close callback.
- **Key symbols/config:** `CURLOPT_CLOSESOCKETDATA`.
- **Dependencies/integration:** Used by `CURLOPT_CLOSESOCKETFUNCTION`.
- **Risks/study notes:** In multi/share, callback can outlive easy handle; pointer must remain valid accordingly.

## FILE: `.../CURLOPT_CLOSESOCKETFUNCTION.md`
- **Purpose:** Replace default socket close operation.
- **Key symbols/config:** callback `int(void *clientp, curl_socket_t item)`.
- **Dependencies/integration:** Complement to custom open-socket path.
- **Risks/study notes:** Must correctly close OS socket and return status; lifecycle caveat with connection cache.

## FILE: `.../CURLOPT_CONNECTTIMEOUT.md`
- **Purpose:** Max duration for connection phase (seconds).
- **Key symbols/config:** `CURLOPT_CONNECTTIMEOUT`, default 300.
- **Dependencies/integration:** Combined with global `CURLOPT_TIMEOUT`; last-set precedence vs `_MS`.
- **Risks/study notes:** On some builds may involve `SIGALRM` unless `CURLOPT_NOSIGNAL`.

## FILE: `.../CURLOPT_CONNECTTIMEOUT_MS.md`
- **Purpose:** Millisecond connection-phase timeout.
- **Key symbols/config:** `CURLOPT_CONNECTTIMEOUT_MS`, default 300000.
- **Dependencies/integration:** Same semantics as seconds variant; last-set wins.
- **Risks/study notes:** Included within overall transfer timeout budget.

## FILE: `.../CURLOPT_CONNECT_ONLY.md`
- **Purpose:** Stop after connection setup (no data transfer).
- **Key symbols/config:** `CURLOPT_CONNECT_ONLY` values `1` (generic), `2` (WebSocket header-read handoff).
- **Dependencies/integration:** Common with `CURLINFO_ACTIVESOCKET`, `curl_easy_send/recv`.
- **Risks/study notes:** Connect-only connections are non-reusable; multi handle must keep easy attached for send/recv use.

## FILE: `.../CURLOPT_CONNECT_TO.md`
- **Purpose:** Per-request host/port remap for connection establishment.
- **Key symbols/config:** entries `HOST:PORT:CONNECT-TO-HOST:CONNECT-TO-PORT` in `curl_slist`.
- **Dependencies/integration:** Affects network connect target only; not TLS SNI/cert host semantics.
- **Risks/study notes:** Requires list lifetime management; can implicitly force proxy tunnel mode.

## FILE: `.../CURLOPT_CONV_FROM_NETWORK_FUNCTION.md`
- **Purpose:** Custom network->host charset conversion callback.
- **Key symbols/config:** `CURLOPT_CONV_FROM_NETWORK_FUNCTION`, `CURL_VERSION_CONV`.
- **Dependencies/integration:** Non-ASCII platform niche with conversion-enabled builds.
- **Risks/study notes:** Deprecated/unavailable since 7.82.0 in normal builds.

## FILE: `.../CURLOPT_CONV_FROM_UTF8_FUNCTION.md`
- **Purpose:** Custom UTF-8->host conversion callback.
- **Key symbols/config:** `CURLOPT_CONV_FROM_UTF8_FUNCTION`.
- **Dependencies/integration:** Same conversion subsystem as above.
- **Risks/study notes:** Deprecated/unavailable in modern libcurl builds.

## FILE: `.../CURLOPT_CONV_TO_NETWORK_FUNCTION.md`
- **Purpose:** Custom host->network charset conversion callback.
- **Key symbols/config:** `CURLOPT_CONV_TO_NETWORK_FUNCTION`.
- **Dependencies/integration:** Conversion feature for non-ASCII host encodings.
- **Risks/study notes:** Deprecated/unavailable since 7.82.0.

## FILE: `.../CURLOPT_COOKIE.md`
- **Purpose:** Set explicit outbound `Cookie:` header value(s).
- **Key symbols/config:** `CURLOPT_COOKIE` string (`name=value; ...`).
- **Dependencies/integration:** Separate from cookie-engine store (`CURLOPT_COOKIELIST`).
- **Risks/study notes:** Can duplicate/conflict with engine cookies and exceed header limits.

## FILE: `.../CURLOPT_COOKIEFILE.md`
- **Purpose:** Enable cookie engine and import cookies from file(s).
- **Key symbols/config:** `CURLOPT_COOKIEFILE` (`""` enable without load, `"-"` stdin).
- **Dependencies/integration:** Load occurs at transfer start; writing uses `CURLOPT_COOKIEJAR`.
- **Risks/study notes:** Repeated calls append sources; `NULL` disables engine and clears source list.

## FILE: `.../CURLOPT_COOKIEJAR.md`
- **Purpose:** Export in-memory cookies on cleanup.
- **Key symbols/config:** `CURLOPT_COOKIEJAR` filename or `"-"` stdout.
- **Dependencies/integration:** Also enables cookie handling for session.
- **Risks/study notes:** Write failures are not returned as API errors (only debug/verbose warning).

## FILE: `.../CURLOPT_COOKIELIST.md`
- **Purpose:** Add/control cookies directly in internal cookie store.
- **Key symbols/config:** accepts Netscape/Set-Cookie line plus commands `ALL`, `SESS`, `FLUSH`, `RELOAD`.
- **Dependencies/integration:** Complements `CURLINFO_COOKIELIST`, file import/export options.
- **Risks/study notes:** Domainless Set-Cookie imports can become overly broad and hard to override.

## FILE: `.../CURLOPT_COOKIESESSION.md`
- **Purpose:** Start new cookie session and ignore loaded session cookies.
- **Key symbols/config:** `CURLOPT_COOKIESESSION=1`.
- **Dependencies/integration:** Works with `CURLOPT_COOKIEFILE` loading behavior.
- **Risks/study notes:** Only affects session cookies; persistent cookies still loaded.

