# Research: sources/base-system/curl/docs/libcurl/opts/CURLOPT_SUPPRESS_CONNECT_HEADERS.md

Source group: `group-001328-4d0d36dba503`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SUPPRESS_CONNECT_HEADERS.md`
- Purpose: Controls whether proxy `CONNECT` response headers are hidden from header/write callbacks during tunnel setup.
- Key symbols/config: `CURLOPT_SUPPRESS_CONNECT_HEADERS` (`long` on/off), default `0`, added `7.54.0`.
- Dependencies: Meaningful with `CURLOPT_HTTPPROXYTUNNEL`; affects `CURLOPT_HEADERFUNCTION`/`CURLOPT_WRITEFUNCTION`; often paired with `CURLOPT_PROXY`.
- Integration role: Simplifies downstream header parsing by exposing only origin-server headers.
- Risks/study notes: If enabled, proxy handshake headers are unavailable for diagnostics/auditing.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_TCP_FASTOPEN.md`
- Purpose: Enables TCP Fast Open to reduce handshake latency by sending data in SYN path.
- Key symbols/config: `CURLOPT_TCP_FASTOPEN` (`1L/0`), default `0`, added `7.49.0`.
- Dependencies: TCP transport; OS support limited (Linux, macOS 10.11+).
- Integration role: Performance tuning knob for latency-sensitive clients.
- Risks/study notes: Disables TLS session cache behavior per doc; known network compatibility issues.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_TCP_KEEPALIVE.md`
- Purpose: Enables TCP keepalive probes on sockets.
- Key symbols/config: `CURLOPT_TCP_KEEPALIVE` (`1/0`), default `0`; tuning via `CURLOPT_TCP_KEEPIDLE`, `CURLOPT_TCP_KEEPINTVL`, `CURLOPT_TCP_KEEPCNT`.
- Dependencies: OS socket keepalive support.
- Integration role: Improves long-lived connection survivability through NAT/firewall idleness.
- Risks/study notes: Platform support variability; values may silently map to OS limits.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_TCP_KEEPCNT.md`
- Purpose: Sets max keepalive probe attempts before dropping connection.
- Key symbols/config: `CURLOPT_TCP_KEEPCNT` (`long cnt`), default `9`, added `8.9.0`, capped at `INT_MAX`/system max.
- Dependencies: Requires keepalive enabled (`CURLOPT_TCP_KEEPALIVE`); OS support not universal.
- Integration role: Fine-grained failure detection policy for idle links.
- Risks/study notes: On unsupported systems, expected behavior may not apply.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_TCP_KEEPIDLE.md`
- Purpose: Sets idle time before first keepalive probe.
- Key symbols/config: `CURLOPT_TCP_KEEPIDLE` (`long delay` seconds), default `60`, max capped (`2147483648`).
- Dependencies: Works with `CURLOPT_TCP_KEEPALIVE`; OS-dependent support.
- Integration role: Controls aggressiveness of dead-peer detection.
- Risks/study notes: Too-low values can increase keepalive traffic; too-high delays detection.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_TCP_KEEPINTVL.md`
- Purpose: Sets interval between keepalive probes.
- Key symbols/config: `CURLOPT_TCP_KEEPINTVL` (`long interval` seconds), default `60`, capped at `2147483648`.
- Dependencies: Requires keepalive-enabled sockets; OS support varies.
- Integration role: Completes keepalive tuning triplet (`IDLE/INTVL/CNT`).
- Risks/study notes: Interval tuning impacts both network overhead and recovery latency.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_TCP_NODELAY.md`
- Purpose: Controls `TCP_NODELAY` (Nagle on/off) before connection establishment.
- Key symbols/config: `CURLOPT_TCP_NODELAY` (`1=set`, `0=clear`), default `1` since `7.50.2`.
- Dependencies: TCP sockets; no effect after connection established.
- Integration role: Latency vs packet-efficiency tradeoff for small writes.
- Risks/study notes: Disabling Nagle can increase packet count and congestion risk.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_TELNETOPTIONS.md`
- Purpose: Supplies TELNET negotiation options via linked list.
- Key symbols/config: `CURLOPT_TELNETOPTIONS`, `struct curl_slist` entries as `option=value`, default `NULL`.
- Dependencies: TELNET protocol; app must keep list alive until transfer ends.
- Integration role: Protocol-specific session customization (e.g., `TTYPE`, `XDISPLOC`, `NEW_ENV`).
- Risks/study notes: Memory-lifetime ownership is on caller; repeated set overrides previous list.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_TFTP_BLKSIZE.md`
- Purpose: Requests TFTP block size for data transfer.
- Key symbols/config: `CURLOPT_TFTP_BLKSIZE` (`8-65464`, RFC 2348), default `512`.
- Dependencies: Server must acknowledge option; otherwise fallback to `512`.
- Integration role: Throughput/per-packet-overhead tuning for TFTP.
- Risks/study notes: Interop with legacy servers may fail or ignore negotiation.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_TFTP_NO_OPTIONS.md`
- Purpose: Disables all TFTP option negotiation (RFC 2347/2348/2349).
- Key symbols/config: `CURLOPT_TFTP_NO_OPTIONS` (`1/0`), default `0`; when enabled, ignores `CURLOPT_TFTP_BLKSIZE`.
- Dependencies: TFTP protocol behavior with legacy servers.
- Integration role: Compatibility switch for non-compliant TFTP implementations.
- Risks/study notes: Sacrifices advanced tuning/features for interoperability.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_TIMECONDITION.md`
- Purpose: Selects conditional-time semantics for transfers.
- Key symbols/config: `CURLOPT_TIMECONDITION` with `CURL_TIMECOND_IFMODSINCE`/`IFUNMODSINCE`, default `CURL_TIMECOND_NONE`.
- Dependencies: Uses `CURLOPT_TIMEVALUE`; inspect `CURLINFO_CONDITION_UNMET`.
- Integration role: Enables conditional fetch/update workflows (HTTP/FTP/FILE).
- Risks/study notes: If remote mtime unknown, condition may have no effect; enum-type note changed in `8.13.0`.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_TIMEOUT.md`
- Purpose: Hard upper bound (seconds) for total transfer duration.
- Key symbols/config: `CURLOPT_TIMEOUT` (`long seconds`), default `0` (no timeout), last-set wins vs `CURLOPT_TIMEOUT_MS`.
- Dependencies: Includes connect time (`CURLOPT_CONNECTTIMEOUT`); interacts with multi queueing.
- Integration role: Safety guardrail against hung operations.
- Risks/study notes: Hard deadlines can abort valid slow transfers; may involve `SIGALRM` on some Unix builds unless `CURLOPT_NOSIGNAL`.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_TIMEOUT_MS.md`
- Purpose: Millisecond variant of total transfer timeout.
- Key symbols/config: `CURLOPT_TIMEOUT_MS` (`long ms`), default `0`.
- Dependencies: Defers semantics to `CURLOPT_TIMEOUT`; last-set precedence between the two.
- Integration role: Finer-grain timeout control.
- Risks/study notes: Same hard-limit caveats as second-based timeout.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_TIMEVALUE.md`
- Purpose: Sets epoch seconds used by `CURLOPT_TIMECONDITION`.
- Key symbols/config: `CURLOPT_TIMEVALUE` (`long`), default `0`.
- Dependencies: Used with `CURLOPT_TIMECONDITION`; 32-bit `long` year-2038 limit.
- Integration role: Conditional request anchor timestamp.
- Risks/study notes: Prefer `CURLOPT_TIMEVALUE_LARGE` on 32-bit-long platforms for future dates.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_TIMEVALUE_LARGE.md`
- Purpose: 64-bit-capable time value for conditional requests.
- Key symbols/config: `CURLOPT_TIMEVALUE_LARGE` (`curl_off_t`), default `0`, added `7.59.0`.
- Dependencies: Works with `CURLOPT_TIMECONDITION`.
- Integration role: Future-safe alternative to `CURLOPT_TIMEVALUE`.
- Risks/study notes: Use consistently with `curl_off_t` to avoid truncation.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_TLS13_CIPHERS.md`
- Purpose: Specifies allowed TLS 1.3 cipher suites.
- Key symbols/config: `CURLOPT_TLS13_CIPHERS` (colon-separated string), default `NULL` (backend defaults).
- Dependencies: Backend/version gated (OpenSSL, wolfSSL, mbedTLS, Rustls; LibreSSL noted in history).
- Integration role: Security/compliance policy enforcement for TLS handshake.
- Risks/study notes: Invalid list syntax or unsupported suites can break connections; backend compatibility matrix matters.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_TLSAUTH_PASSWORD.md`
- Purpose: Provides TLS-SRP password credential.
- Key symbols/config: `CURLOPT_TLSAUTH_PASSWORD` string, default `NULL`.
- Dependencies: Requires `CURLOPT_TLSAUTH_TYPE` + `CURLOPT_TLSAUTH_USERNAME`; TLS backend OpenSSL/GnuTLS.
- Integration role: Part of SRP mutual-auth setup.
- Risks/study notes: TLS-SRP does not work with TLS 1.3; sensitive secret handling required.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_TLSAUTH_TYPE.md`
- Purpose: Selects TLS auth method (currently SRP).
- Key symbols/config: `CURLOPT_TLSAUTH_TYPE` string (`"SRP"`), default blank.
- Dependencies: Requires paired username/password options for SRP.
- Integration role: Activates alternative TLS authentication path.
- Risks/study notes: SRP incompatibility with TLS 1.3 limits modern applicability.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_TLSAUTH_USERNAME.md`
- Purpose: Provides TLS-SRP username credential.
- Key symbols/config: `CURLOPT_TLSAUTH_USERNAME` string, default `NULL`.
- Dependencies: Requires `CURLOPT_TLSAUTH_TYPE` and `CURLOPT_TLSAUTH_PASSWORD`.
- Integration role: Completes SRP credential tuple.
- Risks/study notes: Same TLS 1.3 incompatibility and secret-management concerns as SRP password.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_TRAILERDATA.md`
- Purpose: Sets user pointer passed to HTTP trailer callback.
- Key symbols/config: `CURLOPT_TRAILERDATA` (`void *`), default `NULL`.
- Dependencies: Used by `CURLOPT_TRAILERFUNCTION`.
- Integration role: Callback context injection for dynamic trailer creation.
- Risks/study notes: Caller-managed pointer lifetime must outlive callback use.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_TRAILERFUNCTION.md`
- Purpose: Callback hook to supply chunked-transfer trailing headers.
- Key symbols/config: `CURLOPT_TRAILERFUNCTION`, returns `CURL_TRAILERFUNC_OK` or `CURL_TRAILERFUNC_ABORT`.
- Dependencies: `CURLOPT_TRAILERDATA` for userdata; relies on `curl_slist` semantics.
- Integration role: Late-bound metadata/signature emission at request end.
- Risks/study notes: Header formatting errors are ignored with info message; abort path terminates request.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_TRANSFERTEXT.md`
- Purpose: Requests FTP ASCII mode instead of binary.
- Key symbols/config: `CURLOPT_TRANSFERTEXT` (`1/0`), default `0`.
- Dependencies: Primarily FTP behavior; related `CURLOPT_CRLF`.
- Integration role: Legacy text-transfer compatibility across newline conventions.
- Risks/study notes: libcurl does not perform full ASCII conversion; only switches FTP mode.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_TRANSFER_ENCODING.md`
- Purpose: Asks server for compressed HTTP `Transfer-Encoding`.
- Key symbols/config: `CURLOPT_TRANSFER_ENCODING` (`1/0`), default `0`.
- Dependencies: HTTP transfer-decoding behavior; compare `CURLOPT_ACCEPT_ENCODING`.
- Integration role: Potential wire-efficiency optimization with automatic decode on receive.
- Risks/study notes: Historically less supported than content encoding; behavior server-dependent.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_UNIX_SOCKET_PATH.md`
- Purpose: Routes connection via Unix domain socket instead of TCP.
- Key symbols/config: `CURLOPT_UNIX_SOCKET_PATH` string path, default `NULL`; path length limits (~107 on Linux/Cygwin/Solaris noted).
- Dependencies: Disables practical effect of proxy/TCP options for that transfer.
- Integration role: Local IPC transport for services exposing HTTP-like APIs over UDS.
- Risks/study notes: Socket path length constraints; ensure directory FD workaround lifetime if using `/proc/self/fd/...` pattern.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_UNRESTRICTED_AUTH.md`
- Purpose: Allows forwarding auth/cookie headers across redirect host changes.
- Key symbols/config: `CURLOPT_UNRESTRICTED_AUTH` (`1/0`), default `0`; meaningful with `CURLOPT_FOLLOWLOCATION`.
- Dependencies: Redirect behavior and credential-bearing headers.
- Integration role: Supports flows where redirected hosts legitimately need same credentials.
- Risks/study notes: High leakage risk; can expose secrets to attacker-controlled redirect chains.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_UPKEEP_INTERVAL_MS.md`
- Purpose: Sets threshold for connection upkeep pings.
- Key symbols/config: `CURLOPT_UPKEEP_INTERVAL_MS` (`long ms`), default `CURL_UPKEEP_INTERVAL_DEFAULT` (`60000`).
- Dependencies: Requires explicit `curl_easy_upkeep()` calls; currently HTTP/2 PING support.
- Integration role: Keeps idle long-lived connections active through firewalls/NATs.
- Risks/study notes: Too-frequent upkeep adds traffic; no effect unless upkeep API is called.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_UPLOAD.md`
- Purpose: Enables upload mode for transfer.
- Key symbols/config: `CURLOPT_UPLOAD` (`1/0`), default `0`; often with `CURLOPT_READFUNCTION`, `CURLOPT_READDATA`, `CURLOPT_INFILESIZE(_LARGE)`.
- Dependencies: Protocol-specific semantics (HTTP PUT by default when HTTP).
- Integration role: Core switch for producer-side data transfer pipelines.
- Risks/study notes: HTTP/1.1 may use `Expect: 100-continue` and chunked mode; size knowledge affects behavior.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_UPLOAD_BUFFERSIZE.md`
- Purpose: Requests custom upload buffer size.
- Key symbols/config: `CURLOPT_UPLOAD_BUFFERSIZE` (`16KB..2MB`), default `65536`.
- Dependencies: Upload paths only; interacts with protocol/stack performance characteristics.
- Integration role: Throughput tuning lever for high-bandwidth uploads.
- Risks/study notes: Request is not guaranteed; do not change during active transfer.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_UPLOAD_FLAGS.md`
- Purpose: Sets IMAP message flags applied on upload.
- Key symbols/config: `CURLOPT_UPLOAD_FLAGS` bitmask (`CURLULFLAG_*` like `SEEN`, `FLAGGED`, etc.), default `SEEN`.
- Dependencies: IMAP/IMAPS upload flow; requires `CURLOPT_UPLOAD`.
- Integration role: Controls server-side mailbox state metadata at append time.
- Risks/study notes: Flag defaults may be surprising (`SEEN` set unless overridden).

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_URL.md`
- Purpose: Primary transfer target definition.
- Key symbols/config: `CURLOPT_URL` string, default `NULL`; ignored if `CURLOPT_CURLU` set.
- Dependencies: Protocol support, parsing done at perform-time, optional protocol restrictions (`CURLOPT_PROTOCOLS_STR`, `CURLOPT_REDIR_PROTOCOLS_STR`).
- Integration role: Root input driving resolver, protocol stack, auth, redirects.
- Risks/study notes: Untrusted URLs create SSRF/protocol abuse/redirect risks; no early syntax validation at `setopt`.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_USERAGENT.md`
- Purpose: Sets HTTP `User-Agent` request header.
- Key symbols/config: `CURLOPT_USERAGENT` string, default `NULL`.
- Dependencies: HTTP request header layer; can alternatively use custom headers.
- Integration role: Client identification and server feature gating/analytics compatibility.
- Risks/study notes: UA spoofing can alter server behavior; avoid leaking sensitive product fingerprints unintentionally.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_USERNAME.md`
- Purpose: Sets username for protocol authentication.
- Key symbols/config: `CURLOPT_USERNAME` string, default blank.
- Dependencies: Pair with `CURLOPT_PASSWORD`/`CURLOPT_LOGIN_OPTIONS`; avoid mixing with legacy `CURLOPT_USERPWD`.
- Integration role: Modern auth credential field across protocols.
- Risks/study notes: Domain formatting matters for Kerberos/NTLM scenarios (UPN/down-level forms).

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_USERPWD.md`
- Purpose: Legacy combined `username:password` credential setter.
- Key symbols/config: `CURLOPT_USERPWD` string, default `NULL`.
- Dependencies: Redirect/auth behavior, `CURLOPT_UNRESTRICTED_AUTH`, `CURLOPT_HTTPAUTH`.
- Integration role: Compact credential input for broad protocol support.
- Risks/study notes: Cannot represent usernames containing `:`; easier to leak secrets; prefer split username/password options.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_USE_SSL.md`
- Purpose: Chooses TLS upgrade strictness for STARTTLS-capable protocols.
- Key symbols/config: `CURLOPT_USE_SSL` with `CURLUSESSL_NONE/TRY/CONTROL/ALL`, default `NONE`.
- Dependencies: FTP/SMTP/POP3/IMAP (and LDAP support note in history).
- Integration role: Security policy control from opportunistic to mandatory encryption.
- Risks/study notes: `TRY` and `CONTROL` are explicitly less secure; enum-type casting changed in `8.13.0`.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_VERBOSE.md`
- Purpose: Enables verbose diagnostics on transfer operations.
- Key symbols/config: `CURLOPT_VERBOSE` (`1/0`), default `0`; output via `stderr` or `CURLOPT_STDERR`.
- Dependencies: Optional deeper tracing via `CURLOPT_DEBUGFUNCTION`.
- Integration role: Operational troubleshooting and protocol debugging.
- Risks/study notes: May expose sensitive headers/body content in logs.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_WILDCARDMATCH.md`
- Purpose: Enables FTP wildcard/pattern-based multi-file transfers.
- Key symbols/config: `CURLOPT_WILDCARDMATCH` (`1/0`), pattern syntax (`*`, `?`, bracket expressions), optional custom matcher via `CURLOPT_FNMATCH_FUNCTION`.
- Dependencies: FTP path handling and chunk callbacks (`CURLOPT_CHUNK_BGN_FUNCTION`, `CURLOPT_CHUNK_END_FUNCTION`).
- Integration role: Batch file retrieval with per-file lifecycle hooks.
- Risks/study notes: Pattern complexity/semantics can cause overmatching or missed files.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_WRITEDATA.md`
- Purpose: Supplies userdata pointer for write callback (or `FILE*` for default writer).
- Key symbols/config: `CURLOPT_WRITEDATA` (`void *`), default `stdout`.
- Dependencies: `CURLOPT_WRITEFUNCTION`; default handler uses `fwrite`.
- Integration role: Bridges received data stream to app-owned sink/context.
- Risks/study notes: Windows DLL note: custom write callback recommended to avoid crashes when setting custom stream pointer.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_WRITEFUNCTION.md`
- Purpose: Registers callback to consume received response data.
- Key symbols/config: `CURLOPT_WRITEFUNCTION` callback returns bytes consumed or control codes (`CURL_WRITEFUNC_ERROR`, `CURL_WRITEFUNC_PAUSE`).
- Dependencies: `CURLOPT_WRITEDATA`; impacted by header-routing options.
- Integration role: Central data-ingest hook for streaming, buffering, parsing.
- Risks/study notes: Wrong return sizes abort transfer with `CURLE_WRITE_ERROR`; data not null-terminated.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_WS_OPTIONS.md`
- Purpose: Configures WebSocket-specific behavior bits.
- Key symbols/config: `CURLOPT_WS_OPTIONS` bitmask (`CURLWS_RAW_MODE`, `CURLWS_NOAUTOPONG`), default `0`.
- Dependencies: WebSocket mode, optionally `CURLOPT_CONNECT_ONLY=2` for manual `curl_ws_send/recv`.
- Integration role: Lets application choose between libcurl-managed vs app-managed frame handling.
- Risks/study notes: Raw/no-autopong modes shift protocol correctness burden to application.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_XFERINFODATA.md`
- Purpose: Stores userdata passed to progress callback.
- Key symbols/config: `CURLOPT_XFERINFODATA` pointer, default `NULL`; alias of `CURLOPT_PROGRESSDATA`.
- Dependencies: Used with `CURLOPT_XFERINFOFUNCTION`.
- Integration role: Context plumbing for transfer telemetry/control logic.
- Risks/study notes: Ensure pointer lifetime through transfer.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_XFERINFOFUNCTION.md`
- Purpose: Custom progress callback for transfer metrics and abort decisions.
- Key symbols/config: `CURLOPT_XFERINFOFUNCTION` callback; must set `CURLOPT_NOPROGRESS=0`; return `1` aborts (`CURLE_ABORTED_BY_CALLBACK`).
- Dependencies: `CURLOPT_XFERINFODATA`, multi interface scheduling behavior.
- Integration role: Observability, UX progress updates, custom cancellation/timeouts.
- Risks/study notes: Callback cadence may be low during idle periods; unknown totals may remain zero early.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLOPT_XOAUTH2_BEARER.md`
- Purpose: Supplies OAuth2 bearer token for supported protocols.
- Key symbols/config: `CURLOPT_XOAUTH2_BEARER` token string, default `NULL`.
- Dependencies: For IMAP/LDAP/POP3/SMTP also set `CURLOPT_USERNAME`; protocol support includes HTTP.
- Integration role: Modern token-based auth without embedding password.
- Risks/study notes: Token secrecy and refresh lifecycle are external responsibilities.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLSHOPT_LOCKFUNC.md`
- Purpose: Registers share-object lock callback for thread-safe shared data access.
- Key symbols/config: `CURLSHOPT_LOCKFUNC` callback signature includes `curl_lock_data` and `curl_lock_access`.
- Dependencies: Paired with `CURLSHOPT_UNLOCKFUNC`; optional `CURLSHOPT_USERDATA`.
- Integration role: Required synchronization hook when sharing caches across threads.
- Risks/study notes: Incorrect lock partitioning by `data` type can cause races/deadlocks.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLSHOPT_SHARE.md`
- Purpose: Adds selected data types to a share handle.
- Key symbols/config: `CURLSHOPT_SHARE` with `CURL_LOCK_DATA_*` (COOKIE, DNS, SSL_SESSION, CONNECT, PSL, HSTS).
- Dependencies: Threaded use needs lock/unlock callbacks; overlaps with default sharing inside a single multi handle.
- Integration role: Cross-easy-handle cache reuse for performance/state continuity.
- Risks/study notes: Some shared types are explicitly unsupported for concurrent threaded sharing (cookies/connect/HSTS).

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLSHOPT_UNLOCKFUNC.md`
- Purpose: Registers share-object unlock callback.
- Key symbols/config: `CURLSHOPT_UNLOCKFUNC` callback receives `handle`, `data`, `clientp`.
- Dependencies: Complement to `CURLSHOPT_LOCKFUNC`; `CURLSHOPT_USERDATA` pointer passthrough.
- Integration role: Completes custom mutex lifecycle for shared-state safety.
- Risks/study notes: Must mirror lock strategy exactly to avoid lock leaks.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLSHOPT_UNSHARE.md`
- Purpose: Removes previously shared data types from share handle.
- Key symbols/config: `CURLSHOPT_UNSHARE` with same `CURL_LOCK_DATA_*` domain.
- Dependencies: Inverse of `CURLSHOPT_SHARE`.
- Integration role: Runtime control over cache/state sharing scope.
- Risks/study notes: Transition timing matters; removing while assumptions persist can reduce reuse or alter behavior.

