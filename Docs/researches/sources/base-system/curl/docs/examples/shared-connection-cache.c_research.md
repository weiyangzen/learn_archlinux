# Research: sources/base-system/curl/docs/examples/shared-connection-cache.c

Source group: `group-001319-d6081e5e5c3e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/curl/docs/examples/imap-delete.c`
- **Purpose:** Demonstrates deleting an IMAP mailbox folder.
- **Key symbols/config:** `CURLOPT_USERNAME`, `CURLOPT_PASSWORD`, `CURLOPT_URL` (`imap://...`), `CURLOPT_CUSTOMREQUEST` = `DELETE FOLDER`.
- **Dependencies/integration:** Minimal libcurl easy interface example for IMAP admin command flow.
- **Risks/study notes:** Destructive operation; placeholder folder name; no capability checks or server response parsing.

### `sources/base-system/curl/docs/examples/imap-examine.c`
- **Purpose:** Shows IMAP folder metadata query via `EXAMINE`.
- **Key symbols/config:** `CURLOPT_CUSTOMREQUEST` = `EXAMINE OUTBOX`; base IMAP URL and credentials.
- **Dependencies/integration:** Easy-handle IMAP command pattern reusable for other mailbox commands.
- **Risks/study notes:** Uses hardcoded mailbox; does not parse returned status/flags.

### `sources/base-system/curl/docs/examples/imap-fetch.c`
- **Purpose:** Fetches one IMAP message by UID.
- **Key symbols/config:** URL `imap://.../INBOX/;UID=1`; `curl_easy_perform`.
- **Dependencies/integration:** Baseline IMAP retrieval example.
- **Risks/study notes:** UID and mailbox are static; no output callback means body goes to stdout by default.

### `sources/base-system/curl/docs/examples/imap-list.c`
- **Purpose:** Lists IMAP folders.
- **Key symbols/config:** `CURLOPT_URL` root mailbox URL (optionally folder path).
- **Dependencies/integration:** Shows default LIST behavior without custom commands.
- **Risks/study notes:** No pagination/filtering; assumes server supports listing at requested path.

### `sources/base-system/curl/docs/examples/imap-lsub.c`
- **Purpose:** Lists subscribed IMAP folders.
- **Key symbols/config:** `CURLOPT_CUSTOMREQUEST` = `LSUB "" *`.
- **Dependencies/integration:** IMAP custom request usage, similar structure to LIST example.
- **Risks/study notes:** Quoting/wildcard syntax is protocol-sensitive; no response interpretation.

### `sources/base-system/curl/docs/examples/imap-multi.c`
- **Purpose:** Fetches IMAP mail using libcurl multi API.
- **Key symbols/config:** `curl_multi_init`, `curl_multi_add_handle`, `curl_multi_perform`, `curl_multi_poll`.
- **Dependencies/integration:** Bridges simple IMAP fetch to non-blocking/event-loop style.
- **Risks/study notes:** `result` variable is unused for final status; no `curl_multi_info_read` result handling.

### `sources/base-system/curl/docs/examples/imap-noop.c`
- **Purpose:** Sends IMAP `NOOP`.
- **Key symbols/config:** `CURLOPT_CUSTOMREQUEST` = `NOOP`.
- **Dependencies/integration:** Health-check/keepalive style command over IMAP.
- **Risks/study notes:** Only checks libcurl transport result, not semantic NOOP outcome details.

### `sources/base-system/curl/docs/examples/imap-search.c`
- **Purpose:** Searches IMAP mailbox (example: `NEW`).
- **Key symbols/config:** URL selects folder (`.../INBOX`); `CURLOPT_CUSTOMREQUEST` = `SEARCH NEW`.
- **Dependencies/integration:** Demonstrates custom IMAP query criteria path.
- **Risks/study notes:** Criteria string is raw protocol text; callers must ensure valid RFC3501 syntax.

### `sources/base-system/curl/docs/examples/imap-ssl.c`
- **Purpose:** IMAP retrieval over implicit TLS (`imaps://`).
- **Key symbols/config:** `CURLOPT_URL` with `imaps://`; optional `CURLOPT_SSL_VERIFYPEER/VERIFYHOST` disables; `CURLOPT_VERBOSE`.
- **Dependencies/integration:** Security-focused variant of `imap-fetch.c`.
- **Risks/study notes:** Compile-time skip-verification macros are insecure; should prefer CA trust config.

