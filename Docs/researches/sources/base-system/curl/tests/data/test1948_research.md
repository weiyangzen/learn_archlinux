# Research: sources/base-system/curl/tests/data/test1948

Source group: `group-001382-1ed960afc684`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `test1562`
Purpose: verify secure-cookie lifecycle over HTTPS across sequential requests (set then expire). Symbols/config: `Set-Cookie` secure + expiry deletion, `-b`, explicit `Host`; Deps: `SSL`, `http+https` test servers. Integration role: guards cookie engine + header replacement behavior across multi-URL command. Risks: regression could leak expired secure cookies. Study: compare 1st/2nd/3rd request cookie presence.

### `test1563`
Purpose: ensure redirect to `gopher://` is blocked by default. Symbols/config: `-L`, `Location: gopher://...`, expected error `1`; Deps: HTTP server only. Integration role: protocol allowlist safety. Risks: unwanted cross-protocol redirects. Study: confirm only initial GET is sent.

### `test1564`
Purpose: multi API wakeup edge case with no easy handles. Symbols/config: feature `wakeup`, `lib%TESTNUMBER`; Deps: libcurl wakeup support. Integration role: event-loop correctness. Risks: deadlock/crash on empty multi handle wakeup. Study: behavior before poll.

### `test1565`
Purpose: wakeup from another thread while transfer active. Symbols/config: `wakeup`, `multi-threaded`, `lib%TESTNUMBER`; Deps: HTTP + thread/wakeup support. Integration role: cross-thread signaling correctness in multi API. Risks: races/hangs. Study: inter-thread timing robustness.

### `test1566`
Purpose: `--etag-compare` with `304` must not overwrite output file. Symbols/config: `If-None-Match` from etag file, preexisting output file; Deps: HTTP. Integration role: conditional request + local file preservation. Risks: data loss if output rewritten on not-modified. Study: verify file unchanged and header sent.

### `test1567`
Purpose: with `CURLOPT_CURLU` + followlocation, rerun transfer without re-setting URL. Symbols/config: redirect `302`, tool `lib%TESTNUMBER`; Deps: HTTP + URL API. Integration role: handle reuse semantics after redirects. Risks: stale/redirected URL sticking across reruns. Study: request sequence repeats original then redirect twice.

### `test1568`
Purpose: digest auth with custom `CURLOPT_PORT`. Symbols/config: `401` digest challenge then authenticated retry, feature `!SSPI crypto digest`; Deps: HTTP + digest backend. Integration role: auth state + host/port canonicalization. Risks: wrong host header/response hash on custom port. Study: check digest `uri` and `Host`.

### `test1569`
Purpose: FTP `type=A` then normal URL in same invocation. Symbols/config: EPSV failover to PASV, `TYPE A` then `TYPE I`; Deps: FTP server. Integration role: per-URL transfer type isolation and fallback logic. Risks: transfer mode bleed between URLs. Study: control channel sequence with `SIZE` on second fetch.

### `test157`
Purpose: `--anyauth` should not force auth when server requires none. Symbols/config: `-u ... --anyauth`, no challenge; Deps: HTTP. Integration role: auth negotiation starts only when needed. Risks: unnecessary auth header leakage. Study: request has no `Authorization`.

### `test1570`
Purpose: FTP `type=D` directory listing then regular file transfer. Symbols/config: `NLST` for directory mode, then `RETR`; Deps: FTP. Integration role: URL type modifiers and reset between URLs. Risks: wrong command sequence after `type=D`. Study: verify `TYPE A/NLST` then `TYPE I/SIZE/RETR`.

### `test1571`
Purpose: `CURLFOLLOW_OBEYCODE` with custom POST-like method on `302` should switch to `GET`. Symbols/config: custom method `IGLOO`, body `moo`; Deps: HTTP + lib1571 tool logic. Integration role: redirect method rewriting rules. Risks: replaying non-idempotent body incorrectly. Study: first request custom + body, second plain GET.

### `test1572`
Purpose: `CURLFOLLOW_OBEYCODE` with `308` keeps custom method/body. Symbols/config: custom `IGLOO` both hops; Deps: HTTP. Integration role: permanent redirect preserving method semantics. Risks: accidental downgrading to GET. Study: both requests carry same body.

### `test1573`
Purpose: `CURLFOLLOW_OBEYCODE` with custom GET-like method on `302` keeps custom method. Symbols/config: `IGLOO` without body; Deps: HTTP. Integration role: method-preservation nuance for non-POST custom methods. Risks: coercion to GET unexpectedly. Study: both requests use `IGLOO`.

### `test1574`
Purpose: `CURLFOLLOW_FIRSTONLY` converts redirected request to standard method (`GET`) after first custom method. Symbols/config: first `IGLOO`, second `GET`; Deps: HTTP. Integration role: FIRSTONLY redirect policy. Risks: custom method leaking beyond first hop. Study: compare with OBEYCODE cases.

### `test1575`
Purpose: `CURLFOLLOW_FIRSTONLY` with custom POST method and `308` redirects as normal `POST`. Symbols/config: first `IGLOO` body, second `POST` body; Deps: HTTP. Integration role: FIRSTONLY normalization behavior. Risks: wrong method transform under 308. Study: body retained across redirect.

### `test1576`
Purpose: `CURLFOLLOW_OBEYCODE` with custom PUT-like method on `302` keeps custom. Symbols/config: method `CURL`, fixed payload; Deps: HTTP. Integration role: redirect rules for custom upload methods. Risks: accidental GET rewrite causing data loss. Study: both hops use `CURL` and payload.

### `test1577`
Purpose: same as 1576 but `308`; ensure custom method persists. Symbols/config: `lib1576`; Deps: HTTP. Integration role: consistency across 302/308 in OBEYCODE mode. Risks: status-specific divergence. Study: identical method/body both hops.

### `test1578`
Purpose: `CURLFOLLOW_FIRSTONLY` with custom PUT-like on `302` becomes `PUT` on redirect. Symbols/config: first `CURL`, second `PUT`; Deps: HTTP. Integration role: FIRSTONLY maps to standard verb for follow-up. Risks: nonstandard method persistence. Study: payload retained.

### `test1579`
Purpose: `CURLFOLLOW_OBEYCODE` with custom PUT-like on `303` switches to `GET`. Symbols/config: `303` behavior focus; Deps: HTTP. Integration role: RFC-style 303 semantic override. Risks: replaying upload after 303. Study: second request no body.

### `test158`
Purpose: multipart formpost where server sends only `100 Continue`; client should fail `CURLE_GOT_NOTHING(52)`. Symbols/config: `-F`, expected error 52; Deps: HTTP + Mime. Integration role: interim-response handling. Risks: hang or false success. Study: request body formation still validated.

### `test1580`
Purpose: `CURLFOLLOW_FIRSTONLY` with custom PUT-like on `308` -> standard `PUT` on redirect. Symbols/config: tool `lib1576`; Deps: HTTP. Integration role: permanent redirect handling under FIRSTONLY. Risks: method mismatch with 1578/1575 patterns. Study: compare transformed verb matrix.

### `test1581`
Purpose: `CURLFOLLOW_OBEYCODE` with custom POST301 method, `301` keeps custom method+body. Symbols/config: `IGLOO` + payload; Deps: HTTP. Integration role: new POST301-specific policy. Risks: wrong historical 301 POST downgrade. Study: confirm no rewrite.

### `test1582`
Purpose: Negotiate auth over HTTPS with channel binding path. Symbols/config: `WWW-Authenticate: Negotiate`, features `SSL GSS-API OpenSSL`; Deps: TLS + GSS. Integration role: auth/TLS integration surface. Risks: channel binding regressions. Study: minimal request expected before challenge response path.

### `test1583`
Purpose: SFTP directory listing + empty file retrieval with keys, in one command using `--next`. Symbols/config: `--key/--pubkey`, precheck script prepares dir; Deps: SFTP/SSH test infra. Integration role: multi-transfer state separation in SFTP. Risks: key/session reuse bugs. Study: success code 0 only.

### `test1584`
Purpose: `-J -O` sanitizes `Content-Disposition` filename containing POSIX path separators. Symbols/config: `filename=log/server/name...`; Deps: HTTP. Integration role: safe output filename extraction. Risks: path traversal/file overwrite. Study: saved basename only.

### `test1585`
Purpose: same as 1584 but DOS-style backslash path in `Content-Disposition`. Symbols/config: `filename=log\server\name...`; Deps: HTTP. Integration role: cross-platform filename sanitization. Risks: Windows path injection. Study: basename extraction expected.

### `test1586`
Purpose: ensure HSTS from HTTP URLs over HTTPS proxy is ignored (not trusted as secure origin). Symbols/config: `-x https://... --hsts file`, trailing-dot hostname; Deps: HSTS + proxy + HTTP. Integration role: HSTS trust boundary enforcement. Risks: insecure HSTS poisoning. Study: output HSTS cache remains header-only/empty entries.

### `test1587`
Purpose: validate `CURLINFO_TLS_SESSION` and `CURLINFO_TLS_SSL_PTR` on OpenSSL. Symbols/config: features `SSL OpenSSL`; Deps: HTTPS + OpenSSL backend. Integration role: TLS info APIs for embedders. Risks: null/invalid pointer exposure. Study: stdout expects both `OK`.

### `test1588`
Purpose: proxy Digest auth then proxy host change and re-auth in multi flow. Symbols/config: repeated 407/200 handshake; Deps: HTTP proxy + digest (`!SSPI crypto`). Integration role: auth cache scoping by proxy endpoint. Risks: stale auth reuse or missed reauth. Study: two full challenge-response cycles.

