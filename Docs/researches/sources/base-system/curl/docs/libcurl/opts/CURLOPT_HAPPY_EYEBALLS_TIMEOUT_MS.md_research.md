# Research: sources/base-system/curl/docs/libcurl/opts/CURLOPT_HAPPY_EYEBALLS_TIMEOUT_MS.md

Source group: `group-001326-f7703a08cac0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `CURLOPT_COPYPOSTFIELDS.md`
- Purpose: POST/MQTT/RTSP payload mode where libcurl **copies** caller data.
- Key config: `CURLOPT_COPYPOSTFIELDS`, size via `CURLOPT_POSTFIELDSIZE(_LARGE)` set **before** copy.
- Integration/risks/study: Safer lifetime than `CURLOPT_POSTFIELDS`; changing size after copy is invalid until resetting postfields.

### `CURLOPT_CRLF.md`
- Purpose: Legacy newline conversion from `\n` to CRLF on transfers.
- Key config: `CURLOPT_CRLF` `1/0`.
- Integration/risks/study: Marked as questionable legacy; avoid unless interoperating with old peers.

### `CURLOPT_CRLFILE.md`
- Purpose: Load PEM CRL file for TLS certificate revocation checks.
- Key config: `CURLOPT_CRLFILE`; meaningful with `CURLOPT_SSL_VERIFYPEER`.
- Integration/risks/study: Backend-specific behavior (not controllable on GnuTLS path noted); OpenSSL implies stricter chain behavior; bad file yields `CURLE_SSL_CRL_BADFILE`.

### `CURLOPT_CURLU.md`
- Purpose: Set URL via `CURLU*` handle instead of plain URL string.
- Key config: `CURLOPT_CURLU`; overrides `CURLOPT_URL`.
- Integration/risks/study: URL handle is read-only to libcurl; caller may mutate between transfers; must set URL/CURLU before perform.

### `CURLOPT_CUSTOMREQUEST.md`
- Purpose: Override outgoing request verb/command string.
- Key config: `CURLOPT_CUSTOMREQUEST`; reset with `NULL`.
- Integration/risks/study: Changes sent method string, not full behavior state machine; can conflict with redirects and body expectations; sanitize input since sent verbatim.

### `CURLOPT_DEBUGDATA.md`
- Purpose: Attach user pointer to debug callback context.
- Key config: `CURLOPT_DEBUGDATA` used by `CURLOPT_DEBUGFUNCTION`.
- Integration/risks/study: No effect without debug callback/verbose tracing path.

### `CURLOPT_DEBUGFUNCTION.md`
- Purpose: Custom debug trace callback for verbose transfer internals.
- Key config: `CURLOPT_DEBUGFUNCTION`, `CURLOPT_VERBOSE`, `curl_infotype`.
- Integration/risks/study: Receives non-null-terminated buffers and potentially sensitive data; callback can be invoked on internal handles (8.4.0 note).

### `CURLOPT_DEFAULT_PROTOCOL.md`
- Purpose: Default scheme when URL lacks protocol.
- Key config: `CURLOPT_DEFAULT_PROTOCOL` (e.g., `https`).
- Integration/risks/study: Unknown/unsupported scheme fails at URL parse/perform stage; does not affect proxy scheme.

### `CURLOPT_DIRLISTONLY.md`
- Purpose: Ask for name-only listings (FTP/SFTP) or POP3 scan listing behavior.
- Key config: `CURLOPT_DIRLISTONLY`.
- Integration/risks/study: FTP uses `NLST`; may omit dirs/links on some servers; incompatible with `CURLOPT_WILDCARDMATCH`.

### `CURLOPT_DISALLOW_USERNAME_IN_URL.md`
- Purpose: Reject URLs embedding username.
- Key config: `CURLOPT_DISALLOW_USERNAME_IN_URL`.
- Integration/risks/study: Security hardening equivalent to `CURLU_DISALLOW_USER`; perform can fail with `CURLE_LOGIN_DENIED`.

### `CURLOPT_DNS_CACHE_TIMEOUT.md`
- Purpose: Set DNS cache TTL heuristic in seconds.
- Key config: `CURLOPT_DNS_CACHE_TIMEOUT` (`0` disable, `-1` forever).
- Integration/risks/study: Not actual DNS TTL; large values can bloat cache; failed resolves are cached for half-timeout since 8.16.0.

### `CURLOPT_DNS_INTERFACE.md`
- Purpose: Bind DNS resolver traffic to network interface.
- Key config: `CURLOPT_DNS_INTERFACE`.
- Integration/risks/study: Requires c-ares resolver backend; ignored otherwise.

### `CURLOPT_DNS_LOCAL_IP4.md`
- Purpose: Bind DNS resolve traffic to specific local IPv4.
- Key config: `CURLOPT_DNS_LOCAL_IP4`.
- Integration/risks/study: c-ares-only capability; provide numeric IPv4 string.

### `CURLOPT_DNS_LOCAL_IP6.md`
- Purpose: Bind DNS resolve traffic to specific local IPv6.
- Key config: `CURLOPT_DNS_LOCAL_IP6`.
- Integration/risks/study: c-ares-only capability; provide numeric IPv6 string.

### `CURLOPT_DNS_SERVERS.md`
- Purpose: Override system DNS servers.
- Key config: `CURLOPT_DNS_SERVERS` format `host[:port],...`.
- Integration/risks/study: c-ares-only; operationally important for deterministic resolution/testing.

### `CURLOPT_DNS_SHUFFLE_ADDRESSES.md`
- Purpose: Randomize multi-address DNS result order.
- Key config: `CURLOPT_DNS_SHUFFLE_ADDRESSES`.
- Integration/risks/study: Affects address family ordering and performance characteristics; cache reuse prevents reshuffle until re-resolve.

### `CURLOPT_DNS_USE_GLOBAL_CACHE.md`
- Purpose: Historical global DNS cache toggle.
- Key config: `CURLOPT_DNS_USE_GLOBAL_CACHE`.
- Integration/risks/study: Deprecated and non-functional since 7.62.0; use share API instead.

### `CURLOPT_DOH_SSL_VERIFYHOST.md`
- Purpose: Hostname verification for DoH server TLS cert.
- Key config: `CURLOPT_DOH_SSL_VERIFYHOST` (`2` recommended).
- Integration/risks/study: Applies only to DoH endpoint; disabling permits spoofing risk.

### `CURLOPT_DOH_SSL_VERIFYPEER.md`
- Purpose: CA/signature verification for DoH server cert.
- Key config: `CURLOPT_DOH_SSL_VERIFYPEER` plus CA sources (`CAINFO/CAPATH`).
- Integration/risks/study: Independent from host check; disabling weakens DoH trust chain.

### `CURLOPT_DOH_SSL_VERIFYSTATUS.md`
- Purpose: Require OCSP stapling status check on DoH TLS cert.
- Key config: `CURLOPT_DOH_SSL_VERIFYSTATUS`.
- Integration/risks/study: Fails if server lacks TLS status extension; backend-limited (OpenSSL/GnuTLS).

### `CURLOPT_DOH_URL.md`
- Purpose: Set DNS-over-HTTPS resolver endpoint.
- Key config: `CURLOPT_DOH_URL` HTTPS URL; bootstrap with `CURLOPT_RESOLVE` if needed.
- Integration/risks/study: Some resolutions still bypass DoH (known bugs/paths); SSL settings partly inherited, DoH verify controls are separate.

### `CURLOPT_ECH.md`
- Purpose: Configure experimental TLS Encrypted Client Hello behavior.
- Key config: strings: `false|grease|true|hard|ecl:<b64>|pn:<name>`.
- Integration/risks/study: Experimental and TLS1.3-only; `hard/grease` can make connection fail by policy.

### `CURLOPT_EGDSOCKET.md`
- Purpose: Former entropy-gathering daemon socket setting.
- Key config: `CURLOPT_EGDSOCKET`.
- Integration/risks/study: Deprecated/no-op.

### `CURLOPT_ERRORBUFFER.md`
- Purpose: Provide human-readable error message buffer.
- Key config: `CURLOPT_ERRORBUFFER` with `CURL_ERROR_SIZE` minimum.
- Integration/risks/study: Buffer lifetime must outlive use/cleanup; libcurl owns writes, including post-callback phases.

### `CURLOPT_EXPECT_100_TIMEOUT_MS.md`
- Purpose: Wait time for `100-continue` response before sending body anyway.
- Key config: `CURLOPT_EXPECT_100_TIMEOUT_MS`.
- Integration/risks/study: Tunes latency vs server-ack behavior for large HTTP uploads.

### `CURLOPT_FAILONERROR.md`
- Purpose: Treat HTTP `>=400` as transfer failure.
- Key config: `CURLOPT_FAILONERROR`.
- Integration/risks/study: Not airtight (notably auth edges 401/407); may still transfer some headers before fail.

### `CURLOPT_FILETIME.md`
- Purpose: Ask server for remote resource modification time.
- Key config: `CURLOPT_FILETIME`, read back with `CURLINFO_FILETIME`.
- Integration/risks/study: Depends on protocol/server support; absent timestamps remain unavailable.

### `CURLOPT_FNMATCH_DATA.md`
- Purpose: User context pointer for wildcard fnmatch callback.
- Key config: `CURLOPT_FNMATCH_DATA` + `CURLOPT_FNMATCH_FUNCTION`.
- Integration/risks/study: FTP wildcard path only.

### `CURLOPT_FNMATCH_FUNCTION.md`
- Purpose: Custom wildcard matching callback for FTP wildcard transfers.
- Key config: returns `MATCH/NOMATCH/FAIL`.
- Integration/risks/study: Works with `CURLOPT_WILDCARDMATCH`; failures propagate as transfer errors.

### `CURLOPT_FOLLOWLOCATION.md`
- Purpose: Follow HTTP `3xx Location` redirects.
- Key config: modes `CURLFOLLOW_ALL/OBEYCODE/FIRSTONLY`, `CURLOPT_MAXREDIRS`.
- Integration/risks/study: Method rewrite semantics are subtle with custom methods and `POSTREDIR`; header leakage across hosts remains a concern beyond guarded auth/cookie cases.

### `CURLOPT_FORBID_REUSE.md`
- Purpose: Close connection immediately after transfer.
- Key config: `CURLOPT_FORBID_REUSE`.
- Integration/risks/study: Prevents pooling reuse; can heavily degrade performance.

### `CURLOPT_FRESH_CONNECT.md`
- Purpose: Force next transfer to use a new connection.
- Key config: `CURLOPT_FRESH_CONNECT`.
- Integration/risks/study: One-shot anti-reuse control; performance cost versus cache reuse.

### `CURLOPT_FTPPORT.md`
- Purpose: Enable active FTP and specify client endpoint for `PORT`.
- Key config: `CURLOPT_FTPPORT` (`-`, iface, IP, host, optional port/range).
- Integration/risks/study: Hostname form triggers blocking resolve and bypasses DoH; NAT/firewall complexity and `CURLE_FTP_PORT_FAILED` on port exhaustion.

### `CURLOPT_FTPSSLAUTH.md`
- Purpose: Choose AUTH negotiation order (`TLS` vs `SSL`) for FTPS.
- Key config: `CURLFTPAUTH_*`; depends on `CURLOPT_USE_SSL`.
- Integration/risks/study: Compatibility shim for nonstandard servers.

### `CURLOPT_FTP_ACCOUNT.md`
- Purpose: Provide FTP `ACCT` value when server requests account data.
- Key config: `CURLOPT_FTP_ACCOUNT`.
- Integration/risks/study: Niche interoperability option after USER/PASS flow.

### `CURLOPT_FTP_ALTERNATIVE_TO_USER.md`
- Purpose: Alternative command when USER/PASS auth fails.
- Key config: `CURLOPT_FTP_ALTERNATIVE_TO_USER`.
- Integration/risks/study: Very server-specific fallback (e.g., cert-auth edge cases).

### `CURLOPT_FTP_CREATE_MISSING_DIRS.md`
- Purpose: Auto-create missing remote dirs during FTP/SFTP traversal.
- Key config: `CURLFTP_CREATE_DIR_*` incl. retry mode.
- Integration/risks/study: Retry mode mitigates races under concurrent uploads.

### `CURLOPT_FTP_FILEMETHOD.md`
- Purpose: Choose FTP path traversal strategy (`MULTICWD/NOCWD/SINGLECWD`).
- Key config: `CURLOPT_FTP_FILEMETHOD`.
- Integration/risks/study: Tradeoff between standards compliance and command count/performance.

### `CURLOPT_FTP_SKIP_PASV_IP.md`
- Purpose: Ignore server-provided PASV IP; reuse control-connection IP.
- Key config: `CURLOPT_FTP_SKIP_PASV_IP`.
- Integration/risks/study: NAT/security hardening; no effect for active/EPRT/EPSV flows.

### `CURLOPT_FTP_SSL_CCC.md`
- Purpose: Use FTP CCC to clear command channel post-auth.
- Key config: `CURLFTPSSL_CCC_*`.
- Integration/risks/study: Helps middleboxes inspect control channel; reduces confidentiality after auth.

### `CURLOPT_FTP_USE_EPRT.md`
- Purpose: Prefer/disable `EPRT` for active FTP.
- Key config: `CURLOPT_FTP_USE_EPRT`.
- Integration/risks/study: Needed for some legacy servers; mandatory behavior on IPv6 hosts.

### `CURLOPT_FTP_USE_EPSV.md`
- Purpose: Prefer/disable `EPSV` for passive FTP.
- Key config: `CURLOPT_FTP_USE_EPSV`.
- Integration/risks/study: Legacy compatibility toggle; ignored for IPv6 hosts where EPSV behavior differs.

### `CURLOPT_FTP_USE_PRET.md`
- Purpose: Send nonstandard `PRET` before PASV/EPSV transfers.
- Key config: `CURLOPT_FTP_USE_PRET`.
- Integration/risks/study: Needed by specific servers (e.g., drftpd); passive mode only.

### `CURLOPT_GSSAPI_DELEGATION.md`
- Purpose: Control GSSAPI credential delegation policy.
- Key config: `CURLGSSAPI_DELEGATION_*`.
- Integration/risks/study: Security-sensitive; delegation broadens trust boundary to target service.

### `CURLOPT_HAPPY_EYEBALLS_TIMEOUT_MS.md`
- Purpose: Pace parallel address/protocol connect attempts.
- Key config: `CURLOPT_HAPPY_EYEBALLS_TIMEOUT_MS` (default 200ms).
- Integration/risks/study: Balances connect latency vs socket churn/network load; interacts with total connect timeout.

### `CURLOPT_HAPROXYPROTOCOL.md`
- Purpose: Send HAProxy PROXY v1 header on fresh connection.
- Key config: `CURLOPT_HAPROXYPROTOCOL`.
- Integration/risks/study: Primarily test/infrastructure use; header not resent on reused connections.

### `CURLOPT_HAPROXY_CLIENT_IP.md`
- Purpose: Send explicit client IP in HAProxy PROXY v1 header.
- Key config: `CURLOPT_HAPROXY_CLIENT_IP` (IPv4/IPv6 literal).
- Integration/risks/study: Alternative to generic PROXY toggle; requires fresh connection to change per request.

### `CURLOPT_HEADER.md`
- Purpose: Include protocol headers in body write callback stream.
- Key config: `CURLOPT_HEADER`.
- Integration/risks/study: Hard to delimit headers/body safely; prefer `CURLOPT_HEADERFUNCTION` for structured processing.

### `CURLOPT_HEADERDATA.md`
- Purpose: User pointer / output stream target for header handling.
- Key config: `CURLOPT_HEADERDATA`.
- Integration/risks/study: With no header/write callback it must be valid `FILE*`; DLL note on Windows favors explicit callbacks.

### `CURLOPT_HEADERFUNCTION.md`
- Purpose: Callback for incoming header lines (and some protocol responses).
- Key config: `CURLOPT_HEADERFUNCTION` + `CURLOPT_HEADERDATA`.
- Integration/risks/study: Invoked for interim/auth/trailer headers too; must return exact byte count or `CURLE_WRITE_ERROR`.

### `CURLOPT_HEADEROPT.md`
- Purpose: Control whether custom headers apply to proxy, origin, or both.
- Key config: `CURLHEADER_UNIFIED` vs `CURLHEADER_SEPARATE`.
- Integration/risks/study: Key for preventing sensitive header leakage during proxy CONNECT sequences.

### `CURLOPT_HSTS.md`
- Purpose: Load/save HSTS cache via file and enable HSTS.
- Key config: `CURLOPT_HSTS` filename or `NULL`.
- Integration/risks/study: File permission and writable-directory security concerns; cache capped (10k hosts since 8.20.0).

### `CURLOPT_HSTSREADDATA.md`
- Purpose: User pointer for HSTS read callback.
- Key config: `CURLOPT_HSTSREADDATA` + `CURLOPT_HSTSREADFUNCTION`.
- Integration/risks/study: Does not enable HSTS by itself (`HSTS_CTRL` needed).

### `CURLOPT_HSTSREADFUNCTION.md`
- Purpose: Callback to populate in-memory HSTS entries.
- Key config: fills `curl_hstsentry`, returns `CURLSTS_OK/DONE/FAIL`.
- Integration/risks/study: Bad hostname/date formatting drops entries; `FAIL` aborts transfer.

### `CURLOPT_HSTSWRITEDATA.md`
- Purpose: User pointer for HSTS write callback.
- Key config: `CURLOPT_HSTSWRITEDATA` + `CURLOPT_HSTSWRITEFUNCTION`.
- Integration/risks/study: Callback path for custom persistence backends.

### `CURLOPT_HSTSWRITEFUNCTION.md`
- Purpose: Callback to persist HSTS entries when cache is flushed.
- Key config: receives `curl_hstsentry` + `curl_index`.
- Integration/risks/study: Must handle repeated callback entry streaming and return correct status codes.

### `CURLOPT_HSTS_CTRL.md`
- Purpose: Enable/tune HSTS engine behavior via bitmask.
- Key config: `CURLHSTS_ENABLE`, `CURLHSTS_READONLYFILE`.
- Integration/risks/study: Core switch when not using file option as implicit enable.

### `CURLOPT_HTTP09_ALLOWED.md`
- Purpose: Permit HTTP/0.9 response parsing.
- Key config: `CURLOPT_HTTP09_ALLOWED`.
- Integration/risks/study: Security/protocol confusion risk on arbitrary TCP endpoints; disabled by default since 7.66.0.

### `CURLOPT_HTTP200ALIASES.md`
- Purpose: Treat custom status lines (e.g., `ICY 200 OK`) as HTTP 200.
- Key config: `CURLOPT_HTTP200ALIASES` `curl_slist`.
- Integration/risks/study: Caller retains list lifetime; niche compatibility path for legacy streaming servers.

### `CURLOPT_HTTPAUTH.md`
- Purpose: Configure allowed HTTP auth schemes.
- Key config: `CURLAUTH_*` bitmask, credentials via `USERNAME/PASSWORD` or `USERPWD`.
- Integration/risks/study: Multi-bit selection may add probe round-trip; weaker methods (`Basic`, `NTLM`) have security tradeoffs.

### `CURLOPT_HTTPGET.md`
- Purpose: Force method back to HTTP GET on reused handle.
- Key config: `CURLOPT_HTTPGET=1` (also clears `NOBODY` and `UPLOAD`).
- Integration/risks/study: Needed after prior POST/HEAD/PUT mode on same easy handle.

### `CURLOPT_HTTPHEADER.md`
- Purpose: Provide custom request headers (HTTP) or document headers (SMTP/IMAP MIME).
- Key config: `CURLOPT_HTTPHEADER` `curl_slist`.
- Integration/risks/study: Verbatim header injection risk (control chars etc.); list lifetime owned by caller; redirects/proxies can leak headers unless `HEADEROPT`/auth guards used.

### `CURLOPT_HTTPPOST.md`
- Purpose: Legacy multipart form POST API.
- Key config: `CURLOPT_HTTPPOST` with `curl_httppost` list.
- Integration/risks/study: Deprecated in favor of `CURLOPT_MIMEPOST`; legacy expect-continue behavior still relevant.

### `CURLOPT_HTTPPROXYTUNNEL.md`
- Purpose: Use HTTP `CONNECT` tunneling through HTTP proxy.
- Key config: `CURLOPT_HTTPPROXYTUNNEL` + `CURLOPT_PROXY`.
- Integration/risks/study: Essential for non-HTTP protocols over HTTP proxy; proxy may restrict CONNECT ports.

### `CURLOPT_HTTP_CONTENT_DECODING.md`
- Purpose: Toggle content-encoding decode stage.
- Key config: `CURLOPT_HTTP_CONTENT_DECODING`.
- Integration/risks/study: Requires `CURLOPT_ACCEPT_ENCODING` negotiation to have effect.

### `CURLOPT_HTTP_TRANSFER_DECODING.md`
- Purpose: Toggle HTTP transfer decoding (e.g., chunked).
- Key config: `CURLOPT_HTTP_TRANSFER_DECODING`.
- Integration/risks/study: Disabling exposes raw transfer framing to client code.

### `CURLOPT_HTTP_VERSION.md`
- Purpose: Request HTTP protocol version policy (1.0/1.1/2/3 variants).
- Key config: `CURL_HTTP_VERSION_*`.
- Integration/risks/study: Version is a preference and can be superseded by connection reuse; HTTPS H3/H2 negotiation behavior changes across versions.

### `CURLOPT_IGNORE_CONTENT_LENGTH.md`
- Purpose: Ignore server-reported content length.
- Key config: `CURLOPT_IGNORE_CONTENT_LENGTH`.
- Integration/risks/study: Useful for broken servers/growing FTP files; progress/size accounting becomes unreliable.

### `CURLOPT_INFILESIZE.md`
- Purpose: Declare expected upload size (`long`).
- Key config: `CURLOPT_INFILESIZE`; unset with `-1`.
- Integration/risks/study: Mandatory for SCP uploads; mismatched declared vs actual bytes can error; supports SMTP SIZE hint.

### `CURLOPT_INFILESIZE_LARGE.md`
- Purpose: Large-file variant of upload-size declaration (`curl_off_t`).
- Key config: `CURLOPT_INFILESIZE_LARGE`; unset with `-1`.
- Integration/risks/study: Same semantics as small variant, avoids 2GB limit.

### `CURLOPT_INTERFACE.md`
- Purpose: Bind outgoing traffic to interface/IP/host (`if!`, `host!`, `ifhost!` forms).
- Key config: `CURLOPT_INTERFACE`.
- Integration/risks/study: Hostname form does blocking resolve outside DoH; interface-name support differs by platform (Windows limitation noted).

### `CURLOPT_INTERLEAVEDATA.md`
- Purpose: User pointer for RTSP interleaved RTP callback.
- Key config: `CURLOPT_INTERLEAVEDATA` with `CURLOPT_INTERLEAVEFUNCTION`.
- Integration/risks/study: No effect unless interleave callback is set.

### `CURLOPT_INTERLEAVEFUNCTION.md`
- Purpose: Callback for RTSP interleaved `$` RTP packets.
- Key config: `CURLOPT_INTERLEAVEFUNCTION` signature similar to write callbacks.
- Integration/risks/study: Must process quickly to avoid control-channel delays/closure; partial return aborts transfer.

### `CURLOPT_IOCTLDATA.md`
- Purpose: User data for deprecated I/O control callback.
- Key config: `CURLOPT_IOCTLDATA` + `CURLOPT_IOCTLFUNCTION`.
- Integration/risks/study: Deprecated; use seek callback path instead.

### `CURLOPT_IOCTLFUNCTION.md`
- Purpose: Deprecated callback for special I/O ops (mainly rewind/restart-read).
- Key config: `CURLOPT_IOCTLFUNCTION`, `CURLIOCMD_RESTARTREAD`.
- Integration/risks/study: Superseded by `CURLOPT_SEEKFUNCTION`; must return `UNKNOWNCMD` for unknown commands.

### `CURLOPT_IPRESOLVE.md`
- Purpose: Restrict address family selection (`V4`, `V6`, or any).
- Key config: `CURL_IPRESOLVE_*`.
- Integration/risks/study: Useful for dual-stack control; numeric IP in URL bypasses this preference.

### `CURLOPT_ISSUERCERT.md`
- Purpose: Pin expected issuer CA certificate from file.
- Key config: `CURLOPT_ISSUERCERT` (PEM), meaningful with `SSL_VERIFYPEER`.
- Integration/risks/study: Adds branch-of-PKI enforcement; mismatch yields `CURLE_SSL_ISSUER_ERROR`.

### `CURLOPT_ISSUERCERT_BLOB.md`
- Purpose: Same issuer pinning as above but from in-memory blob.
- Key config: `CURLOPT_ISSUERCERT_BLOB` (`curl_blob`, optional `CURL_BLOB_COPY`).
- Integration/risks/study: OpenSSL backend in this doc; useful for embedded cert material without filesystem dependency.

### `CURLOPT_KEEP_SENDING_ON_ERROR.md`
- Purpose: Continue sending request body despite early HTTP `>=300`.
- Key config: `CURLOPT_KEEP_SENDING_ON_ERROR`.
- Integration/risks/study: Specialized for manual NTLM auth flows; most clients should keep default stop-on-error behavior.

### `CURLOPT_KEYPASSWD.md`
- Purpose: Passphrase for private key loading (TLS/SSH key files).
- Key config: `CURLOPT_KEYPASSWD`.
- Integration/risks/study: Sensitive secret handling; pair with `SSLKEY`/`SSH_PRIVATE_KEYFILE`.

### `CURLOPT_KRBLEVEL.md`
- Purpose: Historical FTP Kerberos protection level selector.
- Key config: `CURLOPT_KRBLEVEL`.
- Integration/risks/study: Deprecated and functionality removed (8.17.0); no practical use.

### `CURLOPT_LOCALPORT.md`
- Purpose: Bind local source port for outgoing socket.
- Key config: `CURLOPT_LOCALPORT` (1..65535).
- Integration/risks/study: Usually combine with `CURLOPT_LOCALPORTRANGE`; can cause bind failures under contention.

### `CURLOPT_LOCALPORTRANGE.md`
- Purpose: Number of incremental local-port retries.
- Key config: `CURLOPT_LOCALPORTRANGE`.
- Integration/risks/study: Low range increases transient failure risk when preferred ports are busy.

### `CURLOPT_LOGIN_OPTIONS.md`
- Purpose: Protocol-specific login options string (IMAP/POP3/SMTP/LDAP).
- Key config: `CURLOPT_LOGIN_OPTIONS` (e.g., `AUTH=*`, `AUTH=+LOGIN`).
- Integration/risks/study: A login property, not a connection-identity property for reuse; plaintext `AUTH=+LOGIN` has security caveat.

### `CURLOPT_LOW_SPEED_LIMIT.md`
- Purpose: Minimum average speed threshold (bytes/s).
- Key config: `CURLOPT_LOW_SPEED_LIMIT` + `CURLOPT_LOW_SPEED_TIME`.
- Integration/risks/study: Abort guard for stalled/very slow transfers; too aggressive values can flap on variable links.

### `CURLOPT_LOW_SPEED_TIME.md`
- Purpose: Duration window for low-speed abort condition.
- Key config: `CURLOPT_LOW_SPEED_TIME` with `LOW_SPEED_LIMIT`.
- Integration/risks/study: Must be tuned jointly with threshold and global timeouts.

### `CURLOPT_MAIL_AUTH.md`
- Purpose: SMTP AUTH identity parameter for relayed submission.
- Key config: `CURLOPT_MAIL_AUTH`.
- Integration/risks/study: Intended for MTA-like trusted relay applications; format differs from MAIL FROM/RCPT bracket rules.

### `CURLOPT_MAIL_FROM.md`
- Purpose: SMTP envelope sender address.
- Key config: `CURLOPT_MAIL_FROM`.
- Integration/risks/study: Empty default can cause rejection; DSN params require explicit bracketed form.

### `CURLOPT_MAIL_RCPT.md`
- Purpose: SMTP recipient list (or VRFY/EXPN targets depending on command).
- Key config: `CURLOPT_MAIL_RCPT` `curl_slist`.
- Integration/risks/study: Caller must retain/free list; DSN params supported in bracketed entries.

### `CURLOPT_MAIL_RCPT_ALLOWFAILS.md`
- Purpose: Allow per-recipient RCPT failures while continuing send.
- Key config: `CURLOPT_MAIL_RCPT_ALLOWFAILS`.
- Integration/risks/study: Delivery semantics change (partial acceptance); all-recipient failure still aborts.

### `CURLOPT_MAXAGE_CONN.md`
- Purpose: Max idle age for reusable pooled connection.
- Key config: `CURLOPT_MAXAGE_CONN` seconds.
- Integration/risks/study: Avoids stale-connection penalty; too low increases reconnect churn.

### `CURLOPT_MAXCONNECTS.md`
- Purpose: Cap easy-handle connection cache size.
- Key config: `CURLOPT_MAXCONNECTS`.
- Integration/risks/study: Ignored when handle is in multi API (use `CURLMOPT_MAXCONNECTS`); reducing cap can close useful warm connections.

### `CURLOPT_MAXFILESIZE.md`
- Purpose: Max acceptable download size (`long`).
- Key config: `CURLOPT_MAXFILESIZE` (`0` disable).
- Integration/risks/study: Aborts with `CURLE_FILESIZE_EXCEEDED`; since recent versions applies during transfer/decompressed growth too.

### `CURLOPT_MAXFILESIZE_LARGE.md`
- Purpose: Large-size variant of max download limit (`curl_off_t`).
- Key config: `CURLOPT_MAXFILESIZE_LARGE`.
- Integration/risks/study: Same behavior as small variant, for large thresholds.

### `CURLOPT_MAXLIFETIME_CONN.md`
- Purpose: Max total lifetime since connection creation for reuse eligibility.
- Key config: `CURLOPT_MAXLIFETIME_CONN`.
- Integration/risks/study: Useful for client-side load balancing/connection rotation; default changed from disabled to 24h in newer curl.

### `CURLOPT_MAXREDIRS.md`
- Purpose: Limit redirect hops when following locations.
- Key config: `CURLOPT_MAXREDIRS` (`-1` infinite).
- Integration/risks/study: Prevents loops/resource waste; only relevant with `CURLOPT_FOLLOWLOCATION`.

### `CURLOPT_MAX_RECV_SPEED_LARGE.md`
- Purpose: Throttle average download rate.
- Key config: `CURLOPT_MAX_RECV_SPEED_LARGE` (`curl_off_t` bytes/s).
- Integration/risks/study: Not exact instantaneous cap; small limits vs buffer size may overshoot initially.

### `CURLOPT_MAX_SEND_SPEED_LARGE.md`
- Purpose: Throttle average upload rate.
- Key config: `CURLOPT_MAX_SEND_SPEED_LARGE`.
- Integration/risks/study: Similar approximation caveat; initial buffer send can exceed target briefly.

### `CURLOPT_MIMEPOST.md`
- Purpose: Attach `curl_mime` tree as request/upload payload (HTTP/SMTP/IMAP).
- Key config: `CURLOPT_MIMEPOST`.
- Integration/risks/study: Preferred replacement for deprecated `HTTPPOST`; setting `NULL` resets HTTP request type toward default behavior.

### `CURLOPT_MIME_OPTIONS.md`
- Purpose: Bitmask options for MIME/form encoding behavior.
- Key config: `CURLOPT_MIME_OPTIONS`, notably `CURLMIMEOPT_FORMESCAPE`.
- Integration/risks/study: Compatibility toggle for old server-side form parsers (backslash-escape vs percent-encoding).

### `CURLOPT_NETRC.md`
- Purpose: Control usage policy of `.netrc` credentials.
- Key config: `CURL_NETRC_IGNORED/OPTIONAL/REQUIRED`.
- Integration/risks/study: Credential source precedence can override URL creds; file permissions are caller responsibility.

### `CURLOPT_NETRC_FILE.md`
- Purpose: Override `.netrc` file path.
- Key config: `CURLOPT_NETRC_FILE` with `CURLOPT_NETRC`.
- Integration/risks/study: Useful for sandboxed/test credential routing; pointer copied so caller can free input string after setopt.

### `CURLOPT_NEW_DIRECTORY_PERMS.md`
- Purpose: Set permissions for remotely created directories.
- Key config: `CURLOPT_NEW_DIRECTORY_PERMS` (default `0755`).
- Integration/risks/study: Applies only to `sftp://`, `scp://`, `file://`; ensure mode correctness (example in doc shows risky mismatch).