### `sources/base-system/curl/docs/examples/imap-store.c`
- **Purpose:** Modifies IMAP message flags, then expunges.
- **Key symbols/config:** `CUSTOMREQUEST` first `STORE 1 +Flags \Deleted`, then `EXPUNGE`.
- **Dependencies/integration:** Shows multi-command session reuse on one easy handle.
- **Risks/study notes:** Destructive and sequence-number based; race-prone if mailbox changes between commands.

### `sources/base-system/curl/docs/examples/imap-tls.c`
- **Purpose:** IMAP with STARTTLS upgrade.
- **Key symbols/config:** `CURLOPT_USE_SSL = CURLUSESSL_ALL`, `CURLOPT_CAINFO`, verbose tracing.
- **Dependencies/integration:** Explicit-TLS counterpart to implicit `imaps://`.
- **Risks/study notes:** Placeholder CA path; comments correctly warn against `CURLUSESSL_TRY` downgrade risk.

### `sources/base-system/curl/docs/examples/interface.c`
- **Purpose:** Binds outgoing connection to local interface/IP.
- **Key symbols/config:** `CURLOPT_INTERFACE` (e.g., `enp3s0`), HTTPS URL.
- **Dependencies/integration:** Useful for multi-homed routing/testing scenarios.
- **Risks/study notes:** Interface name is host-specific; fails if not present/reachable.

### `sources/base-system/curl/docs/examples/ipv6.c`
- **Purpose:** Forces IPv6 resolution/connect path.
- **Key symbols/config:** `CURLOPT_IPRESOLVE = CURL_IPRESOLVE_V6`.
- **Dependencies/integration:** Network-stack selection sample.
- **Risks/study notes:** Hard-fails if target or host lacks IPv6 connectivity.

### `sources/base-system/curl/docs/examples/keepalive.c`
- **Purpose:** Enables and tunes TCP keepalive probes.
- **Key symbols/config:** `CURLOPT_TCP_KEEPALIVE`, `CURLOPT_TCP_KEEPIDLE`, `CURLOPT_TCP_KEEPINTVL`, `CURLOPT_TCP_KEEPCNT`.
- **Dependencies/integration:** Socket-liveness tuning for long-lived connections.
- **Risks/study notes:** Behavior varies by OS/kernel; values may be clamped/ignored.

### `sources/base-system/curl/docs/examples/localport.c`
- **Purpose:** Constrains client-side source port range.
- **Key symbols/config:** `CURLOPT_LOCALPORT`, `CURLOPT_LOCALPORTRANGE`.
- **Dependencies/integration:** Useful for firewall/NAT or deterministic network tests.
- **Risks/study notes:** Port range may be occupied; low range size increases failure probability.

### `sources/base-system/curl/docs/examples/log_failed_transfers.c`
- **Purpose:** Captures verbose logs in memory and writes log files only on failed transfers.
- **Key symbols/config:** custom memory buffer (`struct mem`), `CURLOPT_DEBUGFUNCTION`, `CURLOPT_FAILONERROR`, `CURLOPT_ERRORBUFFER`, per-transfer body/log files.
- **Dependencies/integration:** Advanced diagnostic pattern with selective persistence.
- **Risks/study notes:** Complex manual memory management; single shared `errbuf` reused per loop; deletes body file on failure.

### `sources/base-system/curl/docs/examples/maxconnects.c`
- **Purpose:** Limits persistent connection cache size.
- **Key symbols/config:** `CURLOPT_MAXCONNECTS = 1`, URL loop, `CURLOPT_VERBOSE`.
- **Dependencies/integration:** Demonstrates connection reuse/eviction behavior.
- **Risks/study notes:** One URL intentionally invalid (`https://www.example/`), so failures are expected.

### `sources/base-system/curl/docs/examples/multi-app.c`
- **Purpose:** Two parallel transfers (HTTP download + FTP upload) via multi API.
- **Key symbols/config:** handle index constants, `curl_multi_*`, completion via `curl_multi_info_read`.
- **Dependencies/integration:** Canonical multi-handle orchestration sample.
- **Risks/study notes:** FTP upload lacks read callback/data source, so not production-complete.