### `test1589`
Purpose: proxy Digest auth, then change proxy port and repeat on separate proxy channel. Symbols/config: uses `http-proxy` server section + `protocol` and `proxy` verifications; Deps: proxy infra. Integration role: distinct connection contexts for origin/proxy ports. Risks: auth leakage across ports. Study: verify both traces include fresh handshake.

### `test159`
Purpose: NTLM over HTTP/1.0 first leg behavior (known-failure area historically). Symbols/config: `--ntlm -0`, type1 header expected; Deps: NTLM non-SSPI path. Integration role: legacy protocol/version auth interop. Risks: broken handshake on 1.0. Study: only first request verified.

### `test1590`
Purpose: IMAP cleanup path before connection created. Symbols/config: tool `lib1553`, `imap://localhost`; Deps: IMAP + Mime feature path. Integration role: resource cleanup safety on early lifecycle. Risks: cleanup crashes/leaks without active connection. Study: no protocol assertions, stability-focused.

### `test1591`
Purpose: HTTP PUT with trailer callback appending trailing headers. Symbols/config: `Transfer-Encoding: chunked`, `Trailer:` list, trailer callback options; Deps: HTTP chunked upload API. Integration role: trailer feature correctness. Risks: malformed chunk termination/trailer order. Study: verify exact chunk and trailer block.

### `test1592`
Purpose: remove easy handle while DNS resolving without blocking. Symbols/config: `multi`, `resolve`, `speedcheck`, flaky/timing-dependent markers; Deps: async resolver path. Integration role: cancellation semantics in multi state machine. Risks: hangs/use-after-free. Study: non-deterministic timing, success code 0.

### `test1593`
Purpose: custom header should override `CURLOPT_TIMECONDITION` autogenerated `If-Modified-Since`. Symbols/config: expects no IMS header; Deps: HTTP + lib option precedence. Integration role: user header precedence. Risks: duplicated/conflicting conditionals. Study: protocol explicitly lacks IMS.

### `test1594`
Purpose: parse/extract numeric `Retry-After` (`22`). Symbols/config: response `503` + header, stdout prints parsed value; Deps: HTTP parsing. Integration role: retry delay API behavior. Risks: parse failures or unit mistakes. Study: output normalization.

### `test1595`
Purpose: retry-after extraction when header missing => `0`. Symbols/config: uses `lib1594`; Deps: same parser path. Integration role: default behavior. Risks: stale previous value carryover. Study: ensures deterministic zero.

### `test1596`
Purpose: parse date-form `Retry-After` and clamp to max 6 hours. Symbols/config: `429` + far-future date, expects `21600`; Deps: HTTP date parser + clamp policy. Integration role: safe retry scheduling. Risks: overflow/very long sleeps. Study: cap enforcement.

### `test1597`
Purpose: `CURLOPT_PROTOCOLS_STR` parser coverage. Symbols/config: stdout `Tested 15 strings`; Deps: libcurl protocol-string option handling. Integration role: protocol restriction API validation. Risks: misparsed allowlist. Study: count indicates internal case matrix.

### `test1598`
Purpose: HTTP POST trailers via callback. Symbols/config: chunked POST, trailer names/values; Deps: HTTP + trailer callback API. Integration role: parity with PUT trailer path. Risks: trailer omission in POST mode. Study: verify chunk/trailer ordering.

### `test1599`
Purpose: netrc parsing robustness with control chars/macdef-like weird password text in FTP context. Symbols/config: crafted netrc default entry; Deps: FTP + netrc parser. Integration role: parser hardening/security. Risks: parser confusion/injection. Study: only success code asserted.

### `test16`
Purpose: proxy Basic auth with very long credentials. Symbols/config: `-U ... -x ...`; Deps: HTTP proxy. Integration role: auth header construction/buffer sizing. Risks: truncation/overflow. Study: verify full base64 header emission.

### `test160`
Purpose: delayed close + connection reuse failure + retry path between two HTTP URLs. Symbols/config: postcmd `wait 1`, two responses; Deps: HTTP connection cache/retry logic. Integration role: stale-connection recovery. Risks: failed second request or no retry. Study: both responses appear in stdout.

### `test1600`
Purpose: NTLM unit tests umbrella case. Symbols/config: `unittest` + `NTLM`; Deps: unit harness only. Integration role: low-level auth algorithm checks. Risks: crypt/auth regression if disabled. Study: map to corresponding unit source.

### `test1601`
Purpose: MD5 unit tests. Symbols/config: keyword `MD5`; Deps: unit harness. Integration role: legacy hash correctness for auth paths. Risks: digest mismatches. Study: locate vector coverage in unittest code.

### `test1602`
Purpose: internal hash create/add/destroy + cleanup behavior. Symbols/config: `unittest hash`; Deps: internal container utilities. Integration role: memory lifecycle correctness. Risks: leaks/double-free. Study: cleanup-path emphasis.

### `test1603`
Purpose: internal hash add/get/delete semantics. Symbols/config: `unittest hash`; Deps: same hash module. Integration role: dictionary behavior correctness. Risks: stale pointers/missed deletes. Study: operation ordering coverage.

### `test1604`
Purpose: Windows/MS-DOS filename sanitization unit test. Symbols/config: `tool%TESTNUMBER`; Deps: tool-side filename logic. Integration role: cross-platform safe output naming. Risks: reserved chars/path traversal. Study: compare with `-J` path tests.

### `test1605`
Purpose: negative data length inputs into libcurl APIs. Symbols/config: unittest only; Deps: API argument validators. Integration role: defensive parameter handling. Risks: signed/unsigned bugs, overflow. Study: error-code consistency.

### `test1606`
Purpose: speedcheck verification in unittest mode. Symbols/config: keyword `speedcheck`; Deps: timing helpers. Integration role: test harness time assumptions. Risks: flaky perf gates. Study: identify thresholds in unit source.

### `test1607`
Purpose: `CURLOPT_RESOLVE` parsing unit test. Symbols/config: resolve grammar; Deps: DNS override parser. Integration role: host:port:addr injection path correctness. Risks: malformed entry acceptance/rejection bugs. Study: compare with test1609 duplicate theme.

### `test1608`
Purpose: DNS shuffling verification. Symbols/config: feature `shuffle-dns`; Deps: address randomization path. Integration role: load-distribution behavior. Risks: deterministic ordering when shuffle enabled. Study: unit randomness handling.

### `test1609`
Purpose: second `CURLOPT_RESOLVE` parsing unittest slot (likely expanded matrix). Symbols/config: same keywords as 1607; Deps: resolve parser. Integration role: broader parse coverage. Risks: parser regressions across edge cases. Study: inspect paired unit source for distinctions.

### `test161`
Purpose: FTP partial-file detection (`CURLE_PARTIAL_FILE=18`). Symbols/config: advertised size mismatch vs sent data; Deps: FTP transfer accounting. Integration role: integrity/error signaling. Risks: silent truncation acceptance. Study: note QUIT omitted due known bug path.

### `test1610`
Purpose: SHA256 unit tests. Symbols/config: keyword `SHA256`; Deps: hash module/harness. Integration role: crypt primitives used by auth/signing. Risks: incorrect digest outputs. Study: vector set in unit file.

### `test1611`
Purpose: MD4 unit tests. Symbols/config: keyword `MD4`; Deps: legacy crypto backend. Integration role: NTLM-related primitives. Risks: NTLM auth regressions. Study: backend availability variability.

### `test1612`
Purpose: HMAC unit tests. Symbols/config: keyword `HMAC`; Deps: crypto helper layer. Integration role: signatures/auth (Digest, AWSv4). Risks: cross-algorithm MAC bugs. Study: key/message vector coverage.

### `test1613`
Purpose: `--request-target '*'` with proxy using `OPTIONS *`. Symbols/config: custom target + proxy mode; Deps: HTTP proxy request-line formatter. Integration role: RFC-compliant asterisk-form requests. Risks: origin-form misuse through proxy. Study: exact request line.

### `test1614`
Purpose: `noproxy` + CIDR matching unit tests. Symbols/config: features `proxy`, unittest; Deps: proxy bypass matcher. Integration role: correct proxy exclusion decisions. Risks: traffic bypass/proxy misuse. Study: CIDR edge cases.

### `test1615`
Purpose: SHA-512/256 unit tests. Symbols/config: feature `sha512-256`; Deps: crypto module. Integration role: modern digest correctness. Risks: truncation/format bugs. Study: algorithm-specific vectors.

### `test1616`
Purpose: internal `uint_hash` lifecycle tests. Symbols/config: create/add/destroy + cleanup; Deps: uint-key map utility. Integration role: internal caches/indexes stability. Risks: memory corruption on cleanup. Study: compare with string-hash tests 1602/1603.

### `test1617`
Purpose: transfer-encoding decode (`gzip, chunked`) plus multiple user `Connection:` headers. Symbols/config: `--tr-encoding`, dual `-H "Connection: ..."`, TE header insertion; Deps: libz + HTTP parser. Integration role: TE negotiation + header merge behavior. Risks: malformed `Connection` tokens or decode failures. Study: expected decompressed datacheck.

### `test1618`
Purpose: brotli “compression bomb” bounded by `--max-filesize`. Symbols/config: `--compressed --max-filesize=1000`, error `63`; Deps: brotli decoder. Integration role: post-decompression size limits. Risks: decompression DoS. Study: normalized `Accept-Encoding` check.

### `test1619`
Purpose: `--etag-save -` writes ETag to stdout. Symbols/config: `-O --etag-save -`; Deps: HTTP header extraction + CLI output routing. Integration role: metadata capture pipeline. Risks: wrong sink or quoting. Study: expected weak ETag string.

