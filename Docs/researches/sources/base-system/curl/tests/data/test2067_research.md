# Research: sources/base-system/curl/tests/data/test2067

Source group: `group-001383-b33522d612e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/curl/tests/data/test20`
Purpose: DNS failure path for HTTP to non-existing host.  
Symbols/config: `--ipv4 non-existing-host.haxx.se.`, expected `errorcode 6` (`CURLE_COULDNT_RESOLVE_HOST`).  
Deps/integration/risk: `http` feature only; validates resolver error mapping and prevents false connect attempts.

### `sources/base-system/curl/tests/data/test200`
Purpose: baseline `file://` read.  
Symbols/config: `file://localhost...`, inline file fixture, no explicit verify body.  
Deps/integration/risk: `file` server path handling; detects regressions in local file URL parsing and content read.

### `sources/base-system/curl/tests/data/test2000`
Purpose: multiprotocol transfer sequencing (FTP then FILE).  
Symbols/config: command includes two URLs; verifies FTP control transcript and concatenated stdout.  
Deps/integration/risk: `ftp` + `file`; catches cross-protocol state leakage and output ordering bugs.

### `sources/base-system/curl/tests/data/test2001`
Purpose: HTTP GET + FTP RETR + FILE chaining.  
Symbols/config: three URLs in one command; verifies HTTP headers, FTP control flow, merged stdout.  
Deps/integration/risk: `http`,`ftp`,`file`; ensures protocol transitions preserve per-transfer behavior.

### `sources/base-system/curl/tests/data/test2002`
Purpose: extend multiprotocol chain with TFTP RRQ.  
Symbols/config: adds `tftp://...//%TESTNUMBER0003`, verifies TFTP request fields plus prior HTTP/FTP traces.  
Deps/integration/risk: `http`,`ftp`,`file`,`tftp`; catches shared-handle reuse defects across 4 protocols.

### `sources/base-system/curl/tests/data/test2003`
Purpose: stress multi-URL ordering forward then reverse.  
Symbols/config: 8 URLs total; protocol verify expects repeated TFTP/FTP/HTTP sequences.  
Deps/integration/risk: same 4 protocols; validates connection/state reuse boundaries and output ordering stability.

### `sources/base-system/curl/tests/data/test2004`
Purpose: multiprotocol with SSH-family and TFTP/file round-trip.  
Symbols/config: `--key/--pubkey`, `sftp://`, `scp://`, `--insecure` on final TFTP; stdout repetition checks.  
Deps/integration/risk: `tftp`,`sftp`,`scp`,`file`; catches credential reuse and backend switching issues.

### `sources/base-system/curl/tests/data/test2005`
Purpose: `.netrc` machine match when only password exists (no username).  
Symbols/config: `--netrc-optional --netrc-file`, netrc entry with `password` only; verifies `Authorization: Basic :password`.  
Deps/integration/risk: HTTP auth parser + netrc parser; tests unusual credential synthesis.

### `sources/base-system/curl/tests/data/test2006`
Purpose: netrc + proxy + redirect with bearer token behavior.  
Symbols/config: `--oauth2-bearer ... -L -x ... --netrc`; first request has Bearer, redirected request does not.  
Deps/integration/risk: `proxy` feature; prevents auth-header over-forwarding across redirect targets.

### `sources/base-system/curl/tests/data/test2007`
Purpose: reject malformed SFTP quote command syntax.  
Symbols/config: `-Q "mkdir /tmp/test trailing_garbage"`, expected `errorcode 21`.  
Deps/integration/risk: `sftp`; validates quote parser strictness and command argument validation.

### `sources/base-system/curl/tests/data/test2008`
Purpose: `--proto-default` with schemeless host beginning with `ftp`.  
Symbols/config: `ftp.test --proto-default=http -G -d hello`, proxy mode verify shows HTTP GET URL form.  
Deps/integration/risk: protocol inference + query appending; avoids accidental FTP interpretation.

### `sources/base-system/curl/tests/data/test2009`
Purpose: proxy creds from env across HTTP→HTTPS redirect.  
Symbols/config: `http_proxy` includes creds, `https_proxy` no creds, `--follow --proxy-insecure`; expected CONNECT then `errorcode 7`.  
Deps/integration/risk: proxy auth scoping by scheme; ensures no credential bleed to second proxy.

### `sources/base-system/curl/tests/data/test201`
Purpose: missing local file failure.  
Symbols/config: nonexistent `file://...`, expected `errorcode 37`.  
Deps/integration/risk: file backend error mapping (`CURLE_FILE_COULDNT_READ_FILE`-class behavior).

### `sources/base-system/curl/tests/data/test2010`
Purpose: `--proxy-user` applied to both HTTP and HTTPS proxy hops.  
Symbols/config: env proxies without creds + `--proxy-user batman:robin`; verify auth on GET and CONNECT.  
Deps/integration/risk: proxy auth propagation consistency across redirect and tunnel setup.

### `sources/base-system/curl/tests/data/test2011`
Purpose: env proxy creds with `--location-trusted` cross-scheme redirect behavior.  
Symbols/config: auth present on initial proxy GET, absent on CONNECT to redirected host; `errorcode 7`.  
Deps/integration/risk: location-trusted vs proxy-auth policy boundary.

### `sources/base-system/curl/tests/data/test2012`
Purpose: upload-glob with URL list from `--url @file`.  
Symbols/config: `-T 'upload{1,2}' --url @urls`, dual `--output`; protocol shows two PUT then one GET.  
Deps/integration/risk: glob expansion + URL-file ingestion interaction.

### `sources/base-system/curl/tests/data/test2013`
Purpose: upload glob against explicit URL arguments.  
Symbols/config: `-T 'upload{1,2}' url1 url2`; verify second upload still targets first URL.  
Deps/integration/risk: transfer-to-URL pairing semantics and legacy behavior lock-in.

### `sources/base-system/curl/tests/data/test2014`
Purpose: output filename templating via named upload glob variable.  
Symbols/config: `-T '%LOGDIR/upload{%LThej%GT1,2}' --output out-#%LThej%GT`; verifies distinct output files.  
Deps/integration/risk: glob variable substitution in output naming.