### `sources/base-system/curl/docs/examples/multi-debugcallback.c`
- **Purpose:** Uses debug callback with multi interface and dumps protocol traffic.
- **Key symbols/config:** `CURLOPT_DEBUGFUNCTION` (`my_trace`), custom `dump()` formatter, verbose mode.
- **Dependencies/integration:** Diagnostic instrumentation for multi transfers.
- **Risks/study notes:** Logs headers/data to stderr, potentially exposing sensitive content.

### `sources/base-system/curl/docs/examples/multi-double.c`
- **Purpose:** Runs two HTTP transfers concurrently.
- **Key symbols/config:** two easy handles, one multi handle, poll loop, completion messages.
- **Dependencies/integration:** Minimal parallel-download template.
- **Risks/study notes:** One target is `http://localhost/`; behavior depends on local server availability.

### `sources/base-system/curl/docs/examples/multi-event.c`
- **Purpose:** Integrates libcurl multi_socket API with libevent.
- **Key symbols/config:** `CURLMOPT_SOCKETFUNCTION`, `CURLMOPT_TIMERFUNCTION`, event context allocation/assignment, `curl_multi_socket_action`.
- **Dependencies/integration:** Event-driven high-concurrency architecture example.
- **Risks/study notes:** Manual lifecycle for FILE* and event contexts; correctness depends on callback ordering and cleanup discipline.

### `sources/base-system/curl/docs/examples/multi-formadd.c`
- **Purpose:** Non-blocking multipart POST with deprecated form API.
- **Key symbols/config:** `curl_formadd`, `CURLOPT_HTTPPOST`, multi loop, custom `Expect:` suppression.
- **Dependencies/integration:** Legacy multipart path; references `multi-post.c` as modern replacement.
- **Risks/study notes:** Deprecated API; should migrate to MIME API for new code.

### `sources/base-system/curl/docs/examples/multi-legacy.c`
- **Purpose:** Multi interface without `curl_multi_poll/wait` (uses `select`/`fdset`).
- **Key symbols/config:** `curl_multi_fdset`, `curl_multi_timeout`, manual `select` loop.
- **Dependencies/integration:** Backward-compatible event loop style.
- **Risks/study notes:** More platform complexity and edge cases (`maxfd == -1`) than modern poll API.

### `sources/base-system/curl/docs/examples/multi-post.c`
- **Purpose:** Non-blocking multipart POST using MIME API.
- **Key symbols/config:** `curl_mime_*`, `CURLOPT_MIMEPOST`, multi polling loop.
- **Dependencies/integration:** Modern replacement for `multi-formadd.c`.
- **Risks/study notes:** Uses source file itself as upload payload; no response parsing/retry logic.

### `sources/base-system/curl/docs/examples/multi-single.c`
- **Purpose:** Single transfer driven through multi API.
- **Key symbols/config:** one easy in multi, `curl_multi_perform` + `curl_multi_poll`.
- **Dependencies/integration:** Simplest multi control-flow reference.
- **Risks/study notes:** No transfer result extraction via `curl_multi_info_read`.

### `sources/base-system/curl/docs/examples/multi-uv.c`
- **Purpose:** Integrates multi_socket API with libuv.
- **Key symbols/config:** `uv_poll_t` per socket, timer callback for timeouts, `CURLMOPT_SOCKETDATA/TIMERDATA`.
- **Dependencies/integration:** Event-loop integration template for libuv-based apps.
- **Risks/study notes:** Requires external `libuv`; careful ownership of poll handles/context is critical.

### `sources/base-system/curl/docs/examples/netrc.c`
- **Purpose:** Uses `.netrc` credentials for auth.
- **Key symbols/config:** `CURLOPT_NETRC = CURL_NETRC_OPTIONAL`, `CURLOPT_NETRC_FILE`.
- **Dependencies/integration:** Credential externalization pattern.
- **Risks/study notes:** Hardcoded secrets path; file permissions and secure storage are essential.

### `sources/base-system/curl/docs/examples/parseurl.c`
- **Purpose:** Basic CURLU parse/extract/update operations.
- **Key symbols/config:** `curl_url_set/get`, `CURLUPART_URL/HOST/PATH`, relative URL resolution.
- **Dependencies/integration:** URL manipulation utility flow independent of transfer.
- **Risks/study notes:** Requires libcurl >= 7.62.0; minimal error branching.