### `test162`
Purpose: proxy-NTLM requested but proxy offers Basic -> fail with `--fail`. Symbols/config: `--proxy-ntlm --proxy-user ... --fail`, error `22`; Deps: NTLM + proxy auth negotiation. Integration role: strict auth-scheme handling. Risks: accidental fallback to weaker scheme. Study: only NTLM type1 sent.

### `test1620`
Purpose: unit tests for `url.c`. Symbols/config: keyword `URL`; Deps: core URL parser module. Integration role: foundational URL handling. Risks: broad behavior regressions. Study: map to unit source cases.

### `test1621`
Purpose: stripcredentials unit tests for URL sanitization. Symbols/config: tool-side unittest; Deps: URL redaction helper. Integration role: logging/security hygiene. Risks: credential leakage in outputs. Study: edge URIs with userinfo.

### `test1622`
Purpose: tool progress formatting (`timebuf`, `max5data`) across huge ranges. Symbols/config: exhaustive expected stdout table; Deps: CLI progress formatter. Integration role: stable human-readable units/time rendering. Risks: rounding/overflow drift. Study: boundary transitions (k/M/G/T/P and >99999y).

### `test1623`
Purpose: `--limit-rate` size parser unit tests. Symbols/config: tool-sizeparser; Deps: CLI numeric parser. Integration role: rate-limit option correctness. Risks: unit misinterpretation. Study: inspect parser cases in tool unittest.

### `test1624`
Purpose: `--url-query` should not leak past `--next`. Symbols/config: first URL with `--url-query token=secret`, second plain URL; Deps: CLI per-transfer option scoping. Integration role: state reset between transfers. Risks: accidental query carryover. Study: protocol shows only first request has query.

### `test1625`
Purpose: `Curl_compareheader` unit test invocation count. Symbols/config: stdout `31 invokes`; Deps: HTTP header compare utility. Integration role: parser helper correctness coverage. Risks: subtle case-insensitive matching bugs. Study: invoke count as completeness signal.

### `test1626`
Purpose: `Curl_copy_header_value` unit tests. Symbols/config: `28 invokes`; Deps: header value extraction helper. Integration role: robust header parsing API. Risks: whitespace/folding mishandling. Study: correlate count with edge-case matrix.

### `test1627`
Purpose: `Curl_get_scheme` unit tests. Symbols/config: `199 invokes`; Deps: scheme parser helper. Integration role: protocol detection reliability. Risks: invalid scheme acceptance/rejection errors. Study: high-case coverage indicates many variants.

### `test1628`
Purpose: HTTP PUT via proxy from filename containing brackets `[]` must URL-encode path. Symbols/config: `-T %LOGDIR/%TESTNUMBERte[]st.txt`; Deps: proxy request-target encoder. Integration role: upload URL escaping. Risks: raw bracket leakage or wrong resource path. Study: expected `%5B%5D` in request URL.

### `test1629`
Purpose: reject cookie with PSL domain + trailing dot (`co.uk.`). Symbols/config: `PSL cookies`, two hosts with trailing dot and `--resolve`; Deps: PSL-enabled cookie engine. Integration role: public-suffix enforcement normalization. Risks: supercookie acceptance. Study: second request sends no cookie.

### `test163`
Purpose: multipart field from file content (`name=<file`) plus normal field. Symbols/config: `-F "name=<...` and `-F tool=curl`; Deps: Mime form builder. Integration role: literal-file-to-field semantics. Risks: newline/content corruption. Study: exact body includes original file lines/CR markers.

### `test1630`
Purpose: HTTPS proxy Basic auth while target is HTTP. Symbols/config: `-x https://... --proxy-insecure -U ...`; Deps: HTTPS proxy transport + proxy auth. Integration role: proxy-layer auth independent of origin scheme. Risks: auth omission over TLS proxy path. Study: verify header appears in proxy trace.

### `test1631`
Purpose: FTP over HTTPS proxy tunnel. Symbols/config: multiple `CONNECT` (control + data channel), marked flaky; Deps: FTP + HTTPS proxy tunneling. Integration role: multi-connection tunnel orchestration. Risks: data-channel CONNECT mishandling. Study: dynamic port stripped before compare.

### `test1632`
Purpose: FTP over HTTPS proxy with connection reuse across two FTP URLs. Symbols/config: two transfers, three CONNECTs expected; Deps: FTP/HTTPS-proxy reuse logic. Integration role: reuse of control tunnel while reopening data channels. Risks: tunnel reuse bugs/flakiness. Study: sequence includes second file `SIZE/RETR`.

### `test1633`
Purpose: `--retry` with redirected `429 Retry-After` and POST data; retry whole chain once. Symbols/config: `-d moo --retry 1 -L`; Deps: retry engine + redirect logic + Retry-After parser. Integration role: retry orchestration across redirect graph. Risks: retry wrong hop or method mutation. Study: four-request pattern (POST+GET repeated).

### `test1634`
Purpose: `--retry` + `--fail` with `429` then success. Symbols/config: `--retry 1 --fail`; Deps: fail policy interaction with retry. Integration role: transient HTTP errors retried even when fail-on-http enabled. Risks: premature hard failure. Study: two GETs expected.

### `test1635`
Purpose: `--retry` + `--fail-with-body` preserves body outputs across retry. Symbols/config: expects stdout `moo` then `hey`; Deps: fail-with-body path + retry. Integration role: body handling under retried failures. Risks: lost/duplicated body streams. Study: two GETs + combined stdout.

### `test1636`
Purpose: unittest for `time2str` and `max6out` formatting. Symbols/config: large expected tables; Deps: CLI formatting helpers. Integration role: consistent progress/time display. Risks: overflow/rounding regressions. Study: key boundaries around day/month/year and SI units.

### `test1637`
Purpose: HTTP `502` with `--fail --retry 2` should attempt 3 times then error 22. Symbols/config: `--retry-delay 0.1`; Deps: retry-on-5xx policy. Integration role: failure retry count semantics. Risks: off-by-one retries. Study: three identical GETs.

### `test1638`
Purpose: HSTS cache dedupe/update with duplicate domains and include-subdomains forms. Symbols/config: seeded HSTS file, proxied HTTP request, output canonicalized entry; Deps: HSTS parser/store + proxy mode. Integration role: HSTS entry merge/canonical host handling. Risks: duplicate/incorrect scope entries. Study: saved file contains only `.foo.example` future entry.

### `test1639`
Purpose: `-O` with URL lacking path but many trailing slashes chooses fallback filename `curl_response`. Symbols/config: request path preserved as repeated `/`; Deps: CLI filename derivation. Integration role: output naming edge case. Risks: empty filename/path confusion. Study: verify created `%LOGDIR/curl_response`.

### `test164`
Purpose: multi-range HTTP request formatting and multipart/byteranges handling. Symbols/config: `-r 0-10,12-15`; Deps: HTTP range request logic. Integration role: Range header composition. Risks: malformed range syntax. Study: verify exact `Range: bytes=...`.

### `test1640`
Purpose: MQTTS SUBSCRIBE protocol exchange validation. Symbols/config: binary trace normalization of random client id; Deps: `mqtts` feature + TLS MQTT stack. Integration role: subscribe handshake correctness. Risks: protocol frame formatting regressions. Study: CONNECT/CONNACK/SUBSCRIBE/SUBACK/PUBLISH/DISCONNECT sequence.

### `test1641`
Purpose: `-J -L -O` should use `Content-Disposition` from redirected response. Symbols/config: first `301`, second `Content-Disposition`; Deps: redirect + filename extraction. Integration role: final-response metadata precedence. Risks: using initial response metadata incorrectly. Study: saved file matches redirected header filename.

### `test1642`
Purpose: with `-J -L -O` and no `Content-Disposition`, fallback to final `Location` path basename. Symbols/config: relative redirect path `go/here/...`; Deps: redirect URL resolver + naming logic. Integration role: effective filename derivation chain. Risks: wrong name from original URL. Study: saved as `%TESTNUMBER0002`.

### `test1643`
Purpose: multiple redirects with fragments/queries; `-J` filename should come from last Location path ignoring fragment/query noise. Symbols/config: two `301`s, final `200`; Deps: redirect URI normalization. Integration role: robust filename extraction across chains. Risks: fragment contamination in filename. Study: final saved file `%TESTNUMBER0003`.

### `test1644`
Purpose: `-O` with path containing many extra slashes should pick `foo` as filename. Symbols/config: URL `///foo//////////////`; Deps: path basename extractor. Integration role: tolerant path parsing. Risks: creating odd slash-named files. Study: output `%LOGDIR/foo`.

### `test1645`
Purpose: cookie path matching is case-sensitive; both `/we/want` and `/WE/WANT` cookies stored separately. Symbols/config: two `Set-Cookie` differing only path case; Deps: cookie engine. Integration role: RFC path semantics. Risks: case-insensitive merge leading to leakage/miss. Study: jar contains both entries.

### `test1646`
Purpose: netrc should not override explicit URL username when no matching netrc login user. Symbols/config: URL `alice@...`, netrc has `bob`; Deps: netrc + auth header generation. Integration role: credential precedence. Risks: wrong credential source. Study: `Authorization` uses `alice:`.

### `test1647`
Purpose: proxy digest auth via env var proxies, then switch to HTTPS proxy for second URL and fail CONNECT. Symbols/config: `http_proxy` + `https_proxy`, error `7`; Deps: proxy selection/auth cache scoping. Integration role: per-scheme proxy transitions. Risks: auth reused on wrong proxy or bad fallback. Study: first URL does digest handshake; second sends CONNECT only.

### `test1648`
Purpose: changing proxy and clearing auth should stop sending old proxy credentials. Symbols/config: first request has `Proxy-Authorization`, second doesn’t; Deps: proxy state reset logic. Integration role: security-sensitive auth clearing. Risks: credential leakage to new proxy. Study: compare two requests.