### `sources/base-system/curl/tests/data/test202`
Purpose: two `file://` URLs concatenated to stdout.  
Symbols/config: lowercase and uppercase `FILE://` variants; stdout duplicated.  
Deps/integration/risk: scheme case-insensitivity and repeated local reads.

### `sources/base-system/curl/tests/data/test2023`
Purpose: libcurl Basic auth retry logic with alternating wrong/right passwords.  
Symbols/config: `<tool>lib2023</tool>`, sequence `%TESTNUMBER0100...0500`, expected Authorization headers per request.  
Deps/integration/risk: auth cache and retry state correctness over multiple transactions.

### `sources/base-system/curl/tests/data/test2024`
Purpose: switch from Basic to Digest when both offered.  
Symbols/config: `features: crypto digest !SSPI`, deterministic digest responses in verify.  
Deps/integration/risk: auth scheme preference and challenge-order independence.

### `sources/base-system/curl/tests/data/test2025`
Purpose: switch from Basic to NTLM with full NTLM handshake retries.  
Symbols/config: `features: NTLM SSL !SSPI`, verifies Type1/Type3 message sequence.  
Deps/integration/risk: NTLM state machine and fallback behavior.

### `sources/base-system/curl/tests/data/test2026`
Purpose: switch from Digest to Basic under mixed challenges.  
Symbols/config: verify includes initial unauthenticated requests then digest attempts then basic.  
Deps/integration/risk: negative digest detection and fallback selection.

### `sources/base-system/curl/tests/data/test2027`
Purpose: Digest-only retry behavior, including duplicate retry edge case.  
Symbols/config: comments document known duplicate `400` request rationale; verify includes repeated request.  
Deps/integration/risk: captures legacy/expected digest failure-detection quirk.

### `sources/base-system/curl/tests/data/test2028`
Purpose: switch from Digest to NTLM across repeated failures/successes.  
Symbols/config: `features: NTLM + digest`, mixed challenge ordering across responses.  
Deps/integration/risk: concurrent auth-scheme negotiation stability.

### `sources/base-system/curl/tests/data/test2029`
Purpose: switch from NTLM to Basic.  
Symbols/config: NTLM handshake failures followed by Basic fallback successes.  
Deps/integration/risk: fallback boundaries after NTLM intermediate messages.

### `sources/base-system/curl/tests/data/test203`
Purpose: support `file:/path` single-slash form.  
Symbols/config: `MSYS2_ARG_CONV_EXCL=file:` to avoid shell path conversion.  
Deps/integration/risk: URL parser normalization and platform shell interaction.

### `sources/base-system/curl/tests/data/test2030`
Purpose: switch from NTLM to Digest with documented duplicate digest retry quirk.  
Symbols/config: mixed NTLM challenge + digest realm flow; verify includes duplicate digest request.  
Deps/integration/risk: multi-auth failover under complicated challenge sequences.

### `sources/base-system/curl/tests/data/test2031`
Purpose: pure NTLM retry matrix for wrong/right credentials.  
Symbols/config: repeated Type1/Type3 flows across five subcases.  
Deps/integration/risk: NTLM auth cache separation by credential set.

### `sources/base-system/curl/tests/data/test2032`
Purpose: NTLM connection mapping behavior (marked flaky/timing-dependent).  
Symbols/config: `<tool>lib2032</tool>`, datacheck on connection IDs, auth mix Basic then NTLM.  
Deps/integration/risk: connection association under auth negotiation; timing fragility documented.

### `sources/base-system/curl/tests/data/test2033`
Purpose: HTTPS public key pinning with DER key on Schannel.  
Symbols/config: `CURL_SSL_BACKEND=schannel`, `--pinnedpubkey ...pub.der`, `--ssl-revoke-best-effort`.  
Deps/integration/risk: Schannel pinning path and revocation-strategy compatibility.

### `sources/base-system/curl/tests/data/test2034`
Purpose: HTTPS DER pinning on non-Schannel backends.  
Symbols/config: `features: SSLpinning !Schannel`; same DER pubkey path.  
Deps/integration/risk: cross-backend parity for DER pin verification.

### `sources/base-system/curl/tests/data/test2035`
Purpose: fail on wrong DER pinned key while cert CN is valid.  
Symbols/config: `--pinnedpubkey test-localhost.der`, expected `errorcode 90`.  
Deps/integration/risk: ensures pinning failure is authoritative over CA/CN success.

### `sources/base-system/curl/tests/data/test2037`
Purpose: HTTPS PEM public key pinning success (non-Schannel).  
Symbols/config: `--pinnedpubkey ...pub.pem`.  
Deps/integration/risk: PEM pin parsing path.

### `sources/base-system/curl/tests/data/test2038`
Purpose: fail on wrong PEM pin despite valid cert CN.  
Symbols/config: `--pinnedpubkey test-localhost.pem`, expected `90`.  
Deps/integration/risk: rejects cert-file-as-pin misuse.

### `sources/base-system/curl/tests/data/test2039`
Purpose: netrc `default` precedence/override in FTP login selection.  
Symbols/config: netrc has `default` plus multiple machine entries for same host; expected login is default creds.  
Deps/integration/risk: netrc matching precedence correctness.

### `sources/base-system/curl/tests/data/test204`
Purpose: local “upload” via `file://` destination.  
Symbols/config: `-T upload -> file://...result...`; verify output file contents.  
Deps/integration/risk: file backend write-path and overwrite semantics.

### `sources/base-system/curl/tests/data/test2040`
Purpose: `--next` auth isolation, disable Basic for second request.  
Symbols/config: `-u ... --next --no-basic ...`; verify second request lacks Authorization.  
Deps/integration/risk: per-transfer option reset boundaries.

### `sources/base-system/curl/tests/data/test2041`
Purpose: HTTPS pinning via `sha256//` form.  
Symbols/config: `%sha256b64file[...]` expansion in `--pinnedpubkey`.  
Deps/integration/risk: hash-format pin parser and verifier.