### `sources/base-system/curl/docs/examples/persistent.c`
- **Purpose:** Demonstrates connection reuse by reusing one easy handle.
- **Key symbols/config:** repeated `CURLOPT_URL` changes + `curl_easy_perform`.
- **Dependencies/integration:** HTTP persistent connection behavior demonstration.
- **Risks/study notes:** Reuse not guaranteed (server/protocol may close); this is observational, not enforced.

### `sources/base-system/curl/docs/examples/pop3-authzid.c`
- **Purpose:** POP3 retrieval from shared mailbox using SASL authzid.
- **Key symbols/config:** `CURLOPT_SASL_AUTHZID`, `CURLOPT_LOGIN_OPTIONS = AUTH=PLAIN`, message URL.
- **Dependencies/integration:** Auth delegation/acting-as pattern.
- **Risks/study notes:** Requires server support and correct auth mechanism; sensitive credentials hardcoded.

### `sources/base-system/curl/docs/examples/pop3-dele.c`
- **Purpose:** Deletes a POP3 message.
- **Key symbols/config:** URL with message id, `CUSTOMREQUEST = DELE`, `CURLOPT_NOBODY`.
- **Dependencies/integration:** POP3 command-mode request.
- **Risks/study notes:** Destructive; POP3 deletion semantics are session-dependent on some servers.

### `sources/base-system/curl/docs/examples/pop3-list.c`
- **Purpose:** Lists mailbox message entries with POP3.
- **Key symbols/config:** `pop3://...` base URL; default LIST behavior.
- **Dependencies/integration:** POP3 mailbox enumeration baseline.
- **Risks/study notes:** No filtering/paging; server-specific output formatting.

### `sources/base-system/curl/docs/examples/pop3-multi.c`
- **Purpose:** POP3 retrieval via multi API.
- **Key symbols/config:** easy + multi handles, polling loop.
- **Dependencies/integration:** Non-blocking POP3 equivalent of `pop3-retr.c`.
- **Risks/study notes:** Final transfer status not inspected through message queue.

### `sources/base-system/curl/docs/examples/pop3-noop.c`
- **Purpose:** Sends POP3 `NOOP`.
- **Key symbols/config:** `CUSTOMREQUEST = NOOP`, `NOBODY = 1`.
- **Dependencies/integration:** Session keepalive/check operation.
- **Risks/study notes:** Only transport-level error handling.

### `sources/base-system/curl/docs/examples/pop3-retr.c`
- **Purpose:** Retrieves one POP3 message.
- **Key symbols/config:** URL `pop3://.../1`, credentials, `curl_easy_perform`.
- **Dependencies/integration:** Core POP3 receive sample.
- **Risks/study notes:** Static message index; output goes to default write sink unless overridden.

### `sources/base-system/curl/docs/examples/pop3-ssl.c`
- **Purpose:** POP3 over implicit TLS (`pop3s://`).
- **Key symbols/config:** optional peer/host verification bypass macros, verbose mode.
- **Dependencies/integration:** Secure variant of POP3 retrieval.
- **Risks/study notes:** Verification bypass options are insecure; should configure CA trust instead.

### `sources/base-system/curl/docs/examples/pop3-stat.c`
- **Purpose:** Requests POP3 mailbox statistics via `STAT`.
- **Key symbols/config:** `CUSTOMREQUEST = STAT`, `NOBODY = 1`.
- **Dependencies/integration:** Command-mode POP3 metadata query.
- **Risks/study notes:** Comment notes data in response while using `NOBODY`; behavior depends on protocol handling.

### `sources/base-system/curl/docs/examples/pop3-tls.c`
- **Purpose:** POP3 with explicit TLS upgrade (`STLS`).
- **Key symbols/config:** `CURLOPT_USE_SSL = CURLUSESSL_ALL`, `CURLOPT_CAINFO`, verbose.
- **Dependencies/integration:** Explicit TLS counterpart to `pop3s://`.
- **Risks/study notes:** Placeholder cert path; downgrade risk if using weaker SSL modes.

### `sources/base-system/curl/docs/examples/pop3-top.c`
- **Purpose:** Retrieves headers only (`TOP 1 0`) for a POP3 message.
- **Key symbols/config:** `CUSTOMREQUEST = TOP 1 0`.
- **Dependencies/integration:** Efficient preview/header-only workflow.
- **Risks/study notes:** Not all servers implement `TOP`.