### `CURLOPT_NEW_FILE_PERMS.md`
- Purpose: Set permissions for remotely created files.
- Key config: `CURLOPT_NEW_FILE_PERMS` (default `0644`).
- Integration/risks/study: Same protocol scope as directory perms; security-sensitive deployment setting.

### `CURLOPT_NOBODY.md`
- Purpose: Request transfer without body (HTTP maps to HEAD).
- Key config: `CURLOPT_NOBODY`.
- Integration/risks/study: Method state on reused handles can be subtle; explicit `HTTPGET/POST/UPLOAD` resets are safer.

### `CURLOPT_NOPROGRESS.md`
- Purpose: Enable/disable progress meter and progress callbacks.
- Key config: `CURLOPT_NOPROGRESS` (`1` disables callbacks).
- Integration/risks/study: Must be `0` to receive `XFERINFO`/`PROGRESS` callbacks.

### `CURLOPT_NOPROXY.md`
- Purpose: Host/CIDR list bypassing configured proxy.
- Key config: `CURLOPT_NOPROXY` (comma list, `*`, CIDR supported).
- Integration/risks/study: Empty string forces proxy for all hosts; environment `NO_PROXY/no_proxy` applies if unset.

### `CURLOPT_NOSIGNAL.md`
- Purpose: Disable signal-based behaviors for thread safety on Unix-like systems.
- Key config: `CURLOPT_NOSIGNAL`.
- Integration/risks/study: With standard resolver, DNS resolve timeouts cannot fire during blocking resolve; consider c-ares/threaded resolver backends.