### `test165`
Purpose: IDN hostnames over proxy must be punycoded in request line and Host header. Symbols/config: UTF-8 domain names, `LC_ALL=C.UTF-8`; Deps: IDN + proxy support. Integration role: internationalized host handling. Risks: raw UTF-8 on wire or wrong punycode. Study: expected xn-- forms.

### `test1650`
Purpose: DoH parsing unittest. Symbols/config: feature `DoH`; Deps: DNS-over-HTTPS parser code. Integration role: resolver response robustness. Risks: malformed DNS message handling. Study: locate underlying unit vectors.

### `test1651`
Purpose: x509 parsing unittest with allocation limit tracking. Symbols/config: `Allocations: 14000`; Deps: cert parser internals. Integration role: correctness + memory discipline. Risks: parser leaks/over-allocation. Study: limit baseline for regressions.

### `test1652`
Purpose: `infof` unittest (verbose/info string formatting path). Symbols/config: feature `verbose-strings`; Deps: logging subsystem. Integration role: diagnostic output safety. Risks: format-string/encoding regressions. Study: inspect unit for normalization cases.

### `test1653`
Purpose: URL API port number parsing unit tests. Symbols/config: keyword `urlapi`; Deps: curl URL API. Integration role: strict port validation. Risks: invalid/out-of-range ports accepted. Study: map accepted/rejected set in unit code.

### `test1654`
Purpose: alt-svc cache parser/writer behavior with comments, expired/invalid lines, and runtime additions. Symbols/config: fixed `CURL_TIME`, input/output files; Deps: Alt-Svc feature. Integration role: persistent alternative service cache integrity. Risks: expired/bad entries retained or good entries dropped. Study: compare input anomalies vs sanitized output.

### `test1655`
Purpose: unittest for `doh_req_encode`. Symbols/config: `DoH`; Deps: DoH request encoder. Integration role: wire-format correctness. Risks: malformed queries. Study: inspect encoded packet vectors.

### `test1656`
Purpose: `GTime2str` unit tests. Symbols/config: unittest only; Deps: global time formatting helper. Integration role: consistent date formatting across outputs. Risks: timezone/overflow issues. Study: compare with other time formatter tests.

### `test1657`
Purpose: `getASN1Element` unit tests. Symbols/config: x509 ASN.1 helper. Deps: certificate parsing primitives. Integration role: DER traversal correctness. Risks: parse boundary bugs. Study: malformed element handling.

### `test1658`
Purpose: DoH HTTPS RR decode unittest (`doh_resp_decode_httpsrr`). Symbols/config: stderr expects result 0; Deps: DoH response decoder. Integration role: modern DNS RR support. Risks: unsupported/incorrect HTTPS RR parsing. Study: zero-result smoke verification.

### `test1659`
Purpose: `--connect-to` must be ignored/harmless for `file://` URLs. Symbols/config: local file URL + connect-to mapping; Deps: file protocol handler. Integration role: option scoping by protocol. Risks: irrelevant network mapping affecting local I/O. Study: no network assertions needed.

### `test166`
Purpose: multipart file upload where source filename contains spaces. Symbols/config: `-F name=@...` with spaced path; Deps: Mime form + file path parsing. Integration role: CLI argument/file resolution robustness. Risks: split/quote handling bugs. Study: uploaded filename preserved with spaces.

### `test1660`
Purpose: HSTS unittest for load, query, update, expiry, and save behavior. Symbols/config: seeded HSTS file + fixed `CURL_TIME`; Deps: HSTS module. Integration role: policy semantics and persistence. Risks: includeSubDomains lookup errors and expiry handling. Study: stdout traces many lookup scenarios and final saved cache.

### `test1661`
Purpose: `bufref` unit tests. Symbols/config: unittest only; Deps: buffer reference utility. Integration role: zero-copy/string lifetime helpers. Risks: dangling references. Study: ownership semantics in unit source.

### `test1662`
Purpose: multipart formpost from callback through redirect that switches to GET. Symbols/config: lib test with redirect `301`; Deps: Mime callback + redirect method conversion. Integration role: upload callback abort/restart safety during redirects. Risks: protocol mismatch or stuck upload state. Study: stdout final body `-bar-` only (protocol intentionally not strict).

### `test1663`
Purpose: interface/bind option parsing unit tests. Symbols/config: keywords `interface bind`; Deps: network option parser. Integration role: bind-to-interface correctness. Risks: invalid syntax accepted/misparsed. Study: parser edge cases in unit module.

### `test1664`
Purpose: comprehensive `strparse.c` parser function tests (words, quoted strings, numeric bases, bounds). Symbols/config: extensive stdout matrix with error codes/line consumed; Deps: internal parsing helpers. Integration role: foundational parser reliability for config/options. Risks: off-by-one, overflow, escaping bugs. Study: use matrix as regression oracle.

### `test1665`
Purpose: HTTP response with headers only and missing final CRLF separator should error partial file (`18`). Symbols/config: no body separator; Deps: HTTP response parser strictness. Integration role: malformed-response detection. Risks: accepting truncated responses as success. Study: error code path.

### `test1666`
Purpose: `encodeOID` x509 ASN.1 unit tests. Symbols/config: keyword `x509asn1`; Deps: OID encoding helper. Integration role: certificate parsing/printing correctness. Risks: OID mis-encoding. Study: vector coverage in unit file.

### `test1667`
Purpose: `ASN1tostr` unit tests. Symbols/config: x509asn1 string conversion; Deps: ASN.1 display helpers. Integration role: cert metadata rendering. Risks: wrong textual representation. Study: edge tags/encodings.

### `test1668`
Purpose: FTP `213` date parser unit tests. Symbols/config: keyword `ftp_213_date`; Deps: FTP timestamp parser. Integration role: filetime extraction. Risks: malformed timestamp handling. Study: date-format variants.

### `test1669`
Purpose: Alt-Svc cache loader scalability (`>5000` entries) with allocation caps. Symbols/config: generated `%repeat[5010 ...]`; Deps: Alt-Svc parser/storage. Integration role: memory/scale guardrails. Risks: OOM or quadratic behavior. Study: enforce allocation ceilings.

### `test167`
Purpose: combine proxy Basic auth with origin Digest auth in one flow. Symbols/config: proxy creds + `--digest --user`; Deps: proxy + digest auth stacks. Integration role: simultaneous layered auth headers. Risks: header mix-up between proxy/origin. Study: second request contains both auth headers correctly.

### `test1670`
Purpose: `-w %header{name}` outputs specific response headers case-insensitively, missing header empty. Symbols/config: `%header{etag} %header{nope} %header{DATE}`; Deps: headers API in tool. Integration role: write-out header accessor behavior. Risks: case/missing handling regressions. Study: stdout spacing reveals empty missing header.

### `test1671`
Purpose: `-w %{header_json}` emits normalized JSON with multi-value headers preserved order. Symbols/config: multiple `Set-Cookie`; Deps: headers API + JSON formatter. Integration role: machine-readable header export. Risks: dropped duplicates/incorrect casing. Study: expected lowercased keys array values.

### `test1672`
Purpose: netrc parser should skip `macdef` block even with broken quote and still parse later machine entry. Symbols/config: malformed macro section + valid machine line; Deps: netrc parser. Integration role: robust recovery from malformed macros. Risks: parser desync leading to auth failure/leak. Study: authorization uses later credentials.

### `test1673`
Purpose: retry upload when local upload file missing should fail with read error `26` (no futile retries). Symbols/config: `--retry-all-errors --upload-file AAAAA...`; Deps: CLI file open + retry policy. Integration role: classify local pre-transfer errors. Risks: pointless retries or wrong code. Study: immediate local failure semantics.

### `test1674`
Purpose: HSTS file load scalability over 10k entries. Symbols/config: fixed time, generated file by test tool; Deps: HSTS parser. Integration role: large-cache robustness. Risks: memory/perf degradation. Study: stdout `OK` plus allocation ceiling.

### `test1675`
Purpose: URL API broad unit tests. Symbols/config: `urlapi`; Deps: curl URL API internals. Integration role: parser/composer correctness baseline. Risks: subtle URL normalization regressions. Study: locate case matrix in unit source.

### `test1676`
Purpose: x509 DH public key parameter extraction unittest. Symbols/config: keywords `x509 DH`; Deps: cert parser crypto parameter extraction. Integration role: TLS cert introspection correctness. Risks: missing DH param handling. Study: backend-specific behavior.

### `test168`
Purpose: proxy Digest auth + origin Digest auth chained handshake. Symbols/config: `--proxy-digest --digest`; Deps: dual digest engines. Integration role: multi-hop auth state machine. Risks: nonce/realm confusion between proxy and server. Study: three-step request progression.

### `test1680`
Purpose: `--clobber` explicitly overwrites existing output file. Symbols/config: preexisting file then `-o ... --clobber`; Deps: tool file output policy. Integration role: overwrite semantics. Risks: unexpected preservation. Study: file replaced with response.

### `test1681`
Purpose: `--no-clobber` creates suffixed file and reports effective filename. Symbols/config: `-w %{filename_effective}`; Deps: output naming collision logic. Integration role: safe non-overwrite behavior. Risks: overwriting original or wrong suffix. Study: `.1` file creation and write-out path.

### `test1682`
Purpose: `--no-clobber` interaction with `--output-dir`. Symbols/config: relative `-o` + output dir; Deps: path join + collision logic. Integration role: consistent non-clobber in directory mode. Risks: suffix in wrong directory. Study: original unchanged, `.1` in output dir.

