# Research: sources/base-system/curl/docs/libcurl/opts/CURLOPT_SERVER_RESPONSE_TIMEOUT_MS.md

Source group: `group-001327-3e4a3c022e31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_POSTQUOTE.md`
- **Purpose:** Run FTP/SFTP commands after transfer success.
- **Important symbols/config:** `CURLOPT_POSTQUOTE`, `struct curl_slist`; list lifetime must outlive transfer; `NULL` disables.
- **Dependencies/integration:** Works with `CURLOPT_QUOTE`/`CURLOPT_PREQUOTE`; used for post-transfer remote file ops (e.g., rename).
- **Risks/study notes:** Commands run only if no transfer error; libcurl does not parse commands; bad command sequencing can desync server state.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_POSTREDIR.md`
- **Purpose:** Control whether POST stays POST across HTTP `301/302/303` redirects.
- **Important symbols/config:** `CURLOPT_POSTREDIR`, `CURL_REDIR_POST_301/_302/_303/_ALL`; meaningful only with `CURLOPT_FOLLOWLOCATION`.
- **Dependencies/integration:** Applies to real POST setup (`CURLOPT_POST`, `CURLOPT_MIMEPOST`, etc.), not mere `CURLOPT_CUSTOMREQUEST`.
- **Risks/study notes:** Browser-default behavior converts to GET; preserving POST can be required but can also repeat side-effecting operations.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PREQUOTE.md`
- **Purpose:** Send FTP commands before transfer (after transfer type is set).
- **Important symbols/config:** `CURLOPT_PREQUOTE`, `curl_slist`; `NULL` disables.
- **Dependencies/integration:** FTP-only; unlike `CURLOPT_QUOTE`/`CURLOPT_POSTQUOTE`, no SFTP support.
- **Risks/study notes:** libcurl does not copy list; incorrect pre-commands can break later transfer assumptions.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PREREQDATA.md`
- **Purpose:** Provide user pointer to pre-request callback.
- **Important symbols/config:** `CURLOPT_PREREQDATA` pointer passed to `CURLOPT_PREREQFUNCTION`.
- **Dependencies/integration:** Context carrier for connection metadata decisions before request send.
- **Risks/study notes:** Keep pointed data valid for callback lifetime.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PREREQFUNCTION.md`
- **Purpose:** Callback after connection setup/reuse, before request is sent.
- **Important symbols/config:** `CURLOPT_PREREQFUNCTION`; returns `CURL_PREREQFUNC_OK` or `CURL_PREREQFUNC_ABORT`.
- **Dependencies/integration:** Can run multiple times on redirects; gets remote/local IP+port and `CURLOPT_PREREQDATA`.
- **Risks/study notes:** Aborting returns `CURLE_ABORTED_BY_CALLBACK`; callback must be fast/non-blocking.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PRE_PROXY.md`
- **Purpose:** Configure a SOCKS pre-proxy hop before the main proxy.
- **Important symbols/config:** `CURLOPT_PRE_PROXY`; schemes `socks4/socks4a/socks5/socks5h`; empty string disables.
- **Dependencies/integration:** Chained with `CURLOPT_PROXY`; useful in multi-hop proxy topologies.
- **Risks/study notes:** Default SOCKS4 if scheme omitted; specify port explicitly to avoid ambiguous deployments.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PRIVATE.md`
- **Purpose:** Attach opaque app pointer to easy handle.
- **Important symbols/config:** `CURLOPT_PRIVATE`; retrieve via `CURLINFO_PRIVATE`.
- **Dependencies/integration:** Common for request correlation in multi-handle/event-driven apps.
- **Risks/study notes:** libcurl never manages pointed object lifetime.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PROGRESSDATA.md`
- **Purpose:** User pointer for legacy progress callback.
- **Important symbols/config:** `CURLOPT_PROGRESSDATA` for `CURLOPT_PROGRESSFUNCTION`.
- **Dependencies/integration:** Pair with progress meter hooks.
- **Risks/study notes:** Prefer newer `CURLOPT_XFERINFOFUNCTION` path.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PROGRESSFUNCTION.md`
- **Purpose:** Legacy transfer progress callback.
- **Important symbols/config:** `CURLOPT_PROGRESSFUNCTION`; requires `CURLOPT_NOPROGRESS=0`; returns `1` to abort.
- **Dependencies/integration:** Superseded by `CURLOPT_XFERINFOFUNCTION`.
- **Risks/study notes:** Deprecated; unknown totals may be zero early; not called during multi idle unless transfer-driving API is called.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PROTOCOLS.md`
- **Purpose:** Bitmask allowlist of protocols for initial URL.
- **Important symbols/config:** `CURLOPT_PROTOCOLS`, `CURLPROTO_*`.
- **Dependencies/integration:** Security control; interacts with redirect protocol controls.
- **Risks/study notes:** Deprecated (use `_STR`); `CURLPROTO_ALL` no longer future-proof.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PROTOCOLS_STR.md`
- **Purpose:** String-based protocol allowlist for transfers.
- **Important symbols/config:** `CURLOPT_PROTOCOLS_STR`, comma-separated schemes, optional `ALL`.
- **Dependencies/integration:** Preferred over bitmask; pairs with `CURLOPT_REDIR_PROTOCOLS_STR`.
- **Risks/study notes:** Invalid/empty spec errors out; `ALL` may enable future protocols unexpectedly.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PROXY.md`
- **Purpose:** Set proxy endpoint and type.
- **Important symbols/config:** `CURLOPT_PROXY`; supports `http/https/socks*` schemes; empty string explicitly disables.
- **Dependencies/integration:** Interacts with `CURLOPT_PROXYTYPE`, auth options, tunneling, env vars.
- **Risks/study notes:** FTP-over-HTTP proxy changes semantics; some FTP options require `CURLOPT_HTTPPROXYTUNNEL`.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PROXYAUTH.md`
- **Purpose:** Choose HTTP proxy auth methods.
- **Important symbols/config:** `CURLOPT_PROXYAUTH`, `CURLAUTH_*`.
- **Dependencies/integration:** Credentials set via `CURLOPT_PROXYUSERPWD` or username/password split options.
- **Risks/study notes:** Multiple methods may trigger extra round trips for negotiation.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PROXYHEADER.md`
- **Purpose:** Set headers sent to proxy-facing HTTP request.
- **Important symbols/config:** `CURLOPT_PROXYHEADER`, `curl_slist`.
- **Dependencies/integration:** Complements `CURLOPT_HTTPHEADER` with proxy-only header channel.
- **Risks/study notes:** Do not include request line; list must persist through transfer.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PROXYPASSWORD.md`
- **Purpose:** Set proxy auth password.
- **Important symbols/config:** `CURLOPT_PROXYPASSWORD`; use with `CURLOPT_PROXYUSERNAME`.
- **Dependencies/integration:** Alternative to combined `CURLOPT_PROXYUSERPWD`.
- **Risks/study notes:** Last set wins; clear with `NULL`.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PROXYPORT.md`
- **Purpose:** Set proxy port separately from proxy URL.
- **Important symbols/config:** `CURLOPT_PROXYPORT` (long; effective 16-bit port).
- **Dependencies/integration:** Overridden by port in `CURLOPT_PROXY` string.
- **Risks/study notes:** Discouraged; prefer explicit `host:port` in proxy URL.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PROXYTYPE.md`
- **Purpose:** Force proxy protocol type.
- **Important symbols/config:** `CURLOPT_PROXYTYPE`, `CURLPROXY_*`.
- **Dependencies/integration:** Usually redundant when proxy URL has scheme.
- **Risks/study notes:** Backend/version constraints for HTTPS/HTTPS2 proxy modes.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PROXYUSERNAME.md`
- **Purpose:** Set proxy auth username.
- **Important symbols/config:** `CURLOPT_PROXYUSERNAME`; pair with `CURLOPT_PROXYPASSWORD`.
- **Dependencies/integration:** Split-credential path vs `CURLOPT_PROXYUSERPWD`.
- **Risks/study notes:** String copied internally; prior values overwritten.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PROXYUSERPWD.md`
- **Purpose:** Set `username:password` for proxy auth.
- **Important symbols/config:** `CURLOPT_PROXYUSERPWD`; URL-decoded before use.
- **Dependencies/integration:** Auth method separately chosen with `CURLOPT_PROXYAUTH`.
- **Risks/study notes:** Behavior differs from `CURLOPT_USERPWD`; escape reserved chars correctly (`%3A`, etc.).

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PROXY_CAINFO.md`
- **Purpose:** CA bundle file for HTTPS proxy cert verification.
- **Important symbols/config:** `CURLOPT_PROXY_CAINFO`.
- **Dependencies/integration:** Used with `CURLOPT_PROXY_SSL_VERIFYPEER/VERIFYHOST`.
- **Risks/study notes:** Backend support varies; ignored if backend cannot use cert files.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PROXY_CAINFO_BLOB.md`
- **Purpose:** In-memory CA bundle for HTTPS proxy verification.
- **Important symbols/config:** `CURLOPT_PROXY_CAINFO_BLOB`, `struct curl_blob`, `CURL_BLOB_COPY`.
- **Dependencies/integration:** Overrides file-based `CURLOPT_PROXY_CAINFO`.
- **Risks/study notes:** Backend-limited support; ensure PEM formatting.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PROXY_CAPATH.md`
- **Purpose:** Directory of CA certs for HTTPS proxy verification.
- **Important symbols/config:** `CURLOPT_PROXY_CAPATH`.
- **Dependencies/integration:** OpenSSL needs rehashed dir (`c_rehash`).
- **Risks/study notes:** Not available on all backends; returns backend-specific not-built-in errors.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PROXY_CRLFILE.md`
- **Purpose:** CRL file for HTTPS proxy cert revocation checks.
- **Important symbols/config:** `CURLOPT_PROXY_CRLFILE`; `CURLE_SSL_CRL_BADFILE` for load failure.
- **Dependencies/integration:** Meaningful with `CURLOPT_PROXY_SSL_VERIFYPEER`.
- **Risks/study notes:** Backend behavior differs (notably GnuTLS caveats).

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PROXY_ISSUERCERT.md`
- **Purpose:** Pin expected issuer CA cert for proxy cert chain.
- **Important symbols/config:** `CURLOPT_PROXY_ISSUERCERT`; mismatch can yield `CURLE_SSL_ISSUER_ERROR`.
- **Dependencies/integration:** Effective with proxy peer verification enabled.
- **Risks/study notes:** Useful in multi-branch PKI; false failures if chain expectations too strict.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PROXY_ISSUERCERT_BLOB.md`
- **Purpose:** In-memory issuer cert pinning for HTTPS proxy.
- **Important symbols/config:** `CURLOPT_PROXY_ISSUERCERT_BLOB`, `curl_blob`.
- **Dependencies/integration:** Alternative to file-based issuer cert option.
- **Risks/study notes:** Needs proper PEM and verification enabled for enforcement.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PROXY_KEYPASSWD.md`
- **Purpose:** Passphrase for proxy client private key.
- **Important symbols/config:** `CURLOPT_PROXY_KEYPASSWD`.
- **Dependencies/integration:** Used with `CURLOPT_PROXY_SSLKEY`.
- **Risks/study notes:** Secret handling required; clear/reset when reusing handles across contexts.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PROXY_PINNEDPUBLICKEY.md`
- **Purpose:** Public-key pinning for HTTPS proxy TLS identity.
- **Important symbols/config:** `CURLOPT_PROXY_PINNEDPUBLICKEY`; PEM/DER path or `sha256//...` list.
- **Dependencies/integration:** Independent hardening layer beyond CA trust.
- **Risks/study notes:** Mismatch fails with `CURLE_SSL_PINNEDPUBKEYNOTMATCH`; operational rotation needs planned dual pins.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PROXY_SERVICE_NAME.md`
- **Purpose:** Override auth service name used with proxy auth stacks.
- **Important symbols/config:** `CURLOPT_PROXY_SERVICE_NAME` (defaults `"HTTP"` or `"rcmd"`).
- **Dependencies/integration:** Relevant for Kerberos/GSSAPI ecosystems.
- **Risks/study notes:** Wrong service principal breaks enterprise auth.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PROXY_SSLCERT.md`
- **Purpose:** Client cert file for mutual TLS to HTTPS proxy.
- **Important symbols/config:** `CURLOPT_PROXY_SSLCERT`, default format `PEM`.
- **Dependencies/integration:** Often paired with `CURLOPT_PROXY_SSLKEY` and key passphrase.
- **Risks/study notes:** Confusing server-vs-proxy cert options is common misconfiguration.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PROXY_SSLCERTTYPE.md`
- **Purpose:** Declare proxy client certificate file format.
- **Important symbols/config:** `CURLOPT_PROXY_SSLCERTTYPE` (`PEM/DER/P12` backend-dependent).
- **Dependencies/integration:** Must match actual cert material and backend capabilities.
- **Risks/study notes:** Format/backend mismatch causes handshake/auth failures.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PROXY_SSLCERT_BLOB.md`
- **Purpose:** In-memory proxy client certificate.
- **Important symbols/config:** `CURLOPT_PROXY_SSLCERT_BLOB`, requires matching `CURLOPT_PROXY_SSLCERTTYPE`.
- **Dependencies/integration:** Alternative to disk file for secret delivery pipelines.
- **Risks/study notes:** Support limited (OpenSSL/Schannel); key material handling discipline required.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PROXY_SSLKEY.md`
- **Purpose:** Private key file for proxy client cert auth.
- **Important symbols/config:** `CURLOPT_PROXY_SSLKEY`, format via `CURLOPT_PROXY_SSLKEYTYPE`.
- **Dependencies/integration:** Pairs with proxy cert options.
- **Risks/study notes:** Ignored on Schannel (key in store/P12); can surprise cross-platform deployments.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PROXY_SSLKEYTYPE.md`
- **Purpose:** Format selector for proxy private key.
- **Important symbols/config:** `CURLOPT_PROXY_SSLKEYTYPE` (`PEM/DER/ENG/PROV`).
- **Dependencies/integration:** Needed for engine/provider-based key loading scenarios.
- **Risks/study notes:** Advanced modes (`ENG/PROV`) require backend/provider setup correctness.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PROXY_SSLKEY_BLOB.md`
- **Purpose:** In-memory proxy private key.
- **Important symbols/config:** `CURLOPT_PROXY_SSLKEY_BLOB`, `curl_blob`, key type via `CURLOPT_PROXY_SSLKEYTYPE`.
- **Dependencies/integration:** Complements proxy cert blob workflows.
- **Risks/study notes:** OpenSSL-only; keep memory lifecycle and zeroization in mind.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PROXY_SSLVERSION.md`
- **Purpose:** Set TLS version floor/ceiling for HTTPS proxy connection.
- **Important symbols/config:** `CURLOPT_PROXY_SSLVERSION`, `CURL_SSLVERSION_*` (+ `MAX_*`).
- **Dependencies/integration:** Separate from server TLS version option.
- **Risks/study notes:** Over-constraining versions can break compatibility; under-constraining weakens posture.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PROXY_SSL_CIPHER_LIST.md`
- **Purpose:** Restrict TLS<=1.2 ciphers for HTTPS proxy.
- **Important symbols/config:** `CURLOPT_PROXY_SSL_CIPHER_LIST` (colon-separated suites/algorithms).
- **Dependencies/integration:** TLS1.3 handled by `CURLOPT_PROXY_TLS13_CIPHERS`.
- **Risks/study notes:** Syntax/backend differences (Schannel algorithms vs suites); unsupported backends may return not-built-in.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PROXY_SSL_OPTIONS.md`
- **Purpose:** Bitmask for proxy TLS behavior toggles.
- **Important symbols/config:** `CURLOPT_PROXY_SSL_OPTIONS`, `CURLSSLOPT_*`.
- **Dependencies/integration:** Proxy-scoped counterpart of `CURLOPT_SSL_OPTIONS`.
- **Risks/study notes:** Some bits explicitly weaken security (`ALLOW_BEAST`, revoke bypass flags).

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PROXY_SSL_VERIFYHOST.md`
- **Purpose:** Verify proxy cert hostname/SAN against proxy host.
- **Important symbols/config:** `CURLOPT_PROXY_SSL_VERIFYHOST` (strict value `2`).
- **Dependencies/integration:** Complementary to peer signature verification.
- **Risks/study notes:** `0` disables identity check (MITM risk); historical `1` behavior changed across versions.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PROXY_SSL_VERIFYPEER.md`
- **Purpose:** Verify proxy cert chain authenticity.
- **Important symbols/config:** `CURLOPT_PROXY_SSL_VERIFYPEER` (default `1`).
- **Dependencies/integration:** Uses proxy CA settings; separate from host-name verification option.
- **Risks/study notes:** Disabling undermines transport trust even if encrypted.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PROXY_TLS13_CIPHERS.md`
- **Purpose:** Restrict TLS 1.3 cipher suites for proxy TLS.
- **Important symbols/config:** `CURLOPT_PROXY_TLS13_CIPHERS`.
- **Dependencies/integration:** Complements `CURLOPT_PROXY_SSL_CIPHER_LIST` for pre-1.3.
- **Risks/study notes:** Backend/version dependent behavior changed over time.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PROXY_TLSAUTH_PASSWORD.md`
- **Purpose:** Password for proxy TLS auth (e.g., SRP).
- **Important symbols/config:** `CURLOPT_PROXY_TLSAUTH_PASSWORD`.
- **Dependencies/integration:** Requires `CURLOPT_PROXY_TLSAUTH_TYPE` and username.
- **Risks/study notes:** Secret lifecycle and handle reuse hygiene matter.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PROXY_TLSAUTH_TYPE.md`
- **Purpose:** Select TLS auth method for HTTPS proxy.
- **Important symbols/config:** `CURLOPT_PROXY_TLSAUTH_TYPE`, supported value `"SRP"`.
- **Dependencies/integration:** Needs paired proxy TLS auth username/password.
- **Risks/study notes:** Very niche; backend support limited (OpenSSL/GnuTLS).

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PROXY_TLSAUTH_USERNAME.md`
- **Purpose:** Username for proxy TLS auth.
- **Important symbols/config:** `CURLOPT_PROXY_TLSAUTH_USERNAME`.
- **Dependencies/integration:** Requires type and password options.
- **Risks/study notes:** Mispaired credentials manifest as handshake/auth failures.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PROXY_TRANSFER_MODE.md`
- **Purpose:** Force FTP ASCII/Binary mode marker when FTP is tunneled via HTTP proxy.
- **Important symbols/config:** `CURLOPT_PROXY_TRANSFER_MODE` with `CURLOPT_TRANSFERTEXT`.
- **Dependencies/integration:** Relevant only for FTP-over-HTTP-proxy path.
- **Risks/study notes:** Proxy support is inconsistent; feature is niche and fragile.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_PUT.md`
- **Purpose:** Legacy switch to make HTTP PUT uploads.
- **Important symbols/config:** `CURLOPT_PUT` (deprecated).
- **Dependencies/integration:** Replaced by `CURLOPT_UPLOAD` + read callbacks/sizes.
- **Risks/study notes:** Prefer modern API to avoid stale semantics.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_QUICK_EXIT.md`
- **Purpose:** Trade cleanup completeness for faster process exit after timeout recovery.
- **Important symbols/config:** `CURLOPT_QUICK_EXIT=1`.
- **Dependencies/integration:** Intended for apps about to call `exit()`.
- **Risks/study notes:** Can leak short-lived resources (e.g., resolver threads).

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_QUOTE.md`
- **Purpose:** Send FTP/SFTP commands before transfer/request logic.
- **Important symbols/config:** `CURLOPT_QUOTE`, `curl_slist`, FTP `*` prefix to ignore command failure.
- **Dependencies/integration:** Works with pre/post quote family; includes SFTP command vocabulary.
- **Risks/study notes:** libcurl does not track state changes caused by quote commands; can desynchronize path/state assumptions.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_RANDOM_FILE.md`
- **Purpose:** Former entropy-file setting.
- **Important symbols/config:** `CURLOPT_RANDOM_FILE` is deprecated/no-op.
- **Dependencies/integration:** None in modern libcurl.
- **Risks/study notes:** Remove usage in maintained code.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_RANGE.md`
- **Purpose:** Request partial content ranges.
- **Important symbols/config:** `CURLOPT_RANGE` string formats vary by protocol (HTTP byte ranges, RTSP NPT/UTC/SMPTE).
- **Dependencies/integration:** Alternative/complement to resume options.
- **Risks/study notes:** Servers may ignore HTTP range; multipart responses require caller-side parsing.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_READDATA.md`
- **Purpose:** Userdata for read callback, or `FILE*` for default reader.
- **Important symbols/config:** `CURLOPT_READDATA`.
- **Dependencies/integration:** Pair with `CURLOPT_READFUNCTION`; default is `stdin`.
- **Risks/study notes:** On Windows DLL use custom read callback to avoid `FILE*` ABI issues.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_READFUNCTION.md`
- **Purpose:** Supply upload/read callback.
- **Important symbols/config:** `CURLOPT_READFUNCTION`; return byte count, `0` EOF, `CURL_READFUNC_ABORT/PAUSE`.
- **Dependencies/integration:** Uses `CURLOPT_READDATA`; cooperates with seek/redirect rewind logic.
- **Risks/study notes:** Premature `0` can stall server expecting declared bytes; TFTP requires exact packet sizing behavior.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_REDIR_PROTOCOLS.md`
- **Purpose:** Bitmask allowlist for redirect target protocols.
- **Important symbols/config:** `CURLOPT_REDIR_PROTOCOLS`, `CURLPROTO_*`.
- **Dependencies/integration:** Active only with `CURLOPT_FOLLOWLOCATION`; bounded by global protocol allowlist.
- **Risks/study notes:** Deprecated; use string variant for complete protocol coverage.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_REDIR_PROTOCOLS_STR.md`
- **Purpose:** String allowlist for redirect target protocols.
- **Important symbols/config:** `CURLOPT_REDIR_PROTOCOLS_STR`, comma-separated schemes.
- **Dependencies/integration:** Preferred redirect hardening control with follow-location enabled.
- **Risks/study notes:** `ALL` has forward-compat security implications.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_REFERER.md`
- **Purpose:** Set HTTP `Referer` header.
- **Important symbols/config:** `CURLOPT_REFERER`.
- **Dependencies/integration:** Can be replaced by custom header management.
- **Risks/study notes:** Privacy-sensitive field; avoid leaking internal URLs.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_REQUEST_TARGET.md`
- **Purpose:** Override HTTP request target (path component) verbatim.
- **Important symbols/config:** `CURLOPT_REQUEST_TARGET`.
- **Dependencies/integration:** Useful for special targets like `OPTIONS *`.
- **Risks/study notes:** No sanitization; unsafe strings can produce malformed or dangerous requests.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_RESOLVE.md`
- **Purpose:** Inject static DNS entries into libcurl DNS cache.
- **Important symbols/config:** `CURLOPT_RESOLVE` entries: `HOST:PORT:ADDR`, `+` timed entries, `-HOST:PORT` removals, wildcard `*`.
- **Dependencies/integration:** Works with redirects and normal resolution pipeline; respects `CURLOPT_IPRESOLVE`.
- **Risks/study notes:** High-impact routing override; stale or incorrect mappings can silently redirect traffic.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_RESOLVER_START_DATA.md`
- **Purpose:** User pointer for resolver-start callback.
- **Important symbols/config:** `CURLOPT_RESOLVER_START_DATA`.
- **Dependencies/integration:** Passed to `CURLOPT_RESOLVER_START_FUNCTION`.
- **Risks/study notes:** Keep context lifetime valid.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_RESOLVER_START_FUNCTION.md`
- **Purpose:** Hook before DNS resolve starts.
- **Important symbols/config:** `CURLOPT_RESOLVER_START_FUNCTION`; non-zero return fails resolve.
- **Dependencies/integration:** Exposes backend resolver state (notably c-ares channel).
- **Risks/study notes:** Backend-specific assumptions reduce portability.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_RESUME_FROM.md`
- **Purpose:** Resume transfer from byte offset (long).
- **Important symbols/config:** `CURLOPT_RESUME_FROM`; `-1` FTP upload append-from-end behavior.
- **Dependencies/integration:** Often combined with upload and infile-size options.
- **Risks/study notes:** 2GB limit on some platforms; use `_LARGE` for large offsets.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_RESUME_FROM_LARGE.md`
- **Purpose:** Resume transfer from `curl_off_t` offset.
- **Important symbols/config:** `CURLOPT_RESUME_FROM_LARGE`.
- **Dependencies/integration:** Large-file safe counterpart to `CURLOPT_RESUME_FROM`.
- **Risks/study notes:** Resume semantics differ by protocol and direction (download vs FTP upload append).

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_RTSP_CLIENT_CSEQ.md`
- **Purpose:** Set outgoing RTSP CSeq baseline.
- **Important symbols/config:** `CURLOPT_RTSP_CLIENT_CSEQ`.
- **Dependencies/integration:** For resumed/interrupted RTSP sessions.
- **Risks/study notes:** Incorrect sequence handling can desync RTSP dialog state.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_RTSP_REQUEST.md`
- **Purpose:** Choose RTSP method (`OPTIONS`, `DESCRIBE`, `SETUP`, `PLAY`, etc.).
- **Important symbols/config:** `CURLOPT_RTSP_REQUEST`, `CURL_RTSPREQ_*`.
- **Dependencies/integration:** Tightly coupled with `CURLOPT_RTSP_SESSION_ID`, `CURLOPT_RTSP_TRANSPORT`, `CURLOPT_RANGE`.
- **Risks/study notes:** Method-specific preconditions (session id, content headers/sizes) must be respected.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_RTSP_SERVER_CSEQ.md`
- **Purpose:** Set expected server-to-client CSeq.
- **Important symbols/config:** `CURLOPT_RTSP_SERVER_CSEQ`.
- **Dependencies/integration:** Intended for server-initiated requests.
- **Risks/study notes:** Document says server-request listening is unimplemented; practical effect limited.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_RTSP_SESSION_ID.md`
- **Purpose:** Set/lock RTSP session ID.
- **Important symbols/config:** `CURLOPT_RTSP_SESSION_ID`; mismatch causes `CURLE_RTSP_SESSION_ERROR`.
- **Dependencies/integration:** Enables session resume and strict session continuity.
- **Risks/study notes:** Reused handles across origins require explicit clear/reset to avoid session bleed.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_RTSP_STREAM_URI.md`
- **Purpose:** Set RTSP stream URI used in request line/header.
- **Important symbols/config:** `CURLOPT_RTSP_STREAM_URI`; distinct from `CURLOPT_URL` connection endpoint.
- **Dependencies/integration:** Supports multi-stream control within one RTSP server/session.
- **Risks/study notes:** Misunderstanding URL vs stream URI causes routing/request mismatch.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_RTSP_TRANSPORT.md`
- **Purpose:** Set RTSP `Transport:` header (especially for `SETUP`).
- **Important symbols/config:** `CURLOPT_RTSP_TRANSPORT`.
- **Dependencies/integration:** Required before `CURL_RTSPREQ_SETUP` in many flows.
- **Risks/study notes:** Invalid transport syntax breaks session setup.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SASL_AUTHZID.md`
- **Purpose:** Set SASL authorization identity (`authzid`) for IMAP PLAIN auth.
- **Important symbols/config:** `CURLOPT_SASL_AUTHZID`.
- **Dependencies/integration:** Works with username/password (`authcid`) credentials.
- **Risks/study notes:** Server-dependent semantics; can grant delegated mailbox access if allowed.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SASL_IR.md`
- **Purpose:** Send SASL initial response in first auth packet.
- **Important symbols/config:** `CURLOPT_SASL_IR=1`.
- **Dependencies/integration:** Applies to listed mechanisms (LOGIN/PLAIN/GSSAPI/NTLM/OAuth2).
- **Risks/study notes:** Primarily latency optimization; IMAP can auto-negotiate capability.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SEEKDATA.md`
- **Purpose:** User pointer for seek callback.
- **Important symbols/config:** `CURLOPT_SEEKDATA`.
- **Dependencies/integration:** Used by `CURLOPT_SEEKFUNCTION` for rewind/fast-forward support.
- **Risks/study notes:** Needed for robust retries/redirect replays on uploads.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SEEKFUNCTION.md`
- **Purpose:** Callback to seek input stream for resume/rewind.
- **Important symbols/config:** `CURLOPT_SEEKFUNCTION`; returns `CURL_SEEKFUNC_OK/FAIL/CANTSEEK`.
- **Dependencies/integration:** Helps avoid replay-by-read when re-sending bodies.
- **Risks/study notes:** Must handle `curl_off_t` safely; failed seek can break auth/redirect retries.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SERVER_RESPONSE_TIMEOUT.md`
- **Purpose:** Per-command server-response timeout (seconds) for command/response protocols.
- **Important symbols/config:** `CURLOPT_SERVER_RESPONSE_TIMEOUT`.
- **Dependencies/integration:** Use below global `CURLOPT_TIMEOUT` for layered timeout policy.
- **Risks/study notes:** Too low causes false failures on slow servers.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SERVER_RESPONSE_TIMEOUT_MS.md`
- **Purpose:** Millisecond variant of server-response timeout.
- **Important symbols/config:** `CURLOPT_SERVER_RESPONSE_TIMEOUT_MS`.
- **Dependencies/integration:** Fine-grained control for protocol responsiveness.
- **Risks/study notes:** Hard maximum documented; coordinate with total timeout.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SERVICE_NAME.md`
- **Purpose:** Override service name for Kerberos/SPNEGO/DIGEST-MD5 auth.
- **Important symbols/config:** `CURLOPT_SERVICE_NAME`.
- **Dependencies/integration:** Protocol-specific defaults (`ftp`, `HTTP`, `imap`, etc.).
- **Risks/study notes:** Wrong service principal leads to auth negotiation failure.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SHARE.md`
- **Purpose:** Attach share handle for shared cookies/DNS/etc between easy handles.
- **Important symbols/config:** `CURLOPT_SHARE`, `curl_share_init`, `CURLSHOPT_SHARE`.
- **Dependencies/integration:** Multi-handle/threaded apps must provide locking callbacks.
- **Risks/study notes:** Changing share object mid-transfer is discouraged/undefined.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SOCKOPTDATA.md`
- **Purpose:** User pointer passed to socket-option callback.
- **Important symbols/config:** `CURLOPT_SOCKOPTDATA`.
- **Dependencies/integration:** Paired with `CURLOPT_SOCKOPTFUNCTION`.
- **Risks/study notes:** Keep pointer thread-safe for concurrent connection setup.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SOCKOPTFUNCTION.md`
- **Purpose:** Hook to set socket options before connect.
- **Important symbols/config:** `CURLOPT_SOCKOPTFUNCTION`, returns `CURL_SOCKOPT_OK/ERROR/ALREADY_CONNECTED`.
- **Dependencies/integration:** Works with `CURLOPT_OPENSOCKETFUNCTION` for custom sockets.
- **Risks/study notes:** Returning error aborts connect; `ALREADY_CONNECTED` only valid for specific purpose.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SOCKS5_AUTH.md`
- **Purpose:** Allowlist SOCKS5 auth methods.
- **Important symbols/config:** `CURLOPT_SOCKS5_AUTH`, `CURLAUTH_BASIC/GSSAPI/NONE`.
- **Dependencies/integration:** Credentials via proxy credential options.
- **Risks/study notes:** Marked as access property; connection reuse may occur across differing method settings.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SOCKS5_GSSAPI_NEC.md`
- **Purpose:** Enable non-standard unprotected GSSAPI protection-mode negotiation for NEC compatibility.
- **Important symbols/config:** `CURLOPT_SOCKS5_GSSAPI_NEC`.
- **Dependencies/integration:** SOCKS5 + GSSAPI-specific interop knob.
- **Risks/study notes:** Loosens RFC-conformant protection; use only when required.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SOCKS5_GSSAPI_SERVICE.md`
- **Purpose:** Legacy SOCKS5 GSSAPI service-name override.
- **Important symbols/config:** `CURLOPT_SOCKS5_GSSAPI_SERVICE` (deprecated).
- **Dependencies/integration:** Replaced by `CURLOPT_PROXY_SERVICE_NAME`.
- **Risks/study notes:** Prefer modern option for consistency.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SSH_AUTH_TYPES.md`
- **Purpose:** Select allowed SSH auth mechanisms for SCP/SFTP.
- **Important symbols/config:** `CURLOPT_SSH_AUTH_TYPES`, `CURLSSH_AUTH_*`, `CURLSSH_AUTH_ANY`.
- **Dependencies/integration:** Interacts with key files, agent, and password settings.
- **Risks/study notes:** Restrictive masks can block viable auth fallback.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SSH_COMPRESSION.md`
- **Purpose:** Request SSH transport compression.
- **Important symbols/config:** `CURLOPT_SSH_COMPRESSION`.
- **Dependencies/integration:** Applies to SCP/SFTP handshake.
- **Risks/study notes:** It is a request, not guaranteed; CPU/bandwidth trade-off depends on workload.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SSH_HOSTKEYDATA.md`
- **Purpose:** User pointer for SSH host-key callback.
- **Important symbols/config:** `CURLOPT_SSH_HOSTKEYDATA`.
- **Dependencies/integration:** Used by `CURLOPT_SSH_HOSTKEYFUNCTION`.
- **Risks/study notes:** Only with libssh2 backend.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SSH_HOSTKEYFUNCTION.md`
- **Purpose:** Callback-based SSH host key verification.
- **Important symbols/config:** `CURLOPT_SSH_HOSTKEYFUNCTION`, returns `CURLKHMATCH_OK/MISMATCH`.
- **Dependencies/integration:** Overrides `CURLOPT_SSH_KNOWNHOSTS` path.
- **Risks/study notes:** Connection reuse may bypass callback after first vetting; enforce policy accordingly.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SSH_HOST_PUBLIC_KEY_MD5.md`
- **Purpose:** Pin SSH host key via MD5 fingerprint.
- **Important symbols/config:** `CURLOPT_SSH_HOST_PUBLIC_KEY_MD5`.
- **Dependencies/integration:** Alternative to known_hosts/callback verification.
- **Risks/study notes:** MD5 is weak; docs recommend SHA256 option.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SSH_HOST_PUBLIC_KEY_SHA256.md`
- **Purpose:** Pin SSH host key via Base64 SHA256 fingerprint.
- **Important symbols/config:** `CURLOPT_SSH_HOST_PUBLIC_KEY_SHA256`.
- **Dependencies/integration:** Stronger direct pinning path.
- **Risks/study notes:** Only applied on new connections; reused vetted connections skip re-check.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SSH_KEYDATA.md`
- **Purpose:** User pointer for known-host decision callback.
- **Important symbols/config:** `CURLOPT_SSH_KEYDATA`.
- **Dependencies/integration:** Passed to `CURLOPT_SSH_KEYFUNCTION`.
- **Risks/study notes:** Keep callback context stable during transfer.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SSH_KEYFUNCTION.md`
- **Purpose:** App callback to decide known-host match handling.
- **Important symbols/config:** `CURLOPT_SSH_KEYFUNCTION`; returns `CURLKHSTAT_*`.
- **Dependencies/integration:** Active only with `CURLOPT_SSH_KNOWNHOSTS`.
- **Risks/study notes:** File update modes replace whole known_hosts file; permissions and concurrency matter.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SSH_KNOWNHOSTS.md`
- **Purpose:** Path to OpenSSH-format known_hosts file.
- **Important symbols/config:** `CURLOPT_SSH_KNOWNHOSTS`.
- **Dependencies/integration:** Baseline host authenticity control for SCP/SFTP; customizable with key callback.
- **Risks/study notes:** Applied only on new connections; reused connections keep earlier verification decisions.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SSH_PRIVATE_KEYFILE.md`
- **Purpose:** Private key file for SSH auth.
- **Important symbols/config:** `CURLOPT_SSH_PRIVATE_KEYFILE`; passphrase via `CURLOPT_KEYPASSWD`.
- **Dependencies/integration:** SSH library may derive public key from it.
- **Risks/study notes:** Default path assumptions (`$HOME/.ssh/...`) can fail in restricted runtime environments.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SSH_PUBLIC_KEYFILE.md`
- **Purpose:** Public key file for SSH auth.
- **Important symbols/config:** `CURLOPT_SSH_PUBLIC_KEYFILE`; `NULL`/empty can force derive-from-private-key path.
- **Dependencies/integration:** Supports key-based SCP/SFTP auth flows.
- **Risks/study notes:** If derivation fails and no public key provided, auth fails.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SSLCERT.md`
- **Purpose:** Client certificate file/path for TLS auth to origin server.
- **Important symbols/config:** `CURLOPT_SSLCERT`; format set by `CURLOPT_SSLCERTTYPE`; Schannel store-path syntax supported.
- **Dependencies/integration:** Usually paired with `CURLOPT_SSLKEY` and `CURLOPT_KEYPASSWD`.
- **Risks/study notes:** Platform/backend-specific cert source differences are a common portability trap.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SSLCERTTYPE.md`
- **Purpose:** Declare format of client certificate.
- **Important symbols/config:** `CURLOPT_SSLCERTTYPE` (`PEM/DER/P12` with backend caveats).
- **Dependencies/integration:** Must align with cert source (file/blob/store) and TLS backend.
- **Risks/study notes:** Wrong type silently causes auth/handshake failures.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SSLCERT_BLOB.md`
- **Purpose:** In-memory client certificate for origin TLS.
- **Important symbols/config:** `CURLOPT_SSLCERT_BLOB`, `curl_blob`, `CURL_BLOB_COPY`.
- **Dependencies/integration:** Alternative to `CURLOPT_SSLCERT` file path.
- **Risks/study notes:** Backend support differs; protect in-memory keying material lifecycle.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SSLENGINE.md`
- **Purpose:** Select OpenSSL engine/provider for key operations.
- **Important symbols/config:** `CURLOPT_SSLENGINE` (optionally `name:property` for provider properties).
- **Dependencies/integration:** Advanced crypto integration with OpenSSL 1 engines / OpenSSL 3 providers.
- **Risks/study notes:** Fails if backend not OpenSSL or engine/provider unavailable.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SSLENGINE_DEFAULT.md`
- **Purpose:** Mark chosen engine/provider as default for asymmetric crypto.
- **Important symbols/config:** `CURLOPT_SSLENGINE_DEFAULT`.
- **Dependencies/integration:** Requires prior successful `CURLOPT_SSLENGINE`.
- **Risks/study notes:** No effect if engine not configured; backend-limited option.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SSLKEY.md`
- **Purpose:** Private key file for client TLS cert.
- **Important symbols/config:** `CURLOPT_SSLKEY`; format via `CURLOPT_SSLKEYTYPE`.
- **Dependencies/integration:** Paired with `CURLOPT_SSLCERT`; ignored by Schannel key-store model.
- **Risks/study notes:** Handle reuse across requests with different certs needs explicit resets.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SSLKEYTYPE.md`
- **Purpose:** Set private key format / source mode.
- **Important symbols/config:** `CURLOPT_SSLKEYTYPE` (`PEM/DER/ENG/PROV`).
- **Dependencies/integration:** `ENG` needs `CURLOPT_SSLENGINE`; `PROV` uses provider key identifiers.
- **Risks/study notes:** `DER` unsupported with OpenSSL; advanced modes raise deployment complexity.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SSLKEY_BLOB.md`
- **Purpose:** In-memory private key for client TLS cert.
- **Important symbols/config:** `CURLOPT_SSLKEY_BLOB`, `curl_blob`.
- **Dependencies/integration:** Blob-based alternative to file key loading.
- **Risks/study notes:** Backend-limited; ensure key format set correctly.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SSLVERSION.md`
- **Purpose:** Set TLS/SSL protocol version constraints for origin connections.
- **Important symbols/config:** `CURLOPT_SSLVERSION`, `CURL_SSLVERSION_*`, `MAX_*`.
- **Dependencies/integration:** Core transport hardening/compatibility control.
- **Risks/study notes:** Deprecated SSLv2/SSLv3 refused; version semantics have evolved by backend/version.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SSL_CIPHER_LIST.md`
- **Purpose:** Restrict TLS<=1.2 cipher suites.
- **Important symbols/config:** `CURLOPT_SSL_CIPHER_LIST`.
- **Dependencies/integration:** TLS1.3 handled separately via `CURLOPT_TLS13_CIPHERS`.
- **Risks/study notes:** Syntax differs by backend (notably GnuTLS priority strings, Schannel algorithm mapping).

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SSL_CTX_DATA.md`
- **Purpose:** User pointer for SSL context callback.
- **Important symbols/config:** `CURLOPT_SSL_CTX_DATA`.
- **Dependencies/integration:** Consumed by `CURLOPT_SSL_CTX_FUNCTION`.
- **Risks/study notes:** Context data must match backend-specific callback logic.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SSL_CTX_FUNCTION.md`
- **Purpose:** Last-chance callback to modify SSL context before handshake.
- **Important symbols/config:** `CURLOPT_SSL_CTX_FUNCTION`, backend context pointer type differs.
- **Dependencies/integration:** Powerful hook for custom trust/validation behavior.
- **Risks/study notes:** Can create hidden connection-reuse hazards; may need `CURLOPT_FORBID_REUSE` to avoid policy leakage.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SSL_EC_CURVES.md`
- **Purpose:** Set supported EC curves list for key exchange.
- **Important symbols/config:** `CURLOPT_SSL_EC_CURVES` colon-delimited list.
- **Dependencies/integration:** TLS handshake tuning for compatibility/performance/security.
- **Risks/study notes:** Overly narrow curve lists can break connections with strict peers.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SSL_ENABLE_ALPN.md`
- **Purpose:** Enable/disable ALPN during TLS handshake.
- **Important symbols/config:** `CURLOPT_SSL_ENABLE_ALPN` (default enabled).
- **Dependencies/integration:** Influences HTTP/2 negotiation.
- **Risks/study notes:** Disabling may force older protocol behavior and performance regressions.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SSL_ENABLE_NPN.md`
- **Purpose:** Legacy NPN toggle.
- **Important symbols/config:** `CURLOPT_SSL_ENABLE_NPN` (deprecated, no functional effect).
- **Dependencies/integration:** Historical HTTP/2 negotiation mechanism.
- **Risks/study notes:** Remove from modern configs; dead setting increases confusion.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SSL_FALSESTART.md`
- **Purpose:** Request TLS False Start behavior.
- **Important symbols/config:** `CURLOPT_SSL_FALSESTART`.
- **Dependencies/integration:** Latency optimization concept during full handshakes.
- **Risks/study notes:** Deprecated; backend availability listed as none.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SSL_OPTIONS.md`
- **Purpose:** Bitmask of origin TLS behavior/security toggles.
- **Important symbols/config:** `CURLOPT_SSL_OPTIONS`, `CURLSSLOPT_*` including `NATIVE_CA`, `EARLYDATA`, revoke controls.
- **Dependencies/integration:** Central policy layer across backend capabilities.
- **Risks/study notes:** Some options weaken security or alter trust-store semantics; backend-specific behavior must be audited.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SSL_SESSIONID_CACHE.md`
- **Purpose:** Enable/disable SSL session ID caching.
- **Important symbols/config:** `CURLOPT_SSL_SESSIONID_CACHE` default on.
- **Dependencies/integration:** Affects TLS resumption behavior/performance.
- **Risks/study notes:** Disable only for interop with broken peers; may increase handshake overhead.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SSL_SIGNATURE_ALGORITHMS.md`
- **Purpose:** Restrict TLS signature algorithms list.
- **Important symbols/config:** `CURLOPT_SSL_SIGNATURE_ALGORITHMS` colon-separated list.
- **Dependencies/integration:** Fine-grained handshake policy (OpenSSL/BoringSSL support).
- **Risks/study notes:** Misconfigured list can cause handshake failure with otherwise valid peers.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SSL_VERIFYHOST.md`
- **Purpose:** Verify server cert identity matches URL host/address.
- **Important symbols/config:** `CURLOPT_SSL_VERIFYHOST` (use `2`; `1` now treated same in modern versions).
- **Dependencies/integration:** Complement to CA signature validation (`CURLOPT_SSL_VERIFYPEER`).
- **Risks/study notes:** Disabling exposes MITM risk and can poison trusted metadata (HSTS/Alt-Svc).

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SSL_VERIFYPEER.md`
- **Purpose:** Verify server cert chain against trusted CA roots.
- **Important symbols/config:** `CURLOPT_SSL_VERIFYPEER` default enabled.
- **Dependencies/integration:** Uses `CURLOPT_CAINFO/CAPATH`; separate from hostname verification.
- **Risks/study notes:** Disabling trust validation makes encrypted channel unauthenticated.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_SSL_VERIFYSTATUS.md`
- **Purpose:** Require OCSP stapling status verification.
- **Important symbols/config:** `CURLOPT_SSL_VERIFYSTATUS`.
- **Dependencies/integration:** Works with OpenSSL/GnuTLS; supplements normal cert checks.
- **Risks/study notes:** Fails when server lacks stapling support; availability trade-off.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_STDERR.md`
- **Purpose:** Redirect verbose/progress output stream.
- **Important symbols/config:** `CURLOPT_STDERR` (`FILE*`).
- **Dependencies/integration:** Alternative to default `stderr`; related to verbose/debug options.
- **Risks/study notes:** Windows DLL `FILE*` ABI issue can crash; prefer debug callback there.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_STREAM_DEPENDS.md`
- **Purpose:** Set HTTP/2 stream dependency (non-exclusive).
- **Important symbols/config:** `CURLOPT_STREAM_DEPENDS` with another easy handle.
- **Dependencies/integration:** Effective only when both streams share same HTTP/2 connection.
- **Risks/study notes:** Self-dependency is invalid; priority semantics are advisory to server.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_STREAM_DEPENDS_E.md`
- **Purpose:** Set HTTP/2 stream dependency with exclusive bit.
- **Important symbols/config:** `CURLOPT_STREAM_DEPENDS_E`.
- **Dependencies/integration:** Advanced reprioritization behavior in RFC 7540 dependency tree.
- **Risks/study notes:** Same-connection requirement and handle coordination complexity.

### `sources/base-system/curl/docs/libcurl/opts/CURLOPT_STREAM_WEIGHT.md`
- **Purpose:** Assign HTTP/2 stream weight (1-256).
- **Important symbols/config:** `CURLOPT_STREAM_WEIGHT`, default `16`.
- **Dependencies/integration:** Matters only with concurrent multiplexed streams on same connection.
- **Risks/study notes:** Weighting is proportional and server-discretionary; mis-tuning can starve latency-sensitive streams.