### `sources/base-system/curl/docs/examples/pop3-uidl.c`
- **Purpose:** Lists POP3 message unique IDs.
- **Key symbols/config:** `CUSTOMREQUEST = UIDL`.
- **Dependencies/integration:** Supports client-side dedupe/sync logic.
- **Risks/study notes:** Output parsing is left to caller.

### `sources/base-system/curl/docs/examples/post-callback.c`
- **Purpose:** HTTP POST with streaming request body through read callback.
- **Key symbols/config:** `CURLOPT_READFUNCTION`, `CURLOPT_READDATA`, optional chunked transfer header, optional `Expect:` suppression.
- **Dependencies/integration:** Upload-stream pattern for dynamic/large request bodies.
- **Risks/study notes:** Header list memory cleanup is only noted in comments; sample compiles with macros controlling behavior.

### `sources/base-system/curl/docs/examples/postinmemory.c`
- **Purpose:** POST data from memory and collect response in memory.
- **Key symbols/config:** `write_cb` realloc growth strategy, `CURLOPT_POSTFIELDS`, `CURLOPT_WRITEDATA`.
- **Dependencies/integration:** In-memory request/response pattern.
- **Risks/study notes:** Unbounded response buffering may exhaust memory on large responses.

### `sources/base-system/curl/docs/examples/postit2-formadd.c`
- **Purpose:** Multipart form upload with file + fields using deprecated form API.
- **Key symbols/config:** `curl_formadd`, optional `Expect:` disable via CLI arg, `CURLOPT_HTTPPOST`.
- **Dependencies/integration:** Legacy multipart sample; paired with MIME-based `postit2.c`.
- **Risks/study notes:** Deprecated API; static file path assumptions.

### `sources/base-system/curl/docs/examples/postit2.c`
- **Purpose:** Multipart form upload (modern MIME API).
- **Key symbols/config:** `curl_mime_init/addpart/name/filedata/data`, optional `Expect:` suppression.
- **Dependencies/integration:** Preferred current multipart upload reference.
- **Risks/study notes:** Uses local source file as attachment; no server response validation logic.

### `sources/base-system/curl/docs/examples/progressfunc.c`
- **Purpose:** Demonstrates transfer progress callback and cancel behavior.
- **Key symbols/config:** `CURLOPT_XFERINFOFUNCTION`, `CURLOPT_XFERINFODATA`, `CURLOPT_NOPROGRESS=0`, `CURLINFO_TOTAL_TIME_T`.
- **Dependencies/integration:** Progress reporting + policy-triggered abort (`return 1`).
- **Risks/study notes:** Hard stop threshold (`6000` bytes) is demo-only and causes intentional cancellation.

### `sources/base-system/curl/docs/examples/protofeats.c`
- **Purpose:** Prints supported protocols and feature names at runtime.
- **Key symbols/config:** `curl_version_info(CURLVERSION_NOW)`, iterates `protocols` and `feature_names`.
- **Dependencies/integration:** Runtime capability introspection utility.
- **Risks/study notes:** Requires libcurl >= 7.87.0.

### `sources/base-system/curl/docs/examples/range.c`
- **Purpose:** Fetches byte range from HTTP resource.
- **Key symbols/config:** `CURLOPT_RANGE = "200-999"`.
- **Dependencies/integration:** Partial download/resume building block.
- **Risks/study notes:** Server may ignore range requests; caller should inspect response headers/status.

### `sources/base-system/curl/docs/examples/resolve.c`
- **Purpose:** Overrides DNS resolution for host:port to chosen IP.
- **Key symbols/config:** `CURLOPT_RESOLVE` with `HOST:PORT:ADDRESS` slist entry.
- **Dependencies/integration:** Useful for testing, canary routing, pinned endpoint validation.
- **Risks/study notes:** TLS cert must still match hostname; stale overrides can misroute traffic.

### `sources/base-system/curl/docs/examples/rtsp-options.c`
- **Purpose:** Sends RTSP `OPTIONS` request.
- **Key symbols/config:** `CURLOPT_RTSP_SESSION_ID`, `CURLOPT_RTSP_REQUEST = CURL_RTSPREQ_OPTIONS`.
- **Dependencies/integration:** RTSP control-plane operation sample.
- **Risks/study notes:** Session ID is fixed demo value; actual sessions may require negotiation.