### `test1683`
Purpose: `--no-clobber` when `.1`..`.100` already exist should fail `23` without modifying any file. Symbols/config: precheck creates 100 files; Deps: collision search bounds. Integration role: bounded suffix strategy and fail-fast behavior. Risks: infinite loop or overwrite existing files. Study: postcheck validates all files unchanged.

### `test1684`
Purpose: FTP malformed `MDTM` response handling with `-z` time condition. Symbols/config: malformed timestamp `213 2003040a...`; Deps: FTP date parser fallback. Integration role: resilient conditional-fetch behavior. Risks: parser crash/wrong skip logic. Study: transfer still proceeds with RETR.

### `test1685`
Purpose: reject cookie with tab in `Path` attribute. Symbols/config: one bad and one good `Set-Cookie`; Deps: cookie parser sanitation. Integration role: input validation/security. Risks: path parsing injection via control chars. Study: jar contains only valid cookie.

### `test169`
Purpose: proxy NTLM auth then origin Digest auth flow. Symbols/config: `--proxy-ntlm --digest`; Deps: NTLM + digest stacks. Integration role: mixed auth scheme choreography. Risks: wrong transition after proxy auth completion. Study: type1/type3 proxy headers then origin digest request.

### `test17`
Purpose: parse config options from stdin (`-K -`) including short/long option forms and custom request. Symbols/config: `request MOOO`, `-A`, `--max-time`; Deps: config parser. Integration role: CLI config ingestion correctness. Risks: tokenization/escaping issues. Study: final method and UA include tab char.

### `test170`
Purpose: proxy-NTLM multipart POST with no server response -> `CURLE_GOT_NOTHING(52)`. Symbols/config: `--proxy-ntlm -F`; Deps: proxy NTLM + Mime. Integration role: error handling when peer silent after request. Risks: hang or wrong error mapping. Study: request includes NTLM type1 and zero content.

### `test1700`
Purpose: HTTP/2 cleartext upgrade (`h2c`) across two GETs. Symbols/config: `--http2` against HTTP/2 server, expected `101` then `HTTP/2 200`; Deps: h2c stack + nghttpx test proxy. Integration role: upgrade negotiation and connection reuse. Risks: downgrade/upgrade parsing regressions. Study: strip dynamic proxy headers.

### `test1701`
Purpose: HTTP/2 upgrade for POST. Symbols/config: `--http2 -d datatosend`; Deps: h2c + request body handling. Integration role: POST over upgraded connection. Risks: body lost around upgrade boundary. Study: initial HTTP/1.1 POST then HTTP/2 response.

### `test1702`
Purpose: HTTP/2 upgrade for HEAD request. Symbols/config: `--http2 --head`; Deps: h2c. Integration role: method-specific behavior over upgrade. Risks: body/headers mishandling for HEAD. Study: header-only response expected.

### `test1703`
Purpose: `file://` UTF-8 filename handling on win32 Unicode path. Symbols/config: percent-encoded Japanese filename, features `Unicode win32`; Deps: file protocol + Windows Unicode APIs. Integration role: local file URL decoding correctness. Risks: mojibake/path resolution failures. Study: content retrieval success.

### `test1704`
Purpose: invalid upgrade response (`HTTP/2 101`) should trigger weird server reply error `8`. Symbols/config: `--http2` to plain HTTP server sending malformed sequence; Deps: h2c parser strictness. Integration role: protocol violation detection. Risks: accepting invalid upgrade. Study: request includes Upgrade headers, then fail.

### `test1705`
Purpose: `scripts/managen` man-page generation from markdown index/options with warnings. Symbols/config: perl command + include files + expected stderr warnings; Deps: documentation script toolchain. Integration role: docs build correctness and linting. Risks: stale option crossrefs unnoticed. Study: warnings are expected baseline.

### `test1706`
Purpose: `managen` ASCII page generation path. Symbols/config: similar inputs with `ascii` mode; Deps: same script. Integration role: alternate output format generation. Risks: mode-specific rendering drift. Study: expected warnings/output fixture.

### `test1707`
Purpose: verify help text for `--insecure` matches docs. Symbols/config: perl validator script against `docs/cmdline-opts/curl.txt`; Deps: manual feature. Integration role: CLI help/documentation sync. Risks: doc/help divergence. Study: automated option help consistency.

### `test1708`
Purpose: verify help for `-F`. Symbols/config: same script harness; Deps: manual docs sync. Integration role: option help integrity. Risks: drift in form option description. Study: regression guard for help generator.

### `test1709`
Purpose: `-h --badone` should emit specific incorrect-option help error. Symbols/config: stderr expectation text; Deps: CLI help parser. Integration role: user-facing error quality. Risks: ambiguous/helpful diagnostics regression. Study: exact message match.

### `test171`
Purpose: cookie accept with domain `.z.x.com` via proxy. Symbols/config: `Set-Cookie Domain=.z.x.com`; Deps: cookie engine + proxy. Integration role: domain-match rules with leading dot. Risks: domain scoping bugs. Study: cookie jar entry format.

### `test1710`
Purpose: verify help text for `--no-clobber`. Symbols/config: manual verification script; Deps: docs/help sync. Integration role: newly added option documentation integrity. Risks: mismatch between runtime and docs. Study: ensures option discoverability.

### `test1711`
Purpose: SMTP upload >64K payload. Symbols/config: generated large body `%repeat[5000 ...]`; Deps: SMTP client upload path. Integration role: large DATA handling/chunking. Risks: truncation or size limits. Study: verify full upload content and protocol commands.

### `test1712`
Purpose: config file single-quoted argument warning behavior. Symbols/config: `data = 'arg-with-quote'`, expected warning; Deps: config parser + warning system. Integration role: UX safeguard for likely quoting mistakes. Risks: silent misuse. Study: POST body keeps quotes literally.

### `test1713`
Purpose: passing directory paths to `--alt-svc/--cookie/--hsts/--netrc-file` should fail gracefully. Symbols/config: invalid filename targets, error `26`; Deps: file-open validation paths. Integration role: robust option file handling. Risks: crashes or unclear errors. Study: multi-option failure precedence.

### `test1714`
Purpose: TELNET download with `--max-filesize` abort threshold. Symbols/config: large HTTP-like payload over telnet scheme, error `63`; Deps: telnet protocol handler + filesize limiter. Integration role: scheme-agnostic transfer size enforcement. Risks: over-read before abort. Study: stdout truncated near limit.

### `test1715`
Purpose: CONNECT proxy response with both `Content-Length` and `Transfer-Encoding: chunked` should fail cleanly. Symbols/config: `--proxytunnel`, expected error `56`; Deps: proxy CONNECT response parser. Integration role: malformed CONNECT handling. Risks: tunnel state desync. Study: only CONNECT request sent.

### `test172`
Purpose: combine cookie file and inline cookies; send only matching stored + custom cookies. Symbols/config: `-b file -b "tool=curl; name=fool"`; Deps: cookie matcher. Integration role: merge/order behavior of cookie sources. Risks: sending non-matching path cookies. Study: header includes `nodomain`, `partmatch`, plus inline.

### `test1720`
Purpose: unittest for `create_dir_hierarchy()`. Symbols/config: tool unittest. Deps: filesystem helper. Integration role: output directory creation reliability. Risks: recursive mkdir edge failures. Study: platform-specific path cases likely in tool source.

### `test1721`
Purpose: preserve empty query marker `?` in effective URL and request path. Symbols/config: URL `.../hello?`, write-out `%{url_effective}`; Deps: URL parser/serializer. Integration role: exact URL round-trip fidelity. Risks: dropping empty query causing cache/semantic changes. Study: output retains trailing `?`.

### `test173`
Purpose: multipart upload from stdin using fake filename/type/format attributes. Symbols/config: `@-;filename=...;type=...;format=...`; Deps: Mime stdin stream path. Integration role: stdin-as-file form semantics. Risks: metadata or stdin content mishandling. Study: full multipart body with fake filename.

### `test174`
Purpose: POST with `--anyauth` when no auth required should just send normal POST. Symbols/config: `-u ... --anyauth -d`; Deps: auth negotiation gate. Integration role: avoid unnecessary preflight when no challenge. Risks: spurious auth headers/extra requests. Study: single POST with body.

### `test175`
Purpose: `--digest` to server not requiring auth should perform empty probe then resend with body. Symbols/config: first POST `Content-Length:0`, second real POST; Deps: digest engine behavior. Integration role: digest handshake fallback on non-challenge servers. Risks: accidental body loss/duplication. Study: two-request pattern expected.

### `test176`
Purpose: `--ntlm` to server not requiring auth should send type1 probe then normal POST. Symbols/config: first auth POST length 0, second with body; Deps: NTLM auth engine. Integration role: NTLM negotiation startup behavior. Risks: body lost or auth persisted unnecessarily. Study: two-step request sequence.

### `test177`
Purpose: digest POST receiving `302` (no follow) should send initial probe only. Symbols/config: `--digest -d`, redirect response; Deps: digest + redirect defaults. Integration role: no implicit follow without `-L`. Risks: unintended second request. Study: protocol asserts single empty-body POST.

### `test178`
Purpose: negative `Content-Length` response must fail weird server reply (`8`). Symbols/config: `Content-Length: -6`; Deps: HTTP header parser validation. Integration role: malformed header rejection. Risks: integer underflow/unsafe reads. Study: datacheck omits body as rejected early.

### `test179`
Purpose: cookie path matching via proxy should send only `/c` cookie from jar. Symbols/config: mixed path entries in cookie file; Deps: cookie path matcher + proxy request formatting. Integration role: precise cookie selection. Risks: overbroad cookie send. Study: only `moo2=indeed` sent.

### `test18`
Purpose: URL globbing with `{a,b,c}` expands to multiple requests. Symbols/config: quoted URL with brace list; Deps: tool globbing parser. Integration role: multi-URL expansion correctness. Risks: wrong expansion order/count. Study: three GETs and concatenated stdout bodies.