### `CURLOPT_OPENSOCKETDATA.md`
- Purpose: User pointer passed to custom socket-open callback.
- Key config: `CURLOPT_OPENSOCKETDATA` + `CURLOPT_OPENSOCKETFUNCTION`.
- Integration/risks/study: Useful for injecting prebuilt socket/context.

### `CURLOPT_OPENSOCKETFUNCTION.md`
- Purpose: Override `socket()` creation with callback.
- Key config: `CURLOPT_OPENSOCKETFUNCTION`, return socket or `CURL_SOCKET_BAD`.
- Integration/risks/study: Enables custom socket policy/preconnected sockets; failures trigger address fallback logic before final connect error.

### `CURLOPT_PASSWORD.md`
- Purpose: Set authentication password string.
- Key config: `CURLOPT_PASSWORD` (usually with `CURLOPT_USERNAME`).
- Integration/risks/study: Shared auth primitive across many protocols; secret handling and override precedence matter.

### `CURLOPT_PATH_AS_IS.md`
- Purpose: Disable path normalization (`/./`, `/../` squashing) for first request.
- Key config: `CURLOPT_PATH_AS_IS`.
- Integration/risks/study: Useful for interoperability/security testing; can trigger unexpected server-side path handling.

### `CURLOPT_PINNEDPUBLICKEY.md`
- Purpose: Enforce TLS server public key pin (file or `sha256//...` hashes).
- Key config: `CURLOPT_PINNEDPUBLICKEY`.
- Integration/risks/study: Independent of CA verification; mismatch fails hard (`CURLE_SSL_PINNEDPUBKEYNOTMATCH`); key rotation requires client updates.