### `sources/base-system/curl/tests/data/test2042`
Purpose: fail on wrong `sha256//` pin value.  
Symbols/config: hardcoded mismatched hash, expected `errorcode 90`.  
Deps/integration/risk: false-positive pin acceptance guard.

### `sources/base-system/curl/tests/data/test2043`
Purpose: Schannel revocation disable option behavior.  
Symbols/config: `--ssl-no-revoke -I https://revoked.badssl.com/`, expected success code `0`.  
Deps/integration/risk: external-network style semantics; policy toggle correctness.

### `sources/base-system/curl/tests/data/test2044`
Purpose: invalid `--proto-default` value handling.  
Symbols/config: `--proto-default DOESNOTEXIST`, expected `errorcode 1`.  
Deps/integration/risk: CLI option validation.

### `sources/base-system/curl/tests/data/test2045`
Purpose: schemeless URL must honor `--proto-default ftp`.  
Symbols/config: polyglot FTP welcome crafted to detect HTTP fallback; expect `errorcode 8` on FTP path.  
Deps/integration/risk: protocol default routing regression detector.

### `sources/base-system/curl/tests/data/test2046`
Purpose: IDN host connection reuse with redirect and write-out stats.  
Symbols/config: punycode via `--resolve`, `-L -w %{num_connects}...`; expects one connect.  
Deps/integration/risk: IDN canonicalization + reuse consistency.

### `sources/base-system/curl/tests/data/test2047`
Purpose: IDN reuse over HTTP proxy.  
Symbols/config: proxied absolute-form requests with punycoded host; `-w` counters verify one connection.  
Deps/integration/risk: proxy request-target + IDN normalization.

### `sources/base-system/curl/tests/data/test2048`
Purpose: pin mismatch must fail even with `--insecure`.  
Symbols/config: `--insecure` + wrong `--pinnedpubkey`, expect `90`.  
Deps/integration/risk: confirms pinning is independent security gate.

### `sources/base-system/curl/tests/data/test2049`
Purpose: `--connect-to` mapping variants (host/port wildcard combinations).  
Symbols/config: four forms `::`, `:port:`, `host::`, `host:port:`; Host headers stay original.  
Deps/integration/risk: routing override parser correctness.

### `sources/base-system/curl/tests/data/test205`
Purpose: `file://` upload failure to nonexistent destination directory.  
Symbols/config: `-T ... file://.../nonexisting/...`, expected `errorcode 23`.  
Deps/integration/risk: local write error propagation.

### `sources/base-system/curl/tests/data/test2050`
Purpose: `--connect-to` through HTTP proxy tunnel auto-mode.  
Symbols/config: verify CONNECT target uses mapped host, then GET uses original Host.  
Deps/integration/risk: connect-to + proxytunnel interplay.

### `sources/base-system/curl/tests/data/test2051`
Purpose: connection reuse with and without equivalent `--connect-to`.  
Symbols/config: three sequential requests with `%{num_connects}` outputs `1,0,0`.  
Deps/integration/risk: conn cache key normalization for connect-to equivalence.

### `sources/base-system/curl/tests/data/test2052`
Purpose: do not mix connections between plain resolve and connect-to overrides.  
Symbols/config: first uses `--resolve`, second uses `--connect-to`; both report new connect (`1`,`1`).  
Deps/integration/risk: cache partitioning by routing override source.

### `sources/base-system/curl/tests/data/test2053`
Purpose: `--connect-to` with literal IPv4/IPv6 URL hosts.  
Symbols/config: URL hosts `10.0.0.1` and `[fc00::1]`; mapped backend endpoint shared.  
Deps/integration/risk: IP-literal parsing in connect-to match logic.

### `sources/base-system/curl/tests/data/test2054`
Purpose: first matching `--connect-to` rule wins.  
Symbols/config: multiple conflicting rules per transfer; verify host headers reflect requested URLs.  
Deps/integration/risk: deterministic rule-order semantics.

### `sources/base-system/curl/tests/data/test2055`
Purpose: chained SOCKS preproxy + HTTP proxy with connect-to.  
Symbols/config: `--preproxy socks5://... -x http://... --connect-to ...`; verify HTTP CONNECT tunnel target.  
Deps/integration/risk: layered proxy stack routing.

### `sources/base-system/curl/tests/data/test2056`
Purpose: HTTP Negotiate auth using stub krb5 creds (single-shot success).  
Symbols/config: `CURL_STUB_GSS_CREDS="KRB5_Alice"`, `--negotiate`; verify Negotiate token emission.  
Deps/integration/risk: GSS token generation path and header formatting.

### `sources/base-system/curl/tests/data/test2057`
Purpose: HTTP Negotiate stub NTLM-like multi-step exchange.  
Symbols/config: `CURL_STUB_GSS_CREDS="NTLM_Alice"`; 401 then 200 with two Authorization headers.  
Deps/integration/risk: SPNEGO continuation handling.

### `sources/base-system/curl/tests/data/test2058`
Purpose: digest SHA-256 with proxy, resumed upload, and custom method `GET`.  
Symbols/config: `-C 2 -X GET -T file --digest -x proxy`, checks `Content-Range` and auth response hash.  
Deps/integration/risk: auth negotiation with resumed body semantics under proxy.

### `sources/base-system/curl/tests/data/test2059`
Purpose: same as 2058 plus `userhash=true` challenge.  
Symbols/config: digest Authorization uses hashed username.  
Deps/integration/risk: RFC7616 userhash support in proxied/resumed scenario.

### `sources/base-system/curl/tests/data/test206`
Purpose: proxy CONNECT Digest authentication flow.  
Symbols/config: first 407 then CONNECT with `Proxy-Authorization: Digest ...`; then tunneled GET.  
Deps/integration/risk: digest nonce/uri computation for CONNECT target.

### `sources/base-system/curl/tests/data/test2060`
Purpose: digest with algorithm `SHA-512-256` in resumed/proxy upload scenario.  
Symbols/config: challenge algorithm and expected response hash updated accordingly.  
Deps/integration/risk: SHA-512-256 support in digest auth engine.

### `sources/base-system/curl/tests/data/test2061`
Purpose: RFC7616 SHA-256 Digest (GET).  
Symbols/config: initial 401 then authenticated retry with `algorithm=SHA-256`.  
Deps/integration/risk: baseline SHA-256 digest implementation.