### `test180`
Purpose: HTTP/1.0 PUT upload. Symbols/config: `--http1.0 -T file`; Deps: HTTP/1.0 request builder. Integration role: legacy protocol upload compatibility. Risks: wrong headers/chunking on 1.0. Study: explicit `Content-Length` and no chunked encoding.

### `test1800`
Purpose: HTTP/2 upgrade attempt refused (server returns plain 200) should proceed without failure. Symbols/config: `--http2`, verify upgrade headers sent; Deps: h2c fallback logic. Integration role: graceful downgrade to HTTP/1.1. Risks: hard failure on non-upgrade responses. Study: request includes `Upgrade`/`HTTP2-Settings`.

### `test1801`
Purpose: server sends `101` then invalid HTTP/1.1 data (lying upgrade) -> `CURLE_HTTP2(16)`. Symbols/config: servercmd `upgrade`; Deps: HTTP/2 framing expectations after switch. Integration role: strict post-upgrade protocol enforcement. Risks: accepting garbage after upgrade. Study: datacheck only `101` then client fails.

### `test1802`
Purpose: CONNECT with custom server/proxy headers separation. Symbols/config: `--header` vs `--proxy-header`, proxytunnel `-p`; Deps: proxy tunneling header routing. Integration role: ensure headers target correct hop. Risks: leaking server headers to proxy or vice versa. Study: CONNECT has proxy headers only; GET has origin headers.

### `test181`
Purpose: HTTP/1.0 POST with binary file data. Symbols/config: `--data-binary @file --http1.0`; Deps: HTTP/1.0 POST path. Integration role: legacy POST semantics. Risks: newline conversion/chunking mistakes. Study: body and content-length exactness.

### `test182`
Purpose: FTP download of empty file. Symbols/config: `<data sendzero="yes">`; Deps: FTP zero-length transfer handling. Integration role: empty data channel correctness. Risks: false errors on zero-byte files. Study: standard command flow with RETR/QUIT.

### `test183`
Purpose: two HTTP URLs over same proxy persistent connection. Symbols/config: shared `--proxy`; Deps: proxy connection reuse pool. Integration role: keep-alive reuse. Risks: needless reconnects or host confusion. Study: two proxy-form GETs in one session.

### `test184`
Purpose: on redirect to different host through proxy, custom `Host:` should reset to new host. Symbols/config: initial custom Host header + `-L`; Deps: redirect host header logic. Integration role: prevent stale Host poisoning cross-origin. Risks: host header injection persistence. Study: second request Host equals redirected host.

### `test1847`
Purpose: IMAP custom `UID FETCH` request with tricky quoted credentials. Symbols/config: `--request`, escaped user/pass in LOGIN; Deps: IMAP command builder + auth quoting. Integration role: custom command passthrough correctness. Risks: credential quoting bugs. Study: protocol A002 LOGIN escaping.

### `test1848`
Purpose: IMAP custom request for header-list fetch where output goes debug stream (not body). Symbols/config: long `UID FETCH ... BODY.PEEK[...]`; Deps: IMAP custom request path. Integration role: support mailbox metadata fetch commands. Risks: payload routing confusion. Study: protocol command exactness.

### `test1849`
Purpose: HTTPS requests via same HTTP proxy but different credentials per `--next`; ensure separate CONNECT auth headers. Symbols/config: proxy creds embedded in URL per transfer; Deps: proxy auth state per transfer. Integration role: credential isolation on reused proxy connections. Risks: credential stickiness/leakage. Study: two CONNECTs with distinct `Proxy-Authorization`.

### `test185`
Purpose: redirect on same host should preserve custom Host header through proxy. Symbols/config: custom Host + relative Location + `-L`; Deps: redirect resolution + header policy. Integration role: same-origin override persistence. Risks: unwanted host reset for same origin. Study: both requests keep custom Host.

### `test1850`
Purpose: two SMB URLs in one command line. Symbols/config: `-u curltest:curltest`; Deps: SMB protocol support. Integration role: multiple SMB transfer sequencing. Risks: state carryover between SMB requests. Study: duplicated expected stdout.

### `test1851`
Purpose: IPFS URL translation through configured gateway (default port behavior) even with proxy. Symbols/config: `--ipfs-gateway http://... "ipfs://..."`; Deps: IPFS feature + HTTP proxy path. Integration role: URI rewrite correctness. Risks: wrong gateway path construction. Study: request becomes `/ipfs/<cid>`.

### `test186`
Purpose: multipart text fields with explicit custom `type=` parameters. Symbols/config: `-F "name=...;type=..."`; Deps: Mime form encoder. Integration role: per-part content-type handling for non-file fields. Risks: ignoring caller-specified types. Study: each part has expected `Content-Type`.

### `test187`
Purpose: redirect from odd initial URL/query formatting should still follow correctly. Symbols/config: initial URL has query before path-like text; `-L`; Deps: URL parser + redirect resolver. Integration role: robust parsing of unusual but valid URL forms. Risks: malformed path/query split on redirect flow. Study: first GET path `/?...`, second follows Location.

### `test188`
Purpose: resume (`-C 50`) across redirect when final response has matching `Content-Range`. Symbols/config: `-L`, redirected 200 with `Content-Range: bytes 50-`; Deps: resume logic + redirects. Integration role: preserve Range header across redirect. Risks: dropping resume offset. Study: both requests include `Range: bytes=50-`.

### `test189`
Purpose: resume across redirect when final response not partial should fail `CURLE_RANGE_ERROR(33)`. Symbols/config: same as 188 but no content-range support; Deps: range validation. Integration role: detect non-resumable target. Risks: silently accepting wrong content. Study: same request pattern, error expected.

### `test19`
Purpose: connection attempt to non-listening port should return `7`. Symbols/config: `%NOLISTENPORT`, `--trace-config all`; Deps: network connect error mapping. Integration role: baseline failure semantics. Risks: wrong exit code/reporting. Study: no server interaction.

### `test190`
Purpose: FTP timeout when server delays `CWD`, strict max-time. Symbols/config: servercmd `DELAY CWD 60`, `-m 10`, error `28`; Deps: FTP control timeout handling. Integration role: operation timeout enforcement. Risks: hangs beyond timeout. Study: protocol stops at delayed `CWD`.

### `test1900`
Purpose: HSTS with `curl_easy_duphandle` lifecycle under failed connection. Symbols/config: tool-based, no listener URL; Deps: HSTS state copy logic + duphandle. Integration role: handle duplication safety with HSTS data. Risks: leaks/double free/stale pointers. Study: stability test, no protocol asserts.

### `test1901`
Purpose: chunked POST from read callback while `CURLOPT_POSTFIELDSIZE` set. Symbols/config: sequence `one/two/three/four` chunks; Deps: read callback + chunked transfer logic. Integration role: upload framing correctness with callback-sized posts. Risks: size mismatch or missing terminating chunk. Study: exact chunk stream.

### `test1902`
Purpose: setting COOKIEFILE+COOKIEJAR with no transfer should preserve cookie file content. Symbols/config: tool command points to cookie file only; Deps: cookie load/save lifecycle without perform. Integration role: no-op persistence correctness. Risks: unintended rewrite/loss. Study: file unchanged.

### `test1903`
Purpose: `CURLOPT_COOKIEFILE` set/reset/set again then output jar correctness. Symbols/config: input jar, server sets same cookies; Deps: cookie engine reset semantics. Integration role: option reset and reload behavior. Risks: duplicate/missing cookies after reset. Study: output jar normalized path format.

### `test1904`
Purpose: proxytunnel CONNECT receiving `204` should be accepted and tunnel proceeds. Symbols/config: `-p --proxy`; Deps: CONNECT status handling. Integration role: tolerant handling of successful non-200 tunnel responses. Risks: false failure on 204. Study: CONNECT then normal GET.

### `test1905`
Purpose: `CURLOPT_COOKIELIST="FLUSH"` on shared cookie object writes jar. Symbols/config: shared-cookie context in lib tool; Deps: cookie share API + flush command. Integration role: explicit persistence trigger. Risks: no-op flush or partial writes. Study: jar contains received cookies.

### `test1906`
Purpose: interaction of `CURLOPT_CURLU` and `CURLOPT_PORT` resets across requests. Symbols/config: first sets bad port then resets; Deps: URL API + legacy port option. Integration role: option precedence/reset correctness. Risks: stale overridden port affecting later transfers. Study: final request uses correct `%HTTPPORT`.

### `test1907`
Purpose: `CURLINFO_EFFECTIVE_URL` for non-scheme input normalized URL/path. Symbols/config: input `%HOSTIP:%HTTPPORT/hello/../...`; Deps: URL normalization pipeline. Integration role: reported effective URL correctness. Risks: unresolved dot segments/wrong scheme insertion. Study: stdout normalized absolute URL.

### `test1908`
Purpose: alt-svc cache save after handle reset; ensure first learned alt-svc persists correctly. Symbols/config: `CURL_ALTSVC_HTTP=yeah`, two responses with alt-svc; Deps: alt-svc + handle reset semantics. Integration role: state retention and save timing. Risks: losing/overwriting entries after reset. Study: output cache keeps expected first mapping.

### `test1909`
Purpose: `--retry-all-errors` should recover from partial transfer and write final good data. Symbols/config: first response short body with larger `Content-Length`, second correct; Deps: retry-all-errors + output file handling. Integration role: transient data integrity recovery. Risks: partial data kept/merged incorrectly. Study: outfile equals second response only.