## FILE: `sources/base-system/curl/docs/libcurl/opts/CURLSHOPT_USERDATA.md`
- Purpose: Sets opaque pointer passed to share lock/unlock callbacks.
- Key symbols/config: `CURLSHOPT_USERDATA` (`void *clientp`).
- Dependencies: Consumed by `CURLSHOPT_LOCKFUNC`/`CURLSHOPT_UNLOCKFUNC`.
- Integration role: Callback context for mutex tables, metrics, or app state.
- Risks/study notes: Caller retains ownership/lifetime responsibilities.

## FILE: `sources/base-system/curl/docs/libcurl/opts/Makefile.am`
- Purpose: Automake build rules to render/manipulate libcurl option docs.
- Key symbols/config: `BUILD_DOCS` guard, includes `Makefile.inc`, derives `CURLPAGES=$(man_MANS:.3=.md)`, suffix rule `.md.3` using `scripts/cd2nroff`.
- Dependencies: `Makefile.inc` inventory, top-level script `scripts/cd2nroff`, automake variables.
- Integration role: Converts Markdown option docs into section-3 manpages and handles dist/clean integration.
- Risks/study notes: If `BUILD_DOCS` off, generation path disabled; `CLEANFILES = $(man_MANS)` relies on list accuracy.

## FILE: `sources/base-system/curl/docs/libcurl/opts/Makefile.inc`
- Purpose: Canonical manifest of generated/man-distributed libcurl option/info pages.
- Key symbols/config: Massive `man_MANS` variable listing `.3` targets across `CURLINFO_*`, `CURLOPT_*`, `CURLSHOPT_*`, `CURLMOPT_*`.
- Dependencies: Shared by both `Makefile.am` and `CMakeLists.txt` (per header comment).
- Integration role: Single source of truth for doc build/distribution coverage.
- Risks/study notes: Any missing/extra entry directly affects generated docs completeness; cross-build-system synchronization depends on this file staying authoritative.