### `sources/base-system/curl/tests/data/test2062`
Purpose: RFC7616 SHA-512-256 Digest (GET, userhash false).  
Symbols/config: challenge `algorithm="SHA-512-256"`; plain username in Authorization.  
Deps/integration/risk: alternative hash algorithm path.

### `sources/base-system/curl/tests/data/test2063`
Purpose: SHA-256 Digest with `userhash=true`.  
Symbols/config: hashed `username=` plus `userhash=true` token.  
Deps/integration/risk: username hashing correctness.

### `sources/base-system/curl/tests/data/test2064`
Purpose: bad-password SHA-256 Digest behavior.  
Symbols/config: authenticated retry still sent; server returns second 401.  
Deps/integration/risk: failure handling without client crash/loop.

### `sources/base-system/curl/tests/data/test2065`
Purpose: bad-password SHA-512-256 Digest behavior.  
Symbols/config: algorithm variant of 2064.  
Deps/integration/risk: bad-credential path for SHA-512-256.

### `sources/base-system/curl/tests/data/test2066`
Purpose: bad-password SHA-256 Digest with `userhash=true`.  
Symbols/config: hashed username used even on failing auth.  
Deps/integration/risk: consistency of userhash in failure path.

### `sources/base-system/curl/tests/data/test2067`
Purpose: POST Digest SHA-256 with user-specified `Content-Length`.  
Symbols/config: first auth-probe request must force `Content-Length: 0`, second sends real body length.  
Deps/integration/risk: regression guard for PR #1242 behavior.

### `sources/base-system/curl/tests/data/test2068`
Purpose: same as 2067 for SHA-512-256.  
Symbols/config: digest algorithm changes, content-length semantics identical.  
Deps/integration/risk: algorithm-specific POST/auth probe correctness.

### `sources/base-system/curl/tests/data/test2069`
Purpose: same POST-auth probe test for SHA-256 + `userhash=true`.  
Symbols/config: hashed username and forced zero-length pre-auth POST.  
Deps/integration/risk: combined userhash + POST negotiation path.

### `sources/base-system/curl/tests/data/test207`
Purpose: detect truncated chunked transfer as partial file.  
Symbols/config: chunked response closes early; expected `errorcode 18`.  
Deps/integration/risk: HTTP chunk parser EOF/error mapping.

### `sources/base-system/curl/tests/data/test2070`
Purpose: Schannel `--ssl-revoke-best-effort` behavior on local HTTPS.  
Symbols/config: sets `CURL_SSL_BACKEND=schannel`, uses CA cert and revoke-best-effort.  
Deps/integration/risk: revocation policy path for Schannel backend.

### `sources/base-system/curl/tests/data/test2071`
Purpose: `file://127.0.0.1/...` treated as local file read.  
Symbols/config: hostname `127.0.0.1` variant of localhost semantics.  
Deps/integration/risk: file URL host acceptance rules.

### `sources/base-system/curl/tests/data/test2072`
Purpose: Unix extra-slash `file:////` resolution.  
Symbols/config: precheck excludes Windows/cygwin/dos/msys; validates Unix path behavior.  
Deps/integration/risk: platform-dependent file URL normalization.

### `sources/base-system/curl/tests/data/test2073`
Purpose: multipart formpost reset across `--next`.  
Symbols/config: `-F` with differing filenames, strip multipart boundary variability.  
Deps/integration/risk: MIME state reset between transfers.

### `sources/base-system/curl/tests/data/test2074`
Purpose: OAuth2 bearer header on HTTP GET.  
Symbols/config: `--oauth2-bearer token`; verify `Authorization: Bearer ...`.  
Deps/integration/risk: bearer auth header injection baseline.

### `sources/base-system/curl/tests/data/test2075`
Purpose: reject username/password in URL when disallowed.  
Symbols/config: `--disallow-username-in-url`, expected `errorcode 67`.  
Deps/integration/risk: security hardening for credential-in-URL policies.

### `sources/base-system/curl/tests/data/test2076`
Purpose: digest auth with query component in URI.  
Symbols/config: URL `...?query`; digest `uri` must include query string.  
Deps/integration/risk: RFC-consistent `uri` computation.

### `sources/base-system/curl/tests/data/test2077`
Purpose: `--fail --negotiate` against unauthenticated 200 should still succeed.  
Symbols/config: plain 200 response, expected `errorcode 0`.  
Deps/integration/risk: ensures negotiate option alone does not force auth failure.

### `sources/base-system/curl/tests/data/test2078`
Purpose: `--negotiate` with POST data must send actual POST, not empty probe-only behavior.  
Symbols/config: `--data name=value`; verify single POST with `Content-Length: 10`.  
Deps/integration/risk: negotiate + body sending interaction.

### `sources/base-system/curl/tests/data/test2079`
Purpose: Schannel variant of PEM pubkey pinning success.  
Symbols/config: backend forced schannel, pin file `.pub.pem`, revoke-best-effort enabled.  
Deps/integration/risk: Schannel PEM pin support parity.

### `sources/base-system/curl/tests/data/test208`
Purpose: PUT to FTP URL through HTTP proxy.  
Symbols/config: proxy absolute-form request `PUT ftp://...`, includes site Basic auth header.  
Deps/integration/risk: protocol tunneling via proxy and credential forwarding.

### `sources/base-system/curl/tests/data/test2080`
Purpose: reject overly long option token in config file.  
Symbols/config: `-K config` with 20k `D`s; expected `errorcode 2`.  
Deps/integration/risk: config parser bounds checking.

### `sources/base-system/curl/tests/data/test2081`
Purpose: auto-referer generation strips credentials and fragment on redirect.  
Symbols/config: `--location --referer ';auto' --write-out %{referer}` from credentialed URL with `#anchor`.  
Deps/integration/risk: privacy/security for Referer construction.

### `sources/base-system/curl/tests/data/test2082`
Purpose: pre-request callback introspection for HTTP.  
Symbols/config: `<tool>lib2082</tool>`, prints remote/local endpoints and callback return value.  
Deps/integration/risk: callback API wiring before request dispatch.