### `sources/base-system/curl/docs/examples/sendrecv.c`
- **Purpose:** Shows low-level `curl_easy_send`/`curl_easy_recv` on a connected socket.
- **Key symbols/config:** `CURLOPT_CONNECT_ONLY`, `CURLINFO_ACTIVESOCKET`, manual `select` wait helper.
- **Dependencies/integration:** Escape hatch for custom protocol flows over libcurl-managed connection setup.
- **Risks/study notes:** Explicitly warns this is wrong for normal HTTP usage; loops can run indefinitely without robust timeouts.

### `sources/base-system/curl/docs/examples/sepheaders.c`
- **Purpose:** Writes HTTP headers and body to separate files.
- **Key symbols/config:** `CURLOPT_HEADERDATA` vs `CURLOPT_WRITEDATA`, shared `write_cb`.
- **Dependencies/integration:** File-output routing pattern.
- **Risks/study notes:** Minimal error handling; no cleanup of partial outputs on failure.

### `sources/base-system/curl/docs/examples/sessioninfo.c`
- **Purpose:** Inspects TLS session internals and prints peer cert chain (GnuTLS backend).
- **Key symbols/config:** `CURLINFO_TLS_SESSION`, backend switch on `CURLSSLBACKEND_GNUTLS`, GnuTLS X509 print APIs.
- **Dependencies/integration:** Backend-specific deep TLS inspection.
- **Risks/study notes:** Requires curl built with GnuTLS plus direct gnutls linkage; backend-dependent, not portable.

### `sources/base-system/curl/docs/examples/sftpget.c`
- **Purpose:** Downloads one file over SFTP with lazy local file creation.
- **Key symbols/config:** custom `write_cb` opens file on first data chunk; optional `CURLOPT_SSH_AUTH_TYPES = CURLSSH_AUTH_AGENT`.
- **Dependencies/integration:** SFTP receive pattern with agent auth.
- **Risks/study notes:** No host key verification options shown; placeholder URL/paths.

### `sources/base-system/curl/docs/examples/sftpuploadresume.c`
- **Purpose:** Resumes interrupted SFTP upload by querying remote size and appending.
- **Key symbols/config:** helper `sftpGetRemoteFileSize` (`NOBODY`, `CONTENT_LENGTH_DOWNLOAD_T`), `CURLOPT_APPEND`, seek local file.
- **Dependencies/integration:** Resume-upload strategy using one easy handle and helper transfer.
- **Risks/study notes:** Uses content-length as remote size proxy; `fseek(long)` can overflow on large files (non-Windows path); credentials embedded in URL.

### `sources/base-system/curl/docs/examples/shared-connection-cache.c`
- **Purpose:** Shares connection cache across multiple easy handles with share interface.
- **Key symbols/config:** `curl_share_init`, `CURLSHOPT_SHARE` + `CURL_LOCK_DATA_CONNECT`, lock/unlock callbacks.
- **Dependencies/integration:** Cross-handle pooling for repeated short-lived handles.
- **Risks/study notes:** Demo lock callbacks only print; real multi-threaded use needs actual mutex implementation.

### `sources/base-system/curl/docs/examples/simple.c`
- **Purpose:** Minimal HTTP GET with redirect follow.
- **Key symbols/config:** `CURLOPT_URL`, `CURLOPT_FOLLOWLOCATION`.
- **Dependencies/integration:** Introductory easy-interface baseline.
- **Risks/study notes:** Returns `0` even after perform failure (error only logged).

### `sources/base-system/curl/docs/examples/simplepost.c`
- **Purpose:** Minimal HTTP POST with static body.
- **Key symbols/config:** `CURLOPT_POSTFIELDS`, `CURLOPT_POSTFIELDSIZE`.
- **Dependencies/integration:** Basic form/body submission template.
- **Risks/study notes:** No response handling beyond transfer status.

### `sources/base-system/curl/docs/examples/simplessl.c`
- **Purpose:** HTTPS with client cert/key and optional crypto engine.
- **Key symbols/config:** `CURLOPT_SSLCERT`, `CURLOPT_SSLKEY`, `CURLOPT_CAINFO`, optional `CURLOPT_SSLENGINE`.
- **Dependencies/integration:** Mutual TLS and engine-backed key usage sample.
- **Risks/study notes:** Requires real cert/key files and backend support; cleanup path uses `goto error`.