### `CURLOPT_PIPEWAIT.md`
- Purpose: Prefer waiting for multiplex-capable connection instead of opening new one.
- Key config: `CURLOPT_PIPEWAIT` (with multi/pipelining settings).
- Integration/risks/study: Reduces connection count; may increase start latency while waiting for protocol confirmation.

### `CURLOPT_PORT.md`
- Purpose: Override remote port outside URL.
- Key config: `CURLOPT_PORT`.
- Integration/risks/study: Discouraged due unclear scope/predictability; invalid range gives `CURLE_BAD_FUNCTION_ARGUMENT`.

### `CURLOPT_POST.md`
- Purpose: Enable classic HTTP POST mode.
- Key config: `CURLOPT_POST`, payload via `POSTFIELDS` or read callback/size/chunked.
- Integration/risks/study: Mutates method state (`NOBODY`/`HTTPGET` reset); reused handles need explicit next-method selection.

### `CURLOPT_POSTFIELDS.md`
- Purpose: Provide pointer to POST/MQTT payload without copying.
- Key config: `CURLOPT_POSTFIELDS`, optional `CURLOPT_POSTFIELDSIZE(_LARGE)`.
- Integration/risks/study: Caller must keep buffer alive until transfer end; use `COPYPOSTFIELDS` for copy semantics.

### `CURLOPT_POSTFIELDSIZE.md`
- Purpose: Explicit POST data length (`long`) to avoid `strlen` and allow binary.
- Key config: `CURLOPT_POSTFIELDSIZE` (`-1` auto/stream semantics).
- Integration/risks/study: Required for binary/null bytes and precise framing; use `_LARGE` above 2GB.

### `CURLOPT_POSTFIELDSIZE_LARGE.md`
- Purpose: Large-size POST length (`curl_off_t`) for static payloads.
- Key config: `CURLOPT_POSTFIELDSIZE_LARGE`.
- Integration/risks/study: Same binary/explicit-length semantics as small variant, without 2GB limit.