### `sources/base-system/curl/tests/data/test2083`
Purpose: pre-request callback introspection for FTP.  
Symbols/config: same lib tool, FTP URL target, endpoint info in stdout.  
Deps/integration/risk: callback consistency across protocol handlers.

### `sources/base-system/curl/tests/data/test2084`
Purpose: pre-request callback abort path.  
Symbols/config: URL fragment `#err` triggers callback `Returning = 1`; expected `errorcode 42`.  
Deps/integration/risk: callback-triggered transfer termination mapping.

### `sources/base-system/curl/tests/data/test2085`
Purpose: pre-request callback with redirect follow.  
Symbols/config: `#redir` trigger + 302 response; callback runs on both original and redirected request.  
Deps/integration/risk: callback invocation per redirect hop.

### `sources/base-system/curl/tests/data/test2086`
Purpose: pre-request callback on IPv6 HTTP.  
Symbols/config: `http-ipv6` server, `MSYS2_ARG_CONV_EXCL=*`, fragment `#ipv6`.  
Deps/integration/risk: IPv6 endpoint reporting via callback.

### `sources/base-system/curl/tests/data/test2087`
Purpose: Schannel `sha256//` pinning success variant.  
Symbols/config: backend schannel, pinned hash computed from DER pubkey.  
Deps/integration/risk: hashed pin format support on Schannel.

### `sources/base-system/curl/tests/data/test2088`
Purpose: HTTPS mutual TLS success with explicit client cert/key (non-Schannel).  
Symbols/config: `https-mtls` server, `--cert test-client-eku-only.crt --key ...`.  
Deps/integration/risk: client-auth handshake and EKU-only cert acceptance.

### `sources/base-system/curl/tests/data/test2089`
Purpose: mTLS success with `--insecure` and alternate client cert.  
Symbols/config: `--insecure --cert test-client-cert.crt --key ...`.  
Deps/integration/risk: mTLS client-cert flow independent of server trust checks.

### `sources/base-system/curl/tests/data/test209`
Purpose: proxy CONNECT NTLM authentication (GET through tunnel).  
Symbols/config: two CONNECTs with NTLM Type1/Type3 then tunneled GET.  
Deps/integration/risk: proxy NTLM handshake correctness.

### `sources/base-system/curl/tests/data/test2090`
Purpose: TLS key logging file generation.  
Symbols/config: `SSLKEYLOGFILE=...`, TLS max 1.2, verify `CLIENT_RANDOM` entry via stripfile.  
Deps/integration/risk: debug keylog support and format stability.

### `sources/base-system/curl/tests/data/test2091`
Purpose: Digest realm parsing with OWS and escaped quotes.  
Symbols/config: realms `"OWS Realm"` and `"My \"Cool\" Realm"`; two `--next` requests.  
Deps/integration/risk: robust challenge header parser.

### `sources/base-system/curl/tests/data/test2092`
Purpose: glob range overflow edge near int64 max.  
Symbols/config: range `[9223372036854775806-9223372036854775807]` expected `errorcode 3`.  
Deps/integration/risk: glob numeric boundary handling.

### `sources/base-system/curl/tests/data/test21`
Purpose: invalid combination of request methods/options.  
Symbols/config: `-I -d ... -F ...` together, expected CLI parse failure `2`.  
Deps/integration/risk: option conflict detection.

### `sources/base-system/curl/tests/data/test210`
Purpose: two FTP file RETR in same directory without second `CWD`.  
Symbols/config: repeated URL path; verify one `CWD a`, `CWD path` then dual RETR.  
Deps/integration/risk: FTP path-state reuse optimization.

### `sources/base-system/curl/tests/data/test2100`
Purpose: DoH resolution flow, optionally with HTTPS RR lookup.  
Symbols/config: `--doh-url`, conditional verify blocks `%if HTTPSRR`, stripped family byte for order independence.  
Deps/integration/risk: DNS-over-HTTPS query generation and service-binding logic.

### `sources/base-system/curl/tests/data/test2101`
Purpose: DoH timeout/no-response behavior.  
Symbols/config: DoH server set idle, `-m 1`; expected `errorcode 28,6`.  
Deps/integration/risk: resolver timeout propagation and fallback error reporting.

### `sources/base-system/curl/tests/data/test2102`
Purpose: custom DNS server override successful lookup.  
Symbols/config: `CURL_DNS_SERVER=127.0.0.1:%DNSPORT`, reply contains A and AAAA.  
Deps/integration/risk: built-in resolver override integration.

### `sources/base-system/curl/tests/data/test2103`
Purpose: DNS override failure when A/AAAA are none.  
Symbols/config: same env override; expected resolve `errorcode 6`.  
Deps/integration/risk: NXDOMAIN/no-answer failure mapping.

### `sources/base-system/curl/tests/data/test2104`
Purpose: DNS cache behavior on repeated failing hostname.  
Symbols/config: three URLs same host, verify only one A/AAAA query pair.  
Deps/integration/risk: negative DNS caching correctness.

### `sources/base-system/curl/tests/data/test211`
Purpose: EPSV unsupported fallback to PASV with repeated FTP RETR.  
Symbols/config: server replies `EPSV 500`, verify uses `PASV` then transfers.  
Deps/integration/risk: fallback logic robustness.

### `sources/base-system/curl/tests/data/test212`
Purpose: active mode fallback from EPRT to PORT (IPv6-enabled env).  
Symbols/config: `-P -`, server forces `EPRT 500`, verify strips dynamic addr/port.  
Deps/integration/risk: active-mode compatibility fallback.

### `sources/base-system/curl/tests/data/test213`
Purpose: proxy NTLM CONNECT over HTTP/1.0, then POST through tunnel.  
Symbols/config: `--proxy1.0 --proxytunnel --proxy-ntlm -d postit`.  
Deps/integration/risk: HTTP/1.0 CONNECT behavior with NTLM auth.

### `sources/base-system/curl/tests/data/test214`
Purpose: HTTP URL with escaped braces/backslash path chars.  
Symbols/config: quoted URL `\{\}\/...`, MSYS2 conversion excluded.  
Deps/integration/risk: URL escape processing vs shell escaping.