### `sources/base-system/curl/docs/examples/smooth-gtk-thread.c`
- **Purpose:** Multithreaded downloader with GTK progress pulse UI.
- **Key symbols/config:** pthread worker pool (`NUMT`), global URL index + mutex, GTK timeout pulse, per-transfer file writes.
- **Dependencies/integration:** Demonstrates combining libcurl with GUI + threads.
- **Risks/study notes:** Uses old GTK threading APIs (`g_thread_init`, `gdk_threads_*`); global shared state and legacy patterns reduce modern portability.

### `sources/base-system/curl/docs/examples/smtp-authzid.c`
- **Purpose:** Sends SMTP mail on behalf of another user using SASL authzid.
- **Key symbols/config:** `CURLOPT_SASL_AUTHZID`, `CURLOPT_LOGIN_OPTIONS=AUTH=PLAIN`, `MAIL_FROM`, `MAIL_RCPT`, upload callback payload.
- **Dependencies/integration:** Authenticated delegated-send workflow.
- **Risks/study notes:** Hardcoded credentials and payload; assumes server allows delegation.

### `sources/base-system/curl/docs/examples/smtp-expn.c`
- **Purpose:** Uses SMTP `EXPN` to expand mailing list alias.
- **Key symbols/config:** recipient list via `CURLOPT_MAIL_RCPT`, `CURLOPT_CUSTOMREQUEST = EXPN`.
- **Dependencies/integration:** SMTP command-mode query example.
- **Risks/study notes:** `EXPN` often disabled for security/privacy.

### `sources/base-system/curl/docs/examples/smtp-mail.c`
- **Purpose:** Sends a plain SMTP message with To/Cc.
- **Key symbols/config:** envelope sender/recipients (`MAIL_FROM`, `MAIL_RCPT`), payload streaming callback.
- **Dependencies/integration:** Canonical SMTP send baseline.
- **Risks/study notes:** No auth/TLS configured; message headers and envelope can diverge if not managed carefully.

### `sources/base-system/curl/docs/examples/smtp-mime.c`
- **Purpose:** Sends MIME-formatted SMTP email (multipart/alternative + attachment).
- **Key symbols/config:** `curl_mime` tree, explicit custom headers via `CURLOPT_HTTPHEADER`, recipient allow-fails.
- **Dependencies/integration:** Modern rich-email composition path in libcurl.
- **Risks/study notes:** Caller must keep header consistency and manage mime/header list lifetimes correctly.

### `sources/base-system/curl/docs/examples/smtp-multi.c`
- **Purpose:** SMTP send using multi interface.
- **Key symbols/config:** same envelope/payload callback pattern as smtp-mail plus `curl_multi_*` loop.
- **Dependencies/integration:** Non-blocking SMTP transfer template.
- **Risks/study notes:** No explicit completion/status queue inspection from `curl_multi_info_read`.

### `sources/base-system/curl/docs/examples/smtp-ssl.c`
- **Purpose:** SMTP over implicit TLS (`smtps://`) with auth.
- **Key symbols/config:** username/password, optional verify bypass macros, verbose, envelope+payload callback.
- **Dependencies/integration:** Secure transport variant of SMTP send.
- **Risks/study notes:** Disabling cert/host checks is insecure; should use trusted CA config.

### `sources/base-system/curl/docs/examples/smtp-tls.c`
- **Purpose:** SMTP with STARTTLS upgrade on submission port.
- **Key symbols/config:** `CURLOPT_USE_SSL = CURLUSESSL_ALL`, `CURLOPT_CAINFO`, auth, envelope/payload callback.
- **Dependencies/integration:** Explicit TLS submission flow.
- **Risks/study notes:** Placeholder CA path; comments highlight downgrade risk if weaker SSL mode chosen.

### `sources/base-system/curl/docs/examples/smtp-vrfy.c`
- **Purpose:** Sends SMTP `VRFY` to validate address.
- **Key symbols/config:** recipient list in `CURLOPT_MAIL_RCPT`, perform without custom payload.
- **Dependencies/integration:** SMTP validation/query operation.
- **Risks/study notes:** Server support unreliable; positive/252 responses are not definitive proof.