### `test191`
Purpose: FTP credentials with percent-encoded `?` in user/pass decode correctly. Symbols/config: URL `use%3fr:pass%3fword@...`; Deps: URL credential decoder + FTP auth. Integration role: userinfo decoding correctness. Risks: literal `%3f` not decoded. Study: USER/PASS contain `?`.

### `test1910`
Purpose: basic auth credentials containing newline chars survive redirect. Symbols/config: `Authorization: Basic` from `user\nname:pass\nword`; Deps: auth header generation + redirect auth carry behavior. Integration role: credential propagation/security edge case. Risks: header corruption across redirect. Study: both requests include same encoded credential.

### `test1911`
Purpose: `curl_easy_setopt` should reject overlong string inputs. Symbols/config: `curl_easy_option` keyword; Deps: option validation layer. Integration role: defensive API bounds checking. Risks: overflow/memory abuse. Study: inspect lib test for boundary lengths.

### `test1912`
Purpose: cross-validate gcc typecheck macros vs option type metadata. Symbols/config: keyword `typecheck`; Deps: compile-time option typing support. Integration role: API misuse prevention at compile time. Risks: mismatched macro/type definitions. Study: static consistency guard.

### `test1913`
Purpose: FTP `CURLOPT_NOBODY` when file missing (`SIZE 550`) should map to `78` remote file not found. Symbols/config: servercmd `REPLY SIZE 550`; Deps: FTP metadata-only path. Integration role: proper error mapping in HEAD-like FTP mode. Risks: wrong success/failure classification. Study: no data transfer attempted.

### `test1914`
Purpose: FTP `NOBODY + FILETIME` missing file via `MDTM 550` also returns `78`. Symbols/config: variant of 1913 with filetime query; Deps: FTP MDTM path. Integration role: consistent not-found semantics across metadata ops. Risks: differing codes by option combination. Study: same error expectation.

### `test1915`
Purpose: HSTS read/write callback APIs including abort behavior. Symbols/config: `CURLOPT_HSTSREADFUNCTION`, expected second request `42` aborted by callback; Deps: HSTS callback API + connection attempts. Integration role: callback contract and iteration data format. Risks: callback misordering/abort not honored. Study: stdout enumerates callback-fed entries and return codes.

### `test1916`
Purpose: MQTT PUBLISH with no `POSTFIELDSIZE` set (empty payload semantics). Symbols/config: topic `%20`, binary trace; Deps: MQTT protocol layer. Integration role: publish frame construction defaults. Risks: wrong payload length/flags. Study: trace includes CONNECT, PUBLISH, DISCONNECT.

### `test1917`
Purpose: MQTT with `CURLOPT_POST` set should error (`43`) and avoid publish. Symbols/config: features include `http` to expose POST option; Deps: option compatibility checks. Integration role: invalid option combination handling for MQTT. Risks: silent misuse sending malformed packets. Study: only CONNECT/CONNACK before error.

### `test1918`
Purpose: `curl_easy_option_by_name/id` lookup APIs smoke test. Symbols/config: introspection APIs; Deps: option metadata table. Integration role: dynamic option reflection stability. Risks: wrong mappings/null lookups. Study: verify no unexpected stdout/errors.

### `test1919`
Purpose: connection reuse with `CURLOPT_XOAUTH2_BEARER` (historical leak regression). Symbols/config: repeated GETs with bearer token; Deps: auth header caching + connection reuse. Integration role: memory/security stability under reuse. Risks: leaks or missing auth on reused connection. Study: both requests include bearer.

### `test192`
Purpose: `%{num_connects}` write-out for single simple transfer should be `1`. Symbols/config: `-w`; Deps: connection accounting metrics. Integration role: telemetry accuracy. Risks: miscount due reuse bookkeeping. Study: body + trailing `1`.

### `test1920`
Purpose: load cookies, perform transfer, reset handle before cleanup, persist merged cookies. Symbols/config: initial cookie file + received cookie + lib tool reset path; Deps: cookie store + reset semantics. Integration role: persistence across reset lifecycle. Risks: lost in-memory cookies or stale file state. Study: output file contains both original and new cookie.

### `test1921`
Purpose: URL API behavior when starting URL lacks scheme then redirect applies default scheme. Symbols/config: stdout expected `https://example.com/newpath`; Deps: urlapi redirect resolver. Integration role: default scheme inference on redirects. Risks: incorrect scheme fallback. Study: no server protocol asserts (tool-driven logic).

### `test193`
Purpose: `%{num_connects}` with redirect requiring new connection should report `2`. Symbols/config: `-L -w`; Deps: redirect + connection accounting. Integration role: metric correctness across redirections. Risks: undercount/overcount on bounced connections. Study: stdout ends with `2`.

### `test1933`
Purpose: AWS SigV4 custom provider with credentials from URL; signature across redirectable request. Symbols/config: `CURLOPT_AWS_SIGV4`, `Debug` time control, host remap; Deps: crypto+aws signer. Integration role: canonical request/signature generation. Risks: wrong credential scope/header names. Study: verify `Authorization`/`X-Xxx-Date`.

### `test1934`
Purpose: AWS SigV4 with two provider tokens (`provider1:provider2` style behavior). Symbols/config: signed header uses `x-yyy-date`; Deps: signer provider parsing. Integration role: provider-name splitting semantics. Risks: wrong date-header prefix. Study: compare with 1933.

### `test1935`
Purpose: AWS SigV4 with explicit region in provider string. Symbols/config: credential scope contains `/rrr/`; Deps: signer scope builder. Integration role: region override handling. Risks: wrong region in signature scope. Study: expected signature changes accordingly.

### `test1936`
Purpose: AWS SigV4 with explicit region+service. Symbols/config: scope `/rrr/sss/`; Deps: same signer path. Integration role: full scope customization. Risks: misordered scope fields. Study: verify auth header scope format.

### `test1937`
Purpose: AWS SigV4 signing for HTTP POST payload. Symbols/config: provider prefixes, `Content-Length: 8`, body `postData`; Deps: payload hashing + signer. Integration role: body-including signature correctness. Risks: payload hash mismatch. Study: signed headers include content-type/host/date.

### `test1938`
Purpose: AWS SigV4 POST with binary payload including NUL byte. Symbols/config: `%hex[post%00Data]`; Deps: binary-safe hashing/canonicalization. Integration role: non-text payload signing correctness. Risks: truncation at NUL. Study: signature differs from text payload case.

### `test1939`
Purpose: cleanup path safety when easy handle is cleaned during CONNECT state without `multi_remove_handle`. Symbols/config: HTTPS via HTTP proxy in lib test; Deps: multi/easy lifecycle code. Integration role: crash/leak prevention in abnormal teardown. Risks: dangling sockets/state. Study: stability-focused, no protocol assertions.

### `test194`
Purpose: resume request beyond EOF with `--fail` should still return success when server replies `416` with matching total size. Symbols/config: `Range: 87-`, `Content-Range: */87`; Deps: range resume logic. Integration role: treat already-complete download as success. Risks: false failure for valid complete state. Study: expected errorcode `0`.

### `test1940`
Purpose: `curl_easy_header` API parsing of folded/trailing/blank/multi headers. Symbols/config: messy headers + multiple `Set-Cookie`; Deps: headers API. Integration role: normalized header retrieval semantics. Risks: whitespace/fold parsing bugs. Study: stdout lists normalized values and indexed duplicates.

### `test1941`
Purpose: `curl_easy_header` includes CONNECT response headers alongside origin headers in proxy scenario. Symbols/config: CONNECT server/folding plus final response; Deps: proxy + headers-api integration. Integration role: origin vs proxy header visibility correctness. Risks: missing proxy headers in API. Study: stdout includes both sets.

### `test1942`
Purpose: `curl_easy_header` with interim `100 Continue` should allow accessing both 1xx and final headers. Symbols/config: combined 100 + 200 response stream; Deps: headers-api response index handling. Integration role: multi-response header storage. Risks: 1xx dropped unexpectedly. Study: stdout shows final then interim server/date.

### `test1943`
Purpose: `curl_easy_header` with chunked trailers should expose trailer headers. Symbols/config: header `Trailer: server`, final trailer `Server: sent-as-trailer`; Deps: chunked parser + headers-api. Integration role: trailer propagation to header API. Risks: trailer loss/ordering bugs. Study: stdout shows both original and trailer Server values.

### `test1944`
Purpose: `curl_easy_header` after redirect defaults to final response headers. Symbols/config: 302 then 200 with different cookies/server; Deps: headers-api redirect scoping. Integration role: current-response selection behavior. Risks: stale first-hop headers returned by default. Study: stdout shows second response only.

### `test1945`
Purpose: `curl_easy_nextheader` iteration across CONNECT and server headers. Symbols/config: indexed `(n/total)` outputs; Deps: iterator API + proxy integration. Integration role: deterministic traversal of multiple header origins. Risks: missing/duplicate iteration entries. Study: ordered list includes CONNECT then origin headers.

### `test1946`
Purpose: `curl_easy_header` redirect mode retrieving headers from first request specifically. Symbols/config: lib1940 variant; Deps: API request-index selection. Integration role: historical response header access. Risks: inability to inspect pre-redirect headers. Study: stdout shows first-hop values.

### `test1947`
Purpose: `curl_easy_nextheader` counts on second transfer after first had redirects. Symbols/config: two URLs, stdout `count = 2` then `count = 1`; Deps: per-transfer header store reset. Integration role: isolation between sequential transfers. Risks: leftover headers contaminating next transfer. Study: count-based regression check.

### `test1948`
Purpose: handle reuse where `CURLOPT_UPLOAD` then `CURLOPT_POST`; verify method/body switch works. Symbols/config: first PUT then POST with same payload; Deps: method option state transitions. Integration role: easy-handle option mutation correctness. Risks: stale method flags/body semantics. Study: protocol shows PUT then POST.