### `sources/base-system/curl/tests/data/test215`
Purpose: two FTP directory LIST calls without second CWD.  
Symbols/config: trailing `/` URLs; verify single path traversal then dual LIST.  
Deps/integration/risk: directory listing path-state reuse.

### `sources/base-system/curl/tests/data/test216`
Purpose: upload two files to same FTP dir; second uses encoded `..` path token.  
Symbols/config: second URL `%2e%2e...`; verify STOR names resolve as expected.  
Deps/integration/risk: path decoding in upload target handling.

### `sources/base-system/curl/tests/data/test217`
Purpose: proxy CONNECT failure (405) handling and write-out of connect code.  
Symbols/config: `--proxytunnel -w "%{http_code} %{http_connect}"`, expected `errorcode 7`, output `000 405`.  
Deps/integration/risk: CONNECT status reporting paths.

### `sources/base-system/curl/tests/data/test218`
Purpose: force chunked transfer encoding on HTTP PUT upload.  
Symbols/config: `-H "Transfer-Encoding: chunked" -T file`, verify chunk framing.  
Deps/integration/risk: upload framing correctness when TE overridden.

### `sources/base-system/curl/tests/data/test219`
Purpose: unsupported proxy scheme failure behavior.  
Symbols/config: `-x foo://...`, expected connection failure `7`.  
Deps/integration/risk: proxy URL scheme validation path.

### `sources/base-system/curl/tests/data/test22`
Purpose: very long HTTP URL acceptance (>10k chars).  
Symbols/config: `%repeat[11000 x a]%` in path.  
Deps/integration/risk: URL length handling and request construction limits.

### `sources/base-system/curl/tests/data/test220`
Purpose: gzip auto-decompression with `--compressed`.  
Symbols/config: `Content-Encoding: GZIP`, verify decoded body and size via `%{size_delivered}` to stderr.  
Deps/integration/risk: decompression correctness and accounting.

### `sources/base-system/curl/tests/data/test2200`
Purpose: MQTT SUBSCRIBE auth failure on CONNACK code 5.  
Symbols/config: binary-trace protocol assertions, user/pass fake, expect `errorcode 8`.  
Deps/integration/risk: MQTT CONNACK error handling.

### `sources/base-system/curl/tests/data/test2201`
Purpose: MQTT PUBLISH success with credentials.  
Symbols/config: trace verifies CONNECT/CONNACK/PUBLISH/DISCONNECT sequence.  
Deps/integration/risk: MQTT publish flow and auth success path.

### `sources/base-system/curl/tests/data/test2202`
Purpose: MQTT PUBLISH denied by CONNACK 5.  
Symbols/config: invalid creds; expected `CURLE_WEIRD_SERVER_REPLY` (`8`).  
Deps/integration/risk: error-path symmetry between SUBSCRIBE/PUBLISH.

### `sources/base-system/curl/tests/data/test2203`
Purpose: MQTT SUBSCRIBE without creds rejected.  
Symbols/config: different CONNECT packet form (no auth flags), CONNACK error 5.  
Deps/integration/risk: anonymous-connect rejection handling.

### `sources/base-system/curl/tests/data/test2204`
Purpose: MQTT SUBSCRIBE success with credentials and message receipt.  
Symbols/config: verifies SUBSCRIBE/SUBACK/PUBLISH/DISCONNECT frames.  
Deps/integration/risk: subscriber lifecycle correctness.

### `sources/base-system/curl/tests/data/test2205`
Purpose: very long username (64 KiB) via config input.  
Symbols/config: `user = <65536 a's>:fakepasswd`, expects `errorcode 8`.  
Deps/integration/risk: MQTT packet size/limits and parser hardening.

### `sources/base-system/curl/tests/data/test2206`
Purpose: reject malformed PINGRESP used as CONNACK (`remaining_length != 0`).  
Symbols/config: servercmd `PINGRESP-as-CONNACK TRUE`, expected `8`.  
Deps/integration/risk: strict MQTT control packet validation.

### `sources/base-system/curl/tests/data/test2207`
Purpose: reject malformed DISCONNECT (`remaining_length != 0`).  
Symbols/config: servercmd `DISCONNECT-malformed TRUE`, expected `8`.  
Deps/integration/risk: post-subscribe frame validator robustness.

### `sources/base-system/curl/tests/data/test221`
Purpose: fail on broken gzip stream/header with `--compressed`.  
Symbols/config: gzip bytes missing header prefix; expected `errorcode 61`.  
Deps/integration/risk: decoder error detection and propagation.

### `sources/base-system/curl/tests/data/test222`
Purpose: deflate decompression success for large payload.  
Symbols/config: `Content-Encoding: deflate` and included reference text output.  
Deps/integration/risk: large inflate buffer handling.

### `sources/base-system/curl/tests/data/test223`
Purpose: fail on broken/cut deflate payload.  
Symbols/config: malformed deflate stream, expected `errorcode 61`.  
Deps/integration/risk: decompressor robustness to corruption/truncation.

### `sources/base-system/curl/tests/data/test224`
Purpose: gzip with huge header fields (extra/comment) still decompresses.  
Symbols/config: large gzip header metadata, verify decoded plain text output.  
Deps/integration/risk: gzip header parser bounds and skip logic.

### `sources/base-system/curl/tests/data/test225`
Purpose: reject FTP URL containing encoded LF in user/path.  
Symbols/config: `%0a` in user and path; expected URL malformat `3`.  
Deps/integration/risk: injection hardening in URL sanitizer.

### `sources/base-system/curl/tests/data/test226`
Purpose: reject FTP URL containing encoded CR in CWD path.  
Symbols/config: `%0d` in path; expected `errorcode 3`.  
Deps/integration/risk: CRLF injection prevention.

### `sources/base-system/curl/tests/data/test227`
Purpose: FTP quote command timing (`pre`, `post`, `post-transfer`, fail/allow).  
Symbols/config: `-Q "NOOP 1"`, `+`, `-`, `*FAIL`, `+*FAIL HARD`; EPSV fallback forced.  
Deps/integration/risk: quote scheduler semantics and failure controls.