### `sources/base-system/curl/docs/examples/sslbackend.c`
- **Purpose:** Selects/list libcurl SSL backend at runtime.
- **Key symbols/config:** `curl_global_sslset`, supports backend name or numeric id, `list` mode.
- **Dependencies/integration:** Build/runtime backend diagnostics for multi-SSL builds.
- **Risks/study notes:** Requires libcurl >= 7.56.0; `assert` assumes expected outcomes.

### `sources/base-system/curl/docs/examples/synctime.c`
- **Purpose:** Reads HTTP `Date` header and optionally sets Windows system clock.
- **Key symbols/config:** CLI parsing (`--synctime`, `--proxy*`, `--server`), header callback parses `Date:`, Windows `SetSystemTime`.
- **Dependencies/integration:** HTTP-based time sync utility across proxies/firewalls.
- **Risks/study notes:** Low accuracy (seconds-level), platform-limited for actual clock set, header parsing assumptions, privileged operation.

### `sources/base-system/curl/docs/examples/threaded.c`
- **Purpose:** POSIX pthread example fetching multiple URLs in parallel.
- **Key symbols/config:** `NUMT`, per-thread easy handle, global `curl_global_init` before thread start.
- **Dependencies/integration:** Demonstrates thread-safe high-level usage pattern.
- **Risks/study notes:** Errors from transfers are ignored in worker; includes malformed URL (`www.example`) intentionally showing failure tolerance.

### `sources/base-system/curl/docs/examples/unixsocket.c`
- **Purpose:** Sends HTTP over Unix domain socket (path or Linux abstract namespace).
- **Key symbols/config:** `CURLOPT_UNIX_SOCKET_PATH` or `CURLOPT_ABSTRACT_UNIX_SOCKET`, normal HTTP URL.
- **Dependencies/integration:** Local service access pattern (e.g., daemon APIs).
- **Risks/study notes:** Abstract namespace is Linux-specific; URL host is logical and decoupled from socket endpoint.

### `sources/base-system/curl/docs/examples/url2file.c`
- **Purpose:** Downloads URL passed on CLI into local `page.out`.
- **Key symbols/config:** argument validation, file write callback, verbose mode.
- **Dependencies/integration:** Simple command-line downloader skeleton.
- **Risks/study notes:** If `fopen` fails, `result` may remain unset before return; fixed output filename overwrites prior file.

### `sources/base-system/curl/docs/examples/urlapi.c`
- **Purpose:** Uses CURLU object as transfer URL source and restricts allowed protocols.
- **Key symbols/config:** `CURLOPT_CURLU`, `CURLOPT_PROTOCOLS_STR`, `curl_url_set`.
- **Dependencies/integration:** Safer URL handling + protocol allowlist pattern.
- **Risks/study notes:** Requires libcurl >= 7.80.0; allowlist must match real use-case to avoid false failures.

### `sources/base-system/curl/docs/examples/usercertinmem.c`
- **Purpose:** Loads client certificate/private key from memory via OpenSSL SSL context callback.
- **Key symbols/config:** `CURLOPT_SSL_CTX_FUNCTION`, OpenSSL `BIO/PEM/X509/EVP_PKEY` APIs, two transfer attempts (without and with callback).
- **Dependencies/integration:** Dynamic in-memory mTLS credential injection.
- **Risks/study notes:** Demo disables peer verification and uses fake cert/key placeholders; secure deployments must restore verification and real trust roots.

### `sources/base-system/curl/docs/examples/version-check.pl`
- **Purpose:** Scans a source file’s `CURL*` symbols and reports newest libcurl version requirement based on `symbols-in-versions`.
- **Key symbols/config:** loads `../libcurl/symbols-in-versions`, extracts symbol-version mapping, sorts by semantic version helper `age`.
- **Dependencies/integration:** Documentation/build hygiene helper for example compatibility claims.
- **Risks/study notes:** Simple regex may miss multi-symbol lines or edge forms; path dependency assumes script location relative to docs tree.

### `sources/base-system/curl/docs/examples/websocket-cb.c`
- **Purpose:** Demonstrates WebSocket receive handling via write callback.
- **Key symbols/config:** `curl_ws_meta(curl)` to inspect frame flags, `CURLOPT_URL` with `wss://`, callback prints frame type/data.
- **Dependencies/integration:** Entry-level WebSocket callback-mode receive path.
- **Risks/study notes:** Hex/text logging is simplistic; no send path, fragmentation handling, or robust binary framing logic.