### `test195`
Purpose: FTP login denied after PASS with transient wording maps to `67`. Symbols/config: `REPLY PASS 530 temporarily not available`; Deps: FTP auth error mapping. Integration role: login failure classification. Risks: retrying non-retryable auth failures. Study: stops after USER/PASS.

### `test1955`
Purpose: AWS SigV4 canonicalization without `X-...-Content-Sha256` header. Symbols/config: many custom headers/case/whitespace; Deps: canonical header normalization. Integration role: signer behavior when content-sha header absent. Risks: signature mismatch due whitespace/case folding errors. Study: signed header list order is key.

### `test1956`
Purpose: AWS SigV4 with empty-payload hash header provided. Symbols/config: `X-Xxx-Content-Sha256: e3b0...`; Deps: signer includes provided content hash. Integration role: canonical signed header inclusion. Risks: recompute/override caller-provided hash incorrectly. Study: signature and signed header set includes content-sha.

### `test1957`
Purpose: AWS SigV4 with arbitrary payload hash string value. Symbols/config: `X-Xxx-Content-Sha256: arbitrary`; Deps: signer treats header value as-is. Integration role: non-AWS provider compatibility. Risks: forced validation against hex causing breakage. Study: signature deterministic from literal value.

### `test1958`
Purpose: AWS SigV4 content-sha header with surrounding whitespace should canonicalize same as trimmed value. Symbols/config: tab/space around `arbitrary`; Deps: header trimming rules. Integration role: canonical header whitespace normalization. Risks: signature instability from insignificant whitespace. Study: matches 1957 signature.

### `test1959`
Purpose: AWS SigV4 with very long content-sha header value. Symbols/config: duplicated long hash string; Deps: header buffer handling + signer. Integration role: long-header robustness. Risks: truncation/overflow. Study: signature computed with full value.

### `test196`
Purpose: FTP transient login error `430` with `--retry 1` should retry once then fail `67`, `num_retries=1`. Symbols/config: two USER/PASS cycles; Deps: FTP retry classifier. Integration role: retry policy for transient FTP errors. Risks: no retry or excessive retries. Study: write-out retry count.

### `test1960`
Purpose: application-supplied already-connected socket via `CURLOPT_SOCKOPTFUNCTION` path. Symbols/config: precheck hook, `CURL_SOCKOPT_ALREADY_CONNECTED`; Deps: socket callback API. Integration role: external socket handoff support. Risks: wrong socket state assumptions. Study: normal GET over provided socket.

### `test1964`
Purpose: AWS SigV4 with caller-set date header (`X-Xxx-Date`) manually. Symbols/config: no `Debug` feature, still deterministic expected header; Deps: signer respects/uses provided date. Integration role: user-controlled timestamp signing. Risks: signer overwriting manual date. Study: verify exact auth signature for supplied date.

### `test1965`
Purpose: `curl_url_set()` scheme validation accept/reject matrix. Symbols/config: stdout lists accepted/rejected schemes and length limit edge. Deps: URL API scheme parser. Integration role: strict RFC-like scheme validation. Risks: unsafe/invalid scheme acceptance. Study: notable max-length boundary and first-char rules.

### `test1966`
Purpose: netrc+digest auth with redirect to different origin must not send first-origin creds to second host. Symbols/config: two machine entries in netrc, `--digest -L`; Deps: netrc resolver + auth scoping across redirects. Integration role: credential isolation security. Risks: credential leakage cross-origin. Study: redirected request has no Authorization.

### `test197`
Purpose: `--retry` on HTTP `503` to stdout, succeeds on second attempt. Symbols/config: first `503`, second `200`; Deps: retry-on-503 policy. Integration role: transient service error recovery. Risks: retry not triggered when output goes stdout. Study: combined stdout contains both responses.

### `test1970`
Purpose: AWS S3-style SigV4 `PUT` upload with `INFILESIZE=0`. Symbols/config: `x-amz-content-sha256` empty hash, `Content-Length:0`; Deps: AWS signer + upload path. Integration role: empty-upload canonicalization. Risks: wrong payload hash/header set. Study: signed headers include content-type/host/date/hash.

### `test1971`
Purpose: AWS S3-style SigV4 upload with unknown size uses `UNSIGNED-PAYLOAD` and chunked TE. Symbols/config: `Expect:100-continue`, `Transfer-Encoding: chunked`; Deps: signer + unknown-length upload logic. Integration role: streaming upload signing policy. Risks: incorrect signed payload mode. Study: header value and auth signature alignment.

### `test1972`
Purpose: AWS S3-style SigV4 for MIMEPOST uses `UNSIGNED-PAYLOAD`. Symbols/config: deterministic multipart boundary via `CURL_ENTROPY`; Deps: mimepost + signer. Integration role: form upload signing behavior. Risks: boundary nondeterminism affecting signature tests. Study: fixed body fixture with expected signature.

### `test1973`
Purpose: AWS S3-style SigV4 for POSTFIELDS signs actual payload hash. Symbols/config: body `post fields`, explicit hash in header; Deps: signer + postfields path. Integration role: payload hash correctness for simple POST. Risks: hashing wrong bytes. Study: compare with unsigned modes (1971/1972).

### `test1974`
Purpose: AWS S3-style SigV4 GET signs empty payload hash and minimal headers. Symbols/config: `SignedHeaders=host;x-amz-content-sha256;x-amz-date`; Deps: signer GET path. Integration role: baseline GET signature format. Risks: unnecessary headers in canonical request. Study: canonical minimal set.

### `test1975`
Purpose: AWS S3-style upload with caller-provided `X-Amz-Content-Sha256` and unknown size chunked upload. Symbols/config: `Transfer-Encoding: chunked`, `Expect: 100-continue`; Deps: signer respecting provided hash. Integration role: override behavior when user sets payload hash. Risks: conflicting internal hash mode. Study: signature equals empty-hash expected scope.

### `test1976`
Purpose: AWS canonical header sorting with mixed-case custom headers. Symbols/config: `X-Amz-Meta-Test-Two` vs `x-amz-meta-test`; Deps: canonicalization sorter. Integration role: case-insensitive sort and signed header ordering. Risks: ordering bugs causing auth failures. Study: signature stripped; header order is target.

### `test1977`
Purpose: `CURLOPT_CURLU` updates and `CURLINFO_EFFECTIVE_URL` reporting across multiple transfers (bug #15984). Symbols/config: three requests with query mutations; Deps: URL API + effective URL reporting. Integration role: accurate post-transfer URL observability. Risks: stale effective URL after URL object edits. Study: stdout sequence verifies updates.

### `test1978`
Purpose: AWS canonical request handling of duplicate and malformed-ish headers (no-colon/value-less). Symbols/config: many repeated/mixed-case headers; Deps: signer canonical header merging rules. Integration role: robust canonicalization with duplicates. Risks: duplicate handling inconsistency/security bypass. Study: signed header list includes normalized unique names.

### `test1979`
Purpose: SigV4 `canon_string` unit tests. Symbols/config: unittest aws-sigv4. Deps: canonical string builder. Integration role: core signing deterministic correctness. Risks: subtle canonical string bugs cascade into auth failures. Study: inspect unit vectors.

### `test198`
Purpose: `--retry` on 503 with output to file (not stdout), success on second attempt. Symbols/config: datacheck only final 200 body. Deps: retry + file output behavior. Integration role: retry semantics independent of output target. Risks: first failure content polluting final output. Study: protocol shows two GETs.

### `test1980`
Purpose: SigV4 `canon_query` unit tests. Symbols/config: unittest aws-sigv4. Deps: query canonicalizer. Integration role: percent-encoding/sort correctness. Risks: signature mismatch on query-heavy requests. Study: verify edge cases in unit vectors.

### `test1981`
Purpose: `%time{...}` write-out formatting with fixed test time source. Symbols/config: `CURL_TIME=1754037103`, format `%d/%b/%Y ... %z %Z`; Deps: write-out time formatter. Integration role: deterministic timestamp formatting API. Risks: timezone/fraction formatting regressions. Study: expected UTC formatted output.

### `test1982`
Purpose: IMAP two requests over reused connection with option changes (MAILINDEX then UID). Symbols/config: URL auth variants incl `AUTH=XOAUTH2`, servercmd custom LOGIN response; Deps: IMAP state + connection reuse. Integration role: per-request option updates without reconnect. Risks: stale request parameters/auth confusion. Study: single LOGIN then FETCH + UID FETCH.

### `test1983`
Purpose: HTTP `DELETE` + `--follow` on `303` should switch to `GET`. Symbols/config: `-X DELETE --follow`; Deps: redirect method rewrite logic. Integration role: 303 semantic compliance for non-GET methods. Risks: repeating DELETE on redirected resource. Study: first DELETE then GET.

### `test1984`
Purpose: HTTP `PUT` + `--follow` on `303` should switch to `GET` after upload. Symbols/config: upload file body, redirected GET; Deps: redirect rewrite + upload handling. Integration role: avoid replaying large uploads after 303. Risks: duplicate uploads. Study: first PUT with body then GET.

### `test199`
Purpose: combine `-d`, `-G`, and URL globbing `{}`. Symbols/config: query data appended to each expanded URL; Deps: globbing + GET-with-data conversion. Integration role: option interplay across multiple generated URLs. Risks: body accidentally sent instead of query, or only first URL modified. Study: two GETs each with identical query string.

### `test2`
Purpose: basic HTTP GET with explicit user:password sends Basic auth header. Symbols/config: `-u fake:user`; Deps: HTTP basic auth encoder. Integration role: baseline auth behavior sanity check. Risks: missing/incorrect Authorization header. Study: exact base64 credential in request.