### `sources/base-system/curl/tests/data/test228`
Purpose: FTP `ACCT` flow after `PASS` returns 332.  
Symbols/config: `--ftp-account "one count"`, verify `ACCT` before transfer.  
Deps/integration/risk: account command support.

### `sources/base-system/curl/tests/data/test229`
Purpose: FTP `ACCT` rejected path.  
Symbols/config: server returns `532`; expected `errorcode 11`.  
Deps/integration/risk: early auth-failure abort behavior.

### `sources/base-system/curl/tests/data/test23`
Purpose: unsupported URL scheme handling.  
Symbols/config: `htfp://...`, expected `errorcode 1`.  
Deps/integration/risk: protocol registry validation.

### `sources/base-system/curl/tests/data/test230`
Purpose: multi-encoding decode chain `deflate, identity, gzip`.  
Symbols/config: nested compressed payload; `--compressed` should fully decode.  
Deps/integration/risk: stacked `Content-Encoding` decode order.

### `sources/base-system/curl/tests/data/test2300`
Purpose: WebSocket HTTP upgrade handshake request generation.  
Symbols/config: `ws://`, fixed entropy via `CURL_ENTROPY`, verify headers/key; expected `errorcode 52` post-upgrade close.  
Deps/integration/risk: handshake correctness and no-response handling.

### `sources/base-system/curl/tests/data/test2301`
Purpose: WebSocket raw callback mode + `curl_ws_send()` pong flow.  
Symbols/config: tool `lib%TESTNUMBER`, server sends ping frame `%89%00`, client replies `%8a%00`.  
Deps/integration/risk: ws callback API and control-frame handling.

### `sources/base-system/curl/tests/data/test2302`
Purpose: WebSocket frame mode callback with payload receive/send.  
Symbols/config: server sends ping + text `hello`; stdout checks hex payload and flags.  
Deps/integration/risk: frame parsing, pong masking, message delivery metadata.

### `sources/base-system/curl/tests/data/test2303`
Purpose: detect non-101 response on `ws://` as HTTP error.  
Symbols/config: server returns HTTP 200 body; expected `errorcode 22`.  
Deps/integration/risk: strict upgrade requirement enforcement.

### `sources/base-system/curl/tests/data/test2304`
Purpose: ws recv behavior when connection closes right after upgrade.  
Symbols/config: swsclose during/after 101; tool-driven test, no fixed stderr assert due flakiness note.  
Deps/integration/risk: graceful close/error handling in ws recv path.

### `sources/base-system/curl/tests/data/test2306`
Purpose: reused handle robustness when second response starts with folded header line (issue #11101).  
Symbols/config: tool `lib%TESTNUMBER`, second response begins with tab-prefixed header.  
Deps/integration/risk: parser state reset between responses.

### `sources/base-system/curl/tests/data/test2307`
Purpose: FTP range RETR where end offset exceeds file size.  
Symbols/config: `-r 4-1000`, verify `REST 4` and partial data output without failure.  
Deps/integration/risk: range truncation semantics for FTP.

### `sources/base-system/curl/tests/data/test2308`
Purpose: verify return code when write callback errors (issue #13669).  
Symbols/config: tool `lib%TESTNUMBER`, stdout expects `Returned 23, should be 23.`  
Deps/integration/risk: callback error propagation fidelity.

### `sources/base-system/curl/tests/data/test2309`
Purpose: `.netrc` behavior with duplicated easy handle (issue 15496).  
Symbols/config: tool uses `http://github.com` + netrc file + proxy feature.  
Deps/integration/risk: credential state copying in duplicated handles.

### `sources/base-system/curl/tests/data/test231`
Purpose: resume read on local file URL.  
Symbols/config: `-C 10` against file fixture; datacheck expects tail lines only.  
Deps/integration/risk: resume offset handling for file backend.

### `sources/base-system/curl/tests/data/test232`
Purpose: raw-deflate acceptance (non-zlib header) under `--compressed`.  
Symbols/config: deflate payload starts with raw stream bytes; expected successful decode.  
Deps/integration/risk: tolerant inflate mode support.

### `sources/base-system/curl/tests/data/test233`
Purpose: redirect with site+proxy auth; site creds must not follow to new host.  
Symbols/config: `--user ... --proxy-user ... --location`; second request has only proxy auth.  
Deps/integration/risk: credential leak prevention across host redirect.

### `sources/base-system/curl/tests/data/test234`
Purpose: same as 233 but with `--location-trusted`; site creds should follow redirect.  
Symbols/config: second request includes both proxy and site Authorization.  
Deps/integration/risk: trusted-redirect credential forwarding semantics.

### `sources/base-system/curl/tests/data/test235`
Purpose: resumed FTP upload when remote file absent.  
Symbols/config: `-C -` plus server `SIZE 500`; falls back to plain `STOR`.  
Deps/integration/risk: resume fallback behavior correctness.

### `sources/base-system/curl/tests/data/test236`
Purpose: resumed FTP upload denied access path.  
Symbols/config: server returns `550` on SIZE/APPE/STOR; expected `errorcode 25`.  
Deps/integration/risk: permission error handling during resume negotiation.

### `sources/base-system/curl/tests/data/test237`
Purpose: malformed PASV host tuple handling.  
Symbols/config: bogus `227` address tuple; expected `errorcode 14`.  
Deps/integration/risk: PASV parser validation and safe address rejection.

### `sources/base-system/curl/tests/data/test238`
Purpose: malformed EPSV port handling.  
Symbols/config: `229 ... (|||1000000|)` invalid port; expected `errorcode 13`.  
Deps/integration/risk: EPSV parser bounds checking.

### `sources/base-system/curl/tests/data/test239`
Purpose: proxy NTLM auth with POST (non-tunnel absolute URI).  
Symbols/config: first POST with Type1 and `Content-Length:0`, retry with Type3 and body.  
Deps/integration/risk: body replay during proxy-auth handshake.

### `sources/base-system/curl/tests/data/test24`
Purpose: `--fail` behavior on HTTP 404 with quiet output controls.  
Symbols/config: `--fail --silent --show-error`, expected `errorcode 22` and stderr message.  
Deps/integration/risk: fail-on-http-status UX and messaging.

### `sources/base-system/curl/tests/data/test240`
Purpose: basic HTTP GET over IPv6 literal.  
Symbols/config: `-g "http://%HOST6IP:%HTTP6PORT/..."`.  
Deps/integration/risk: IPv6 URL parsing and Host header formatting.

### `sources/base-system/curl/tests/data/test2400`
Purpose: HTTP/2 GET over HTTPS through test h2 frontend.  
Symbols/config: `--http2 --insecure`; verify HTTP/2 status/headers in stdout.  
Deps/integration/risk: ALPN/H2 path and header translation.

### `sources/base-system/curl/tests/data/test2401`
Purpose: HTTP/2 POST over HTTPS.  
Symbols/config: `-d "moo"` with `--http2`; verify backend receives HTTP/1.1 proxied request with forwarded proto headers.  
Deps/integration/risk: H2 request body forwarding correctness.

### `sources/base-system/curl/tests/data/test2402`
Purpose: multi-transfer HTTP/2 reuse and verbose connection logging.  
Symbols/config: tool-driven 4 paths, stderr checks repeated “Connection #0 ... left intact”.  
Deps/integration/risk: connection reuse stability in multi interface.

### `sources/base-system/curl/tests/data/test2403`
Purpose: `%{header_json}` output on HTTP/2 response.  
Symbols/config: `-w '%{header_json}\n'`, verify normalized lowercase header map.  
Deps/integration/risk: headers API serialization.

### `sources/base-system/curl/tests/data/test2404`
Purpose: HTTP/2 stream weights test (tool-driven) with connection reuse logs.  
Symbols/config: similar to 2402 but focused on stream weight behavior.  
Deps/integration/risk: prioritization changes should not break transfer/reuse.

### `sources/base-system/curl/tests/data/test2405`
Purpose: `curl_multi_waitfds` functionality under HTTP (flaky).  
Symbols/config: tool `lib%TESTNUMBER`, large body to exercise wait/wakeup loop.  
Deps/integration/risk: eventfd/waitfd integration and timing sensitivity.

### `sources/base-system/curl/tests/data/test2406`
Purpose: `-f` fail-on-HTTP-error for HTTP/2 over HTTPS.  
Symbols/config: server returns 404; expected `errorcode 22` while headers still shown.  
Deps/integration/risk: fail semantics parity on h2 path.

### `sources/base-system/curl/tests/data/test2407`
Purpose: `curl_multi_waitfds` functionality under HTTP/2 (flaky).  
Symbols/config: reuses lib2405 against h2 server.  
Deps/integration/risk: multi waitfds on multiplexed transport.

### `sources/base-system/curl/tests/data/test2408`
Purpose: named `{}` glob expansion in URL and output filename substitution.  
Symbols/config: `%LTtest%GT` named list, `-o dump-#%LTtest%GT`.  
Deps/integration/risk: named glob substitution and per-transfer output mapping.

### `sources/base-system/curl/tests/data/test2409`
Purpose: named `[]` range glob expansion with output-name substitution.  
Symbols/config: `hello[%LTtest%GT7-9]`; output files `dump-7/8/9`.  
Deps/integration/risk: named range expansion consistency.

### `sources/base-system/curl/tests/data/test241`
Purpose: IPv6 hostname (`ip6-localhost`) GET path.  
Symbols/config: precheck `%RESOLVE --ipv6 ip6-localhost`.  
Deps/integration/risk: hostname resolution and IPv6 routing path.

### `sources/base-system/curl/tests/data/test2410`
Purpose: duplicate named glob declaration should fail parse.  
Symbols/config: same `%LTtest%GT` reused; stderr pinpoints position; `errorcode 3`.  
Deps/integration/risk: glob namespace validation.

### `sources/base-system/curl/tests/data/test2411`
Purpose: referencing undefined named glob in output template fails.  
Symbols/config: `#%LTfoo%GT` not defined; expected `errorcode 43`.  
Deps/integration/risk: template-variable resolution errors.

### `sources/base-system/curl/tests/data/test242`
Purpose: IPv6 URL with embedded Basic credentials.  
Symbols/config: `http://user:pass@[IPv6]:port/...`; verify Authorization header.  
Deps/integration/risk: auth extraction from IPv6 authority syntax.

### `sources/base-system/curl/tests/data/test243`
Purpose: `--proxy-anyauth` should choose NTLM among offered proxy auth schemes.  
Symbols/config: first 407 advertises unknown+Basic+NTLM; then NTLM handshake requests.  
Deps/integration/risk: proxy auth negotiation preference/order independence.

### `sources/base-system/curl/tests/data/test244`
Purpose: FTP `--ftp-method nocwd` with URL-encoded path segments.  
Symbols/config: encoded `fir%23t/th%69rd/...`; verify direct `LIST path` without CWD chain.  
Deps/integration/risk: nocwd path construction and decoding.

### `sources/base-system/curl/tests/data/test245`
Purpose: baseline HTTP POST with Digest auth negotiation.  
Symbols/config: first POST zero body, second authenticated POST with payload.  
Deps/integration/risk: POST body resend after digest challenge.

### `sources/base-system/curl/tests/data/test246`
Purpose: Digest POST when server sends `100 Continue` before `401`.  
Symbols/config: combined interim+challenge response; verify same two-step POST behavior.  
Deps/integration/risk: interim response handling during auth negotiation.

**Study notes across this group**
- Patterns heavily exercise curl test harness placeholders (`%HOSTIP`, `%TESTNUMBER`, `%LOGDIR`, `%b64[...]`, `%hex[...]`) and protocol transcript verification.
- Major regression surfaces here: auth negotiation state machines (Basic/Digest/NTLM/Negotiate), cross-protocol sequencing, proxy/tunnel auth propagation, compression robustness, and WebSocket/MQTT parser strictness.
- Flaky-tagged tests (`2032`, `2405`, `2407`) are timing/event-loop sensitive and should be interpreted with CI variance awareness.

