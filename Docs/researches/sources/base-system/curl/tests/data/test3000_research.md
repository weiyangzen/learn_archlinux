# Research: sources/base-system/curl/tests/data/test3000

Source group: `group-001384-51517a1e86d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/curl/tests/data/test247`
- **Purpose:** FTP `-z` upload condition where time check is true, so upload is skipped.
- **Key symbols/config:** `MDTM` reply `213 20030409102659`; command uses `-T ... -z "apr 1 2005 08:00:00"`.
- **Deps/integration/risk notes:** Depends on FTP control-path timestamp parsing; verifies only login+`MDTM` flow (no `STOR`), guarding conditional-upload regressions.

### `sources/base-system/curl/tests/data/test248`
- **Purpose:** FTP `-z` upload condition false, so upload proceeds.
- **Key symbols/config:** `MDTM` newer (`200504...`), same `-z` cutoff; verify includes `STOR`.
- **Deps/integration/risk notes:** Covers opposite branch of test247; protects transfer gating logic.

### `sources/base-system/curl/tests/data/test249`
- **Purpose:** HTTP GET with `-z` where server returns `304 Not Modified` but has illegal `Content-Length`.
- **Key symbols/config:** `If-Modified-Since` request generation, response `304` + large `Content-Length`.
- **Deps/integration/risk notes:** Exercises tolerant handling of invalid length on no-body status.

### `sources/base-system/curl/tests/data/test25`
- **Purpose:** Redirect loop handling with `-L --max-redirs 5`.
- **Key symbols/config:** Repeating relative `Location: data/reply/%TESTNUMBER`; expected error `47`.
- **Deps/integration/risk notes:** Validates redirect counter and URL joining across repeated hops.

### `sources/base-system/curl/tests/data/test250`
- **Purpose:** FTP LIST over passive mode with delayed server response.
- **Key symbols/config:** `SLOWDOWN` servercmd; verify `EPSV/TYPE A/LIST`.
- **Deps/integration/risk notes:** Checks robustness to slow data channel timing.

### `sources/base-system/curl/tests/data/test2500`
- **Purpose:** Basic HTTP/3 GET path through nghttpx.
- **Key symbols/config:** `--http3 --resolve ... --cacert`; stdout expected as `HTTP/3 200`.
- **Deps/integration/risk notes:** Integrates h3 transport + header normalization; has allocation limits.

### `sources/base-system/curl/tests/data/test2501`
- **Purpose:** HTTP/3 POST with body.
- **Key symbols/config:** `--insecure --http3 -d "moo"`; verify proxied `Via: 3 nghttpx`.
- **Deps/integration/risk notes:** Confirms request framing/body send over h3 and status parsing.

### `sources/base-system/curl/tests/data/test2502`
- **Purpose:** Multi transfer over HTTP/3 using libtest tool.
- **Key symbols/config:** Four requests, verbose log check for repeated “Connection #0 ... left intact”.
- **Deps/integration/risk notes:** Ensures connection reuse semantics and verbose strings stability.

### `sources/base-system/curl/tests/data/test2503`
- **Purpose:** HTTP/3 `%{header_json}` write-out API validation.
- **Key symbols/config:** `-w '%{header_json}\n' --http3-only`.
- **Deps/integration/risk notes:** Checks header capture/JSON formatting in h3 path.

### `sources/base-system/curl/tests/data/test2504`
- **Purpose:** Cookie isolation with custom Host then normal Host on reused handle.
- **Key symbols/config:** libtest, first request `Host: victim.internal`, second uses real host.
- **Deps/integration/risk notes:** Guards host-keyed cookie scope and handle reuse contamination.

### `sources/base-system/curl/tests/data/test2505`
- **Purpose:** Verify `CURLOPT_AUTOREFERER` behavior across redirect then subsequent request.
- **Key symbols/config:** Redirect adds `Referer` once; later request should not inherit stale behavior.
- **Deps/integration/risk notes:** Protects referer toggle/reset semantics on reused easy handles.

### `sources/base-system/curl/tests/data/test2506`
- **Purpose:** netrc auth with proxy and redirect to different host.
- **Key symbols/config:** Proxy mode; first request has `Authorization`, redirected host request omits it.
- **Deps/integration/risk notes:** Ensures credentials are not over-forwarded cross-host.

### `sources/base-system/curl/tests/data/test251`
- **Purpose:** FTP active mode (`-P %CLIENTIP`) with slow LIST response.
- **Key symbols/config:** strips dynamic `PORT/EPRT`; expects `LIST`.
- **Deps/integration/risk notes:** Active data connection timing/resilience.

### `sources/base-system/curl/tests/data/test252`
- **Purpose:** FTP IPv6 directory listing using `EPSV`.
- **Key symbols/config:** server `ftp-ipv6`, feature `IPv6`, command `-g ftp://[v6]`.
- **Deps/integration/risk notes:** Baseline IPv6 passive data-path behavior.

### `sources/base-system/curl/tests/data/test253`
- **Purpose:** FTP IPv6 listing with active mode `EPRT` (`-P -`).
- **Key symbols/config:** stripped dynamic EPRT port in verify.
- **Deps/integration/risk notes:** Validates IPv6 active-mode command generation.

### `sources/base-system/curl/tests/data/test254`
- **Purpose:** IPv6 FTP with `--disable-epsv`.
- **Key symbols/config:** Still verifies `EPSV` usage.
- **Deps/integration/risk notes:** Captures platform/logic nuance where EPSV may still be used on IPv6.

### `sources/base-system/curl/tests/data/test255`
- **Purpose:** IPv6 FTP with `-P - --disable-eprt`.
- **Key symbols/config:** Verify still shows `EPRT`.
- **Deps/integration/risk notes:** Similar compatibility nuance for disabling EPRT under IPv6.

### `sources/base-system/curl/tests/data/test256`
- **Purpose:** Resume download via HTTP proxy with proxy auth when server ignores ranges.
- **Key symbols/config:** `-C -`, proxy auth, expected error `33`.
- **Deps/integration/risk notes:** Confirms partial file remains untouched on resume failure.

### `sources/base-system/curl/tests/data/test257`
- **Purpose:** `--netrc-optional` across proxy + redirects.
- **Key symbols/config:** netrc entries for two of three hosts; third request unauthenticated.
- **Deps/integration/risk notes:** Protects host-scoped auth lookup through redirect chains.

### `sources/base-system/curl/tests/data/test258`
- **Purpose:** Multipart POST via proxy anyauth (Digest) **without** `Expect`.
- **Key symbols/config:** `-F ... -H "Expect:" --proxy-anyauth`; two POSTs due 407 challenge.
- **Deps/integration/risk notes:** Verifies resend behavior and digest header composition.

### `sources/base-system/curl/tests/data/test259`
- **Purpose:** Same as test258 but **with** `Expect: 100-continue`.
- **Key symbols/config:** explicit `-H "Expect: 100-continue"`.
- **Deps/integration/risk notes:** Ensures expect header survives auth retry.

### `sources/base-system/curl/tests/data/test26`
- **Purpose:** More `-o` outputs than URLs.
- **Key symbols/config:** single URL, two `-o -`.
- **Deps/integration/risk notes:** CLI option accounting edge case.

### `sources/base-system/curl/tests/data/test260`
- **Purpose:** URL without slash but with query.
- **Key symbols/config:** `http://host:port?test`; verifies request path `/?test`.
- **Deps/integration/risk notes:** URL parser normalization.

### `sources/base-system/curl/tests/data/test2600`
- **Purpose:** Unit tests for connection filter connect/destroy timing behavior.
- **Key symbols/config:** `unittest`, `cfilter`, `timing-dependent`, non-win32 debug/http features.
- **Deps/integration/risk notes:** Sensitive to timing; likely flaky on slow/loaded runners.

### `sources/base-system/curl/tests/data/test2601`
- **Purpose:** `bufq` unit tests.
- **Key symbols/config:** `unittest` + allocation cap (`Allocations: 6300`).
- **Deps/integration/risk notes:** Memory-churn regression guard.

### `sources/base-system/curl/tests/data/test2602`
- **Purpose:** `dynhds` unit tests.
- **Key symbols/config:** `unittest`.
- **Deps/integration/risk notes:** Header dynamic structure correctness/perf baseline.

### `sources/base-system/curl/tests/data/test2603`
- **Purpose:** HTTP/1 parser unit tests.
- **Key symbols/config:** keyword `http1`.
- **Deps/integration/risk notes:** Core parser regression coverage.

### `sources/base-system/curl/tests/data/test2604`
- **Purpose:** `Curl_get_pathname` unit test.
- **Key symbols/config:** requires `sftp` feature.
- **Deps/integration/risk notes:** Path parsing behavior in SSH transports.

### `sources/base-system/curl/tests/data/test2605`
- **Purpose:** `Curl_ssh_range` unit test.
- **Key symbols/config:** `unittest` + `sftp`.
- **Deps/integration/risk notes:** Range handling in SSH backend paths.

### `sources/base-system/curl/tests/data/test261`
- **Purpose:** FTP RETR where server sends unusual `226` for `TYPE`.
- **Key symbols/config:** servercmd overrides TYPE response.
- **Deps/integration/risk notes:** Command-response tolerance in FTP state machine.

### `sources/base-system/curl/tests/data/test262`
- **Purpose:** Reject binary zero in HTTP headers.
- **Key symbols/config:** NUL bytes injected in response headers; expect error `8`.
- **Deps/integration/risk notes:** Parser hardening/security boundary.

### `sources/base-system/curl/tests/data/test263`
- **Purpose:** HTTP over IPv6 proxy using numeric IPv6 proxy URL.
- **Key symbols/config:** `-x "http://%HOST6IP:%HTTP6PORT"`.
- **Deps/integration/risk notes:** Proxy URL parsing with IPv6 literals.

### `sources/base-system/curl/tests/data/test264`
- **Purpose:** Proxy URL with scheme + user/password (including percent-decoding in username).
- **Key symbols/config:** proxy URL `http://f%61ke:user@...`; verifies `Proxy-Authorization`.
- **Deps/integration/risk notes:** Credential parsing correctness.

### `sources/base-system/curl/tests/data/test265`
- **Purpose:** NTLM proxy `CONNECT` auth handshake then tunneled POST.
- **Key symbols/config:** `--proxy-ntlm --proxytunnel -d postit`; two CONNECTs then POST.
- **Deps/integration/risk notes:** Multi-step NTLM state and ignoring body in 407 response.

### `sources/base-system/curl/tests/data/test266`
- **Purpose:** Chunked response with trailer and delayed writes.
- **Key symbols/config:** `Transfer-Encoding: chunked`, `Trailer: chunky-trailer`, `writedelay:10`.
- **Deps/integration/risk notes:** Streaming dechunk + trailer forwarding to `-D` output.

### `sources/base-system/curl/tests/data/test267`
- **Purpose:** NTLM auth with POST + custom headers.
- **Key symbols/config:** two POST attempts (type1/type3 NTLM), header preservation.
- **Deps/integration/risk notes:** Ensures payload/custom headers survive auth negotiation.

### `sources/base-system/curl/tests/data/test268`
- **Purpose:** Variable expansion JSON encoding of Unicode data.
- **Key symbols/config:** `--variable hello@file --expand-data {{hello:json}}`.
- **Deps/integration/risk notes:** UTF-8 handling and expansion pipeline correctness.

### `sources/base-system/curl/tests/data/test269`
- **Purpose:** `--ignore-content-length` behavior.
- **Key symbols/config:** large declared length with small body.
- **Deps/integration/risk notes:** Prevent hard stop on mismatched `Content-Length` when option used.

### `sources/base-system/curl/tests/data/test27`
- **Purpose:** Cookie persistence across repeated URL glob requests.
- **Key symbols/config:** `-b none`, same URL 3 times; cookie appears on 2nd/3rd.
- **Deps/integration/risk notes:** In-memory cookie jar lifecycle within one invocation.

### `sources/base-system/curl/tests/data/test270`
- **Purpose:** FTP PASV with bad server PASV IP, using `--ftp-skip-pasv-ip`.
- **Key symbols/config:** `--disable-epsv --ftp-skip-pasv-ip`.
- **Deps/integration/risk notes:** Data-connection endpoint selection hardening.

### `sources/base-system/curl/tests/data/test2700`
- **Purpose:** WebSocket frame-type baseline (text/bin/ping/pong/close).
- **Key symbols/config:** lib2700, env `CURL_WS_FORCE_ZERO_MASK=1`.
- **Deps/integration/risk notes:** Validates frame decode and echo/write path; ping handled internally.

### `sources/base-system/curl/tests/data/test2701`
- **Purpose:** Reject reserved opcode `0x3`.
- **Key symbols/config:** server sends `%83%00`; expected error `56`.
- **Deps/integration/risk notes:** RFC opcode validation.

### `sources/base-system/curl/tests/data/test2702`
- **Purpose:** Reject reserved opcode `0xB`.
- **Key symbols/config:** frame `%8b%00`; error `56`.
- **Deps/integration/risk notes:** Control/data opcode validation.

### `sources/base-system/curl/tests/data/test2703`
- **Purpose:** Reject unexpected RSV1 bit.
- **Key symbols/config:** frame `%C1%00`; error `56`.
- **Deps/integration/risk notes:** Extension bit enforcement without negotiated extensions.

### `sources/base-system/curl/tests/data/test2704`
- **Purpose:** Reject unexpected RSV2 bit.
- **Key symbols/config:** frame `%A1%00`; error `56`.
- **Deps/integration/risk notes:** Same parser hardening path.

### `sources/base-system/curl/tests/data/test2705`
- **Purpose:** Reject unexpected RSV3 bit.
- **Key symbols/config:** frame `%91%00`; error `56`.
- **Deps/integration/risk notes:** Same parser hardening path.

### `sources/base-system/curl/tests/data/test2706`
- **Purpose:** Reject masked server-to-client frame.
- **Key symbols/config:** frame `%81%80...mask`; error `56`.
- **Deps/integration/risk notes:** Server masking rule enforcement.

### `sources/base-system/curl/tests/data/test2707`
- **Purpose:** WebSocket payload length boundary coverage (0,125,126,127,65535,65536).
- **Key symbols/config:** mixed short/16-bit/64-bit length encodings; close at end.
- **Deps/integration/risk notes:** High-value parser/allocator boundary test.

### `sources/base-system/curl/tests/data/test2708`
- **Purpose:** Automatic PONG response behavior.
- **Key symbols/config:** server sends PING “test”; protocol expects outgoing PONG with same payload.
- **Deps/integration/risk notes:** Confirms lib-level heartbeat handling.

### `sources/base-system/curl/tests/data/test2709`
- **Purpose:** No automatic PONG mode (application handles ping).
- **Key symbols/config:** stdout includes `ping [4] test`.
- **Deps/integration/risk notes:** API behavior switch for ping delivery.

### `sources/base-system/curl/tests/data/test271`
- **Purpose:** TFTP RRQ retrieve baseline.
- **Key symbols/config:** verifies RRQ fields (`opcode 1`, `octet`, `blksize 512`).
- **Deps/integration/risk notes:** Pseudo-protocol trace correctness.

### `sources/base-system/curl/tests/data/test2710`
- **Purpose:** Unsolicited PONG frames handling.
- **Key symbols/config:** receives empty and payload PONG, then CLOSE.
- **Deps/integration/risk notes:** Control-frame surfacing without preceding ping.

### `sources/base-system/curl/tests/data/test2711`
- **Purpose:** Empty PING/PONG/CLOSE control frames.
- **Key symbols/config:** zero-length control payloads.
- **Deps/integration/risk notes:** Minimum-size control-frame handling.

### `sources/base-system/curl/tests/data/test2712`
- **Purpose:** Max legal control payload size (125 bytes) for PING/PONG/CLOSE.
- **Key symbols/config:** each control frame at 125 bytes.
- **Deps/integration/risk notes:** Boundary enforcement at control-frame maximum.

### `sources/base-system/curl/tests/data/test2713`
- **Purpose:** Reject oversized PING (126 bytes).
- **Key symbols/config:** 16-bit payload length encoding for ping; error `56`.
- **Deps/integration/risk notes:** RFC control-frame size validation.

### `sources/base-system/curl/tests/data/test2714`
- **Purpose:** Reject oversized PONG.
- **Key symbols/config:** 126-byte PONG; error `56`.
- **Deps/integration/risk notes:** Same control-frame limit path.

### `sources/base-system/curl/tests/data/test2715`
- **Purpose:** Reject oversized CLOSE.
- **Key symbols/config:** 126-byte CLOSE payload; error `56`.
- **Deps/integration/risk notes:** Close-frame validation.

### `sources/base-system/curl/tests/data/test2716`
- **Purpose:** Reject fragmented PING.
- **Key symbols/config:** FIN=0 ping then continuation; error `56`.
- **Deps/integration/risk notes:** Control frames must not fragment.

### `sources/base-system/curl/tests/data/test2717`
- **Purpose:** Reject fragmented PONG.
- **Key symbols/config:** fragmented control frame sequence; error `56`.
- **Deps/integration/risk notes:** Same RFC invariant.

### `sources/base-system/curl/tests/data/test2718`
- **Purpose:** Reject fragmented CLOSE.
- **Key symbols/config:** fragmented close; error `56`.
- **Deps/integration/risk notes:** Close-message parser strictness.

### `sources/base-system/curl/tests/data/test2719`
- **Purpose:** Valid fragmented text/binary message assembly.
- **Key symbols/config:** multiple 2- and 3-fragment messages.
- **Deps/integration/risk notes:** Continuation tracking and finalization states.

### `sources/base-system/curl/tests/data/test272`
- **Purpose:** FTP timed conditional download with equal timestamp.
- **Key symbols/config:** `-z "2004 jan 1 12:12:12 UTC"` and matching `MDTM`.
- **Deps/integration/risk notes:** Equality-edge behavior for conditional fetch.

### `sources/base-system/curl/tests/data/test2720`
- **Purpose:** Fragmented messages containing empty fragments.
- **Key symbols/config:** empty start/middle/end and all-empty sequences.
- **Deps/integration/risk notes:** Fragment assembler handling of zero-length chunks.

### `sources/base-system/curl/tests/data/test2721`
- **Purpose:** Fragmented data with interleaved PONG control frames.
- **Key symbols/config:** text/bin fragments separated by pongs.
- **Deps/integration/risk notes:** Control frames must not break continuation state.

### `sources/base-system/curl/tests/data/test2722`
- **Purpose:** Invalid continuation without initial fragment.
- **Key symbols/config:** valid binary, then continuation-only sequence; error `56`.
- **Deps/integration/risk notes:** State-machine reset and invalid-sequence detection.

### `sources/base-system/curl/tests/data/test2723`
- **Purpose:** Missing final fragment before new data frame.
- **Key symbols/config:** unfinished text sequence followed by binary; error `56`.
- **Deps/integration/risk notes:** Detect orphaned fragmented messages.

### `sources/base-system/curl/tests/data/test273`
- **Purpose:** HTTP digest auth when server sends duplicate `WWW-Authenticate: Digest`.
- **Key symbols/config:** two identical digest challenges; second request authenticated.
- **Deps/integration/risk notes:** Challenge parsing dedup robustness.

### `sources/base-system/curl/tests/data/test274`
- **Purpose:** Redirect disallowed when `--max-redirs 0`.
- **Key symbols/config:** `-L --max-redirs 0`; error `47`.
- **Deps/integration/risk notes:** Redirect limit semantics at zero.

### `sources/base-system/curl/tests/data/test275`
- **Purpose:** Proxytunnel CONNECT with separate proxy creds and origin creds, reused for two URLs.
- **Key symbols/config:** `--user` vs `--proxy-user`, one CONNECT then two GETs.
- **Deps/integration/risk notes:** Correct auth layer separation and tunnel reuse.

### `sources/base-system/curl/tests/data/test276`
- **Purpose:** Redirect handling with multiple `?` characters in URLs.
- **Key symbols/config:** complex query string in original and Location URL.
- **Deps/integration/risk notes:** URI parser should keep query delimiters intact.

### `sources/base-system/curl/tests/data/test277`
- **Purpose:** Multipart formpost with custom top-level `Content-Type`.
- **Key symbols/config:** `-F ... -H "Content-Type: text/info"`.
- **Deps/integration/risk notes:** Ensures boundary appending to user type and MIME payload format.

### `sources/base-system/curl/tests/data/test278`
- **Purpose:** Proxy URL with username and empty password.
- **Key symbols/config:** `http://fake:@proxy`; expected `Proxy-Authorization: fake:`.
- **Deps/integration/risk notes:** Empty-password credential normalization.

### `sources/base-system/curl/tests/data/test279`
- **Purpose:** Proxy URL with username only.
- **Key symbols/config:** `http://fake@proxy` maps to `fake:`.
- **Deps/integration/risk notes:** Same auth parsing edge.

### `sources/base-system/curl/tests/data/test28`
- **Purpose:** Follow `Location` header with extra leading spaces.
- **Key symbols/config:** `Location:  /online/...`.
- **Deps/integration/risk notes:** Header value trimming before redirect parsing.

### `sources/base-system/curl/tests/data/test280`
- **Purpose:** `--ftp-alternative-to-user` fallback on `USER` failure.
- **Key symbols/config:** server replies `530` to USER once; sends replacement command.
- **Deps/integration/risk notes:** FTP login fallback path.

### `sources/base-system/curl/tests/data/test281`
- **Purpose:** PUT from file with `100 Continue` then `401`, with `-f` and no auth.
- **Key symbols/config:** expects error `22`; upload attempted once.
- **Deps/integration/risk notes:** Failure-on-HTTP-status interaction with expect flow.

### `sources/base-system/curl/tests/data/test282`
- **Purpose:** HTTP 200 with no headers/body after status line.
- **Key symbols/config:** minimal response.
- **Deps/integration/risk notes:** Robustness to empty terminal response framing.

### `sources/base-system/curl/tests/data/test283`
- **Purpose:** TFTP RRQ invalid file failure.
- **Key symbols/config:** `--tftp-blksize 1024`; error `69`.
- **Deps/integration/risk notes:** TFTP error mapping and option negotiation.

### `sources/base-system/curl/tests/data/test284`
- **Purpose:** TFTP 512-byte exact boundary download.
- **Key symbols/config:** RRQ defaults with `blksize 512`.
- **Deps/integration/risk notes:** End-of-transfer detection at block boundary.

### `sources/base-system/curl/tests/data/test285`
- **Purpose:** TFTP WRQ upload baseline.
- **Key symbols/config:** `-T file` + explicit timeouts; verify WRQ fields and uploaded data.
- **Deps/integration/risk notes:** WRQ option negotiation path.

### `sources/base-system/curl/tests/data/test286`
- **Purpose:** TFTP WRQ upload exact 512-byte boundary.
- **Key symbols/config:** `tsize=512`, `blksize=512`.
- **Deps/integration/risk notes:** Final empty block semantics on exact block sizes.

### `sources/base-system/curl/tests/data/test287`
- **Purpose:** CONNECT request should use proxy-specific User-Agent header.
- **Key symbols/config:** `-H "User-Agent: looser/2015"` + `--proxy-header "User-Agent: looser/2007"`.
- **Deps/integration/risk notes:** Header scoping between proxy CONNECT and origin request.

### `sources/base-system/curl/tests/data/test288`
- **Purpose:** `file://` transfer ignores proxy/auth/range environment settings.
- **Key symbols/config:** `all_proxy` set with creds; fetch local file.
- **Deps/integration/risk notes:** Prevents protocol-cross contamination from proxy settings.

### `sources/base-system/curl/tests/data/test289`
- **Purpose:** FTP resumed upload fails when local file missing/unreadable.
- **Key symbols/config:** `-T illegal-nonexistent-file -C -`; error `26`.
- **Deps/integration/risk notes:** Local I/O failure mapping before network upload.

### `sources/base-system/curl/tests/data/test29`
- **Purpose:** HTTP overall timeout behavior.
- **Key symbols/config:** server waits 10s post-send; client `-m 2`; error `28`.
- **Deps/integration/risk notes:** Timeout enforcement under server stall.

### `sources/base-system/curl/tests/data/test290`
- **Purpose:** FTP `--max-filesize` exceeded before download.
- **Key symbols/config:** server `SIZE=85`, limit `30`; error `63`.
- **Deps/integration/risk notes:** Pre-transfer size gating on FTP.

### `sources/base-system/curl/tests/data/test291`
- **Purpose:** FTP `--max-filesize` not exceeded.
- **Key symbols/config:** limit `100`; performs `RETR`.
- **Deps/integration/risk notes:** Positive branch of size-limit logic.

### `sources/base-system/curl/tests/data/test292`
- **Purpose:** HTTP `--max-filesize` not exceeded.
- **Key symbols/config:** `Content-Length: 6`, limit `1000`.
- **Deps/integration/risk notes:** HTTP size-limit success path.

### `sources/base-system/curl/tests/data/test293`
- **Purpose:** HTTP `--max-filesize` exceeded.
- **Key symbols/config:** limit `2`; expected error `63`.
- **Deps/integration/risk notes:** Early abort behavior on known content length.

### `sources/base-system/curl/tests/data/test294`
- **Purpose:** FTP account (`ACCT`) flow with `--ftp-account`.
- **Key symbols/config:** server asks `332`; client sends `ACCT data for acct`.
- **Deps/integration/risk notes:** Secondary auth step support.

### `sources/base-system/curl/tests/data/test295`
- **Purpose:** FTP ACCT requested but no `--ftp-account`.
- **Key symbols/config:** server rejects later; expected error `67`.
- **Deps/integration/risk notes:** Correct failure mapping for login denial.

### `sources/base-system/curl/tests/data/test296`
- **Purpose:** FTP path traversal with `--ftp-method multicwd`.
- **Key symbols/config:** sends multiple `CWD` per path segment.
- **Deps/integration/risk notes:** Path split semantics.

### `sources/base-system/curl/tests/data/test297`
- **Purpose:** FTP `--ftp-method singlecwd`.
- **Key symbols/config:** one `CWD first/second/third`.
- **Deps/integration/risk notes:** Alternative path navigation strategy.

### `sources/base-system/curl/tests/data/test298`
- **Purpose:** FTP `--ftp-method nocwd`.
- **Key symbols/config:** no `CWD`; full path in `SIZE/RETR`.
- **Deps/integration/risk notes:** Path percent-decoding and command composition.

### `sources/base-system/curl/tests/data/test299`
- **Purpose:** FTP over HTTP proxy with `-u` creds not in URL.
- **Key symbols/config:** request line `GET ftp://user:pass@host...`.
- **Deps/integration/risk notes:** Proxy FTP URL rewriting and auth injection.

### `sources/base-system/curl/tests/data/test3`
- **Purpose:** HTTP POST with basic auth where response says `Content-Length: 0` but includes body.
- **Key symbols/config:** verifies request body/headers only.
- **Deps/integration/risk notes:** Client must send correct POST regardless of odd response framing.

### `sources/base-system/curl/tests/data/test30`
- **Purpose:** HTTP failure when server returns no data.
- **Key symbols/config:** empty reply; error `52`.
- **Deps/integration/risk notes:** “Empty reply from server” classification.

### `sources/base-system/curl/tests/data/test300`
- **Purpose:** Basic HTTPS GET with short `-k`.
- **Key symbols/config:** SSL feature required.
- **Deps/integration/risk notes:** Smoke test for insecure HTTPS path.

### `sources/base-system/curl/tests/data/test3000`
- **Purpose:** Hostname validation: SAN first entry matches localhost, CN does not.
- **Key symbols/config:** cert `test-localhost-san-first.pem`, `--cacert`.
- **Deps/integration/risk notes:** SAN precedence over CN.

### `sources/base-system/curl/tests/data/test3001`
- **Purpose:** SAN last entry matches localhost, CN mismatch.
- **Key symbols/config:** cert `test-localhost-san-last.pem`.
- **Deps/integration/risk notes:** SAN list scan across all entries.

### `sources/base-system/curl/tests/data/test3002`
- **Purpose:** SMTP `--mail-rcpt-allowfails` with first recipient invalid.
- **Key symbols/config:** multiple RCPT commands; message still sent.
- **Deps/integration/risk notes:** Partial-recipient tolerance.

### `sources/base-system/curl/tests/data/test3003`
- **Purpose:** Same SMTP allowfails with last recipient invalid.
- **Key symbols/config:** invalid at tail; still proceeds `DATA`.
- **Deps/integration/risk notes:** Position-independent failure handling.

### `sources/base-system/curl/tests/data/test3004`
- **Purpose:** SMTP allowfails with middle invalid recipient.
- **Key symbols/config:** mixed valid/invalid RCPT sequence.
- **Deps/integration/risk notes:** Continue-on-fail sequencing correctness.

### `sources/base-system/curl/tests/data/test3005`
- **Purpose:** SMTP allowfails with one valid and several invalid recipients.
- **Key symbols/config:** still sends DATA because at least one accepted.
- **Deps/integration/risk notes:** Acceptance threshold logic.

### `sources/base-system/curl/tests/data/test3006`
- **Purpose:** SMTP allowfails where all recipients invalid.
- **Key symbols/config:** error `55`, no DATA stage.
- **Deps/integration/risk notes:** Fails correctly when zero recipients accepted.

### `sources/base-system/curl/tests/data/test3007`
- **Purpose:** SMTP allowfails with single invalid recipient only.
- **Key symbols/config:** error `55`.
- **Deps/integration/risk notes:** Minimal failure variant of test3006.

### `sources/base-system/curl/tests/data/test3008`
- **Purpose:** `-O --output-dir` saves file in specified directory.
- **Key symbols/config:** URL path basename -> output filename.
- **Deps/integration/risk notes:** Output path resolution logic.

### `sources/base-system/curl/tests/data/test3009`
- **Purpose:** `--output-dir` to non-existing directory fails.
- **Key symbols/config:** expected error `23`.
- **Deps/integration/risk notes:** I/O path validation for remote-name output.

### `sources/base-system/curl/tests/data/test301`
- **Purpose:** HTTPS GET with basic auth.
- **Key symbols/config:** `--insecure -u fake:user`.
- **Deps/integration/risk notes:** Auth header generation over TLS.

### `sources/base-system/curl/tests/data/test3010`
- **Purpose:** Retry-After state reset behavior in libtest.
- **Key symbols/config:** first response has `Retry-After: 2`, then 200; stdout expects `2` then `0`.
- **Deps/integration/risk notes:** Internal retry timer state cleanup.

### `sources/base-system/curl/tests/data/test3011`
- **Purpose:** `--output-dir` + `--create-dirs`.
- **Key symbols/config:** writes into nested `%LOGDIR/tmp`.
- **Deps/integration/risk notes:** Directory creation for output target.

### `sources/base-system/curl/tests/data/test3012`
- **Purpose:** Combined `-O -J -R --output-dir`.
- **Key symbols/config:** filename taken from `Content-Disposition`; remote time enabled.
- **Deps/integration/risk notes:** Interaction of remote-name/content-disposition/time metadata.

### `sources/base-system/curl/tests/data/test3013`
- **Purpose:** Multiple output modes with same `--output-dir` and two URLs.
- **Key symbols/config:** first `-O`, second `-o second...`.
- **Deps/integration/risk notes:** Per-transfer output option scoping.

### `sources/base-system/curl/tests/data/test3014`
- **Purpose:** `%{num_headers}` write-out accuracy.
- **Key symbols/config:** expected `4` for response header count.
- **Deps/integration/risk notes:** Write-out metrics correctness.

### `sources/base-system/curl/tests/data/test3015`
- **Purpose:** `%{num_headers}` with redirect + chunked final response.
- **Key symbols/config:** `-L -w "%{num_headers}\n" -o /dev/null`; expected `4`.
- **Deps/integration/risk notes:** Header counter should reflect final transfer state.

### `sources/base-system/curl/tests/data/test3016`
- **Purpose:** `file://` directory GET should succeed (non-win32).
- **Key symbols/config:** `file://%FILE_PWD/`.
- **Deps/integration/risk notes:** Directory listing handling in file backend.

### `sources/base-system/curl/tests/data/test3017`
- **Purpose:** MQTT subscribe with pathological oversized remaining length.
- **Key symbols/config:** servercmd `excessive-remaining TRUE`; error `8`.
- **Deps/integration/risk notes:** MQTT parser overflow/length validation.

### `sources/base-system/curl/tests/data/test3018`
- **Purpose:** MQTT message exceeding `--max-filesize`.
- **Key symbols/config:** limit `11`; error `63`.
- **Deps/integration/risk notes:** Size-limiting for MQTT payload receive path.

### `sources/base-system/curl/tests/data/test3019`
- **Purpose:** Invalid `--resolve` syntax rejection.
- **Key symbols/config:** malformed triplet order; error `49`.
- **Deps/integration/risk notes:** CLI parser validation.

### `sources/base-system/curl/tests/data/test302`
- **Purpose:** HTTPS over HTTP proxy fails when CONNECT denied.
- **Key symbols/config:** proxy returns 405; error `7`.
- **Deps/integration/risk notes:** CONNECT failure mapping and teardown.

### `sources/base-system/curl/tests/data/test3020`
- **Purpose:** Invalid `--connect-to` syntax rejection.
- **Key symbols/config:** malformed mapping; error `49`.
- **Deps/integration/risk notes:** Option parser strictness.

### `sources/base-system/curl/tests/data/test3021`
- **Purpose:** SFTP host key pinning success via SHA256.
- **Key symbols/config:** `--hostpubsha256 %SSHSRVSHA256` + key/pubkey + upload.
- **Deps/integration/risk notes:** SSH host key verification integration.

### `sources/base-system/curl/tests/data/test3022`
- **Purpose:** SCP host key pinning success via SHA256.
- **Key symbols/config:** same pinning model as 3021 for SCP.
- **Deps/integration/risk notes:** Cross-protocol host key check parity.

### `sources/base-system/curl/tests/data/test3023`
- **Purpose:** SAN match/CN mismatch test for Schannel backend (first SAN).
- **Key symbols/config:** `CURL_SSL_BACKEND=schannel`.
- **Deps/integration/risk notes:** Backend-specific cert validation behavior.

### `sources/base-system/curl/tests/data/test3024`
- **Purpose:** Schannel SAN-last match case.
- **Key symbols/config:** cert `test-localhost-san-last.pem`.
- **Deps/integration/risk notes:** Confirms Schannel scans SAN entries fully.

### `sources/base-system/curl/tests/data/test3025`
- **Purpose:** `CURLOPT_HTTP200ALIASES` behavior with `ICY 200 OK`.
- **Key symbols/config:** libtest tool.
- **Deps/integration/risk notes:** Nonstandard status-line acceptance path.

### `sources/base-system/curl/tests/data/test3026`
- **Purpose:** `curl_global_init` thread-safety test.
- **Key symbols/config:** requires `threadsafe` + `threaded-resolver`.
- **Deps/integration/risk notes:** Concurrency init race coverage; marked slow.

### `sources/base-system/curl/tests/data/test3027`
- **Purpose:** FTP download with `CURLOPT_FILETIME` when `MDTM` fails 550.
- **Key symbols/config:** server denies MDTM but allows RETR.
- **Deps/integration/risk notes:** Metadata fetch failure should not block transfer.

### `sources/base-system/curl/tests/data/test3028`
- **Purpose:** PROXY protocol (`--haproxy-protocol`) while using CONNECT proxy tunnel.
- **Key symbols/config:** verify injected `PROXY TCP4 ...` line before GET.
- **Deps/integration/risk notes:** Correct placement of PROXY line post-tunnel establishment.

### `sources/base-system/curl/tests/data/test3029`
- **Purpose:** Multiple `-D` usages across `--next`.
- **Key symbols/config:** header dump reused to same file.
- **Deps/integration/risk notes:** Header-dump file open/append/truncate behavior per operation group.

### `sources/base-system/curl/tests/data/test303`
- **Purpose:** HTTPS timeout under delayed server post-processing.
- **Key symbols/config:** `-m 8`, server waits 20; error `28`.
- **Deps/integration/risk notes:** Timeout path through TLS connection.

### `sources/base-system/curl/tests/data/test3030`
- **Purpose:** One `-D` with two transfers should dump headers for both.
- **Key symbols/config:** two URLs, single output header file with two blocks.
- **Deps/integration/risk notes:** Per-transfer header persistence in same file.

### `sources/base-system/curl/tests/data/test3031`
- **Purpose:** `--dump-header` with `--create-dirs`.
- **Key symbols/config:** writes `%LOGDIR/tmp/out.txt`.
- **Deps/integration/risk notes:** Directory creation path for header files.

### `sources/base-system/curl/tests/data/test3032`
- **Purpose:** Redirect loop driven by `swsbounce` response sequencing.
- **Key symbols/config:** three 301 then 200.
- **Deps/integration/risk notes:** Test-server scripting integration with redirect logic.

### `sources/base-system/curl/tests/data/test3033`
- **Purpose:** `CURLOPT_FRESH_CONNECT=2` behavior via libtest.
- **Key symbols/config:** datacheck marks network change/no-change cycles.
- **Deps/integration/risk notes:** Connection reuse/refresh decision logic.

### `sources/base-system/curl/tests/data/test3034`
- **Purpose:** `curl_easy_reset` resolving rewind failure after redirect.
- **Key symbols/config:** keywords `CURLOPT_READFUNCTION`, `rewind`.
- **Deps/integration/risk notes:** Handle reset and upload rewind state correctness.

### `sources/base-system/curl/tests/data/test3035`
- **Purpose:** Retry failed HTTP download with keep-data + auto-resume.
- **Key symbols/config:** `--continue-at - --retry 4 --retry-all-errors`; mixed 200/206/404 responses.
- **Deps/integration/risk notes:** Complex resume state; validates final reconstructed file.

### `sources/base-system/curl/tests/data/test3036`
- **Purpose:** `--no-clobber` + `--retry` + `--output-dir` conflict when target path is file.
- **Key symbols/config:** output dir points to existing file; expected `23`.
- **Deps/integration/risk notes:** Filesystem error handling during retry loops.

### `sources/base-system/curl/tests/data/test304`
- **Purpose:** HTTPS multipart form upload.
- **Key symbols/config:** `-F` fields and large file part.
- **Deps/integration/risk notes:** TLS + MIME encoder integration.

### `sources/base-system/curl/tests/data/test305`
- **Purpose:** HTTPS verify failure with bad CA cert.
- **Key symbols/config:** fake `--cacert`, `--no-ca-native`; error `77,60`.
- **Deps/integration/risk notes:** Backend-dependent CA load vs verify error mapping.

### `sources/base-system/curl/tests/data/test306`
- **Purpose:** HTTPS with HTTP/0.9-style body-only response.
- **Key symbols/config:** requires `--http0.9`.
- **Deps/integration/risk notes:** Protocol downgrade acceptance on TLS.

### `sources/base-system/curl/tests/data/test307`
- **Purpose:** OpenSSL engine selection (`--engine openssl`) on HTTPS.
- **Key symbols/config:** feature `OpenSSL`, precheck script.
- **Deps/integration/risk notes:** Engine wiring path.

### `sources/base-system/curl/tests/data/test308`
- **Purpose:** Invalid crypto engine selection failure.
- **Key symbols/config:** `--engine invalid-...`; error `53`.
- **Deps/integration/risk notes:** Error propagation for engine init.

### `sources/base-system/curl/tests/data/test309`
- **Purpose:** Redirect from HTTP to HTTPS with `-L`.
- **Key symbols/config:** `--insecure`; verify second GET to HTTPS port.
- **Deps/integration/risk notes:** Cross-scheme redirect and TLS upgrade behavior.

### `sources/base-system/curl/tests/data/test31`
- **Purpose:** Stress cookie parser/storage with many malformed/edge cookies.
- **Key symbols/config:** large `Set-Cookie` matrix, cookiejar output verification.
- **Deps/integration/risk notes:** High-risk parser logic (domain/path/secure/httponly/expiry/unicode).

### `sources/base-system/curl/tests/data/test310`
- **Purpose:** HTTPS localhost cert match (`test-localhost.pem`) for non-Schannel.
- **Key symbols/config:** `--cacert`, local-http.
- **Deps/integration/risk notes:** Baseline cert validation path.

### `sources/base-system/curl/tests/data/test3100`
- **Purpose:** RTSP Basic auth handshake.
- **Key symbols/config:** libtest sends `DESCRIBE` twice with/without `Authorization`.
- **Deps/integration/risk notes:** RTSP auth retry flow.

### `sources/base-system/curl/tests/data/test3101`
- **Purpose:** HTTP auth chooses Basic among unknown and Basic challenges.
- **Key symbols/config:** `WWW-Authenticate: Blackmagic` + `Basic`; libtest.
- **Deps/integration/risk notes:** Challenge selection robustness.

### `sources/base-system/curl/tests/data/test3102`
- **Purpose:** Certificate chain order validation via `CURLOPT_CERTINFO`.
- **Key symbols/config:** SSL enabled, excludes wolfSSL.
- **Deps/integration/risk notes:** Backend-specific cert-info availability.

### `sources/base-system/curl/tests/data/test3103`
- **Purpose:** `CURLOPT_COOKIELIST` with no expiry, proxy request.
- **Key symbols/config:** sends `Cookie: c1=v1` to proxied URL.
- **Deps/integration/risk notes:** Session-cookie injection in proxy mode.

### `sources/base-system/curl/tests/data/test3104`
- **Purpose:** `CURLOPT_COOKIELIST` Netscape-format import.
- **Key symbols/config:** proxied GET to `example.com` carries `name=value`.
- **Deps/integration/risk notes:** Netscape cookie line parser path.

### `sources/base-system/curl/tests/data/test3105`
- **Purpose:** `curl_multi_remove_handle` called twice.
- **Key symbols/config:** pure libtest behavioral guard.
- **Deps/integration/risk notes:** Idempotency/error safety in multi API.

### `sources/base-system/curl/tests/data/test3106`
- **Purpose:** HTTPS-to-HTTP redirect on same host/port via proxy, with user creds.
- **Key symbols/config:** initial tunnel GET authenticated, redirected HTTP proxy GET without auth.
- **Deps/integration/risk notes:** Credential stripping on scheme downgrade.

### `sources/base-system/curl/tests/data/test311`
- **Purpose:** Wrong SAN but right CN should fail.
- **Key symbols/config:** cert `test-localhost0h.pem`; expected `60`.
- **Deps/integration/risk notes:** SAN precedence security rule.

### `sources/base-system/curl/tests/data/test312`
- **Purpose:** Null-prefixed CN cert rejection.
- **Key symbols/config:** cert `test-localhost.nn.pem`; error `60`.
- **Deps/integration/risk notes:** Anti-CN-spoof hardening.

### `sources/base-system/curl/tests/data/test313`
- **Purpose:** CRL revocation check failure.
- **Key symbols/config:** `--crlfile ...test-localhost.crl`; error `60`.
- **Deps/integration/risk notes:** Revocation integration path across SSL backends.

### `sources/base-system/curl/tests/data/test314`
- **Purpose:** Brotli compressed HTTP response decode (`--compressed`).
- **Key symbols/config:** `Content-Encoding: br`, large canned payload.
- **Deps/integration/risk notes:** Decompression correctness and Accept-Encoding negotiation.

### `sources/base-system/curl/tests/data/test315`
- **Purpose:** Broken brotli stream should fail.
- **Key symbols/config:** truncated/invalid br bytes; error `61`.
- **Deps/integration/risk notes:** Decoder error handling path.

### `sources/base-system/curl/tests/data/test316`
- **Purpose:** Brotli decode output larger than `CURL_MAX_WRITE_SIZE`.
- **Key symbols/config:** compressed to 31 bytes, expands >16384.
- **Deps/integration/risk notes:** Large decoded-chunk handling and callback chunking.

### `sources/base-system/curl/tests/data/test317`
- **Purpose:** Custom `Authorization` header should not cross-host redirect.
- **Key symbols/config:** proxy request with custom auth header + `--location`.
- **Deps/integration/risk notes:** Sensitive-header stripping on host change.

### `sources/base-system/curl/tests/data/test318`
- **Purpose:** `--location-trusted` keeps custom `Authorization` across host redirect.
- **Key symbols/config:** same as test317 but trusted mode.
- **Deps/integration/risk notes:** Explicit trust override semantics.

### `sources/base-system/curl/tests/data/test319`
- **Purpose:** `--raw` with unknown `Transfer-Encoding` token.
- **Key symbols/config:** `Transfer-Encoding: gobbledigook`; payload treated raw.
- **Deps/integration/risk notes:** Avoid accidental decoding on unknown encodings.

### `sources/base-system/curl/tests/data/test32`
- **Purpose:** `-d` with `-G` converts POST data to query string.
- **Key symbols/config:** expected GET `?foo=...`.
- **Deps/integration/risk notes:** CLI method-selection logic.

### `sources/base-system/curl/tests/data/test320`
- **Purpose:** TLS-SRP HTTPS success path with valid user/pass.
- **Key symbols/config:** `--tlsauthtype SRP --tlsuser jsmith --tlspassword abc`.
- **Deps/integration/risk notes:** SRP handshake integration and server-side user propagation.

### `sources/base-system/curl/tests/data/test3200`
- **Purpose:** `curl_get_line` unit tests.
- **Key symbols/config:** unittest executable invocation.
- **Deps/integration/risk notes:** Line parser utility coverage.

### `sources/base-system/curl/tests/data/test3201`
- **Purpose:** PROXY protocol with spoofed IPv4 client IP.
- **Key symbols/config:** `--haproxy-clientip 192.168.1.1`.
- **Deps/integration/risk notes:** Correct PROXY line synthesis for IPv4.

### `sources/base-system/curl/tests/data/test3202`
- **Purpose:** PROXY protocol with spoofed IPv6 client IP.
- **Key symbols/config:** `--haproxy-clientip 2001:db8::` over http-ipv6.
- **Deps/integration/risk notes:** TCP6 PROXY line formatting and local-port variability stripping.

### `sources/base-system/curl/tests/data/test3203`
- **Purpose:** file:// directory listing output check.
- **Key symbols/config:** no-include; verifies listed filename.
- **Deps/integration/risk notes:** Directory listing behavior and stdout formatting.

### `sources/base-system/curl/tests/data/test3204`
- **Purpose:** Combined `--etag-compare` and `--etag-save` on existing file with `304`.
- **Key symbols/config:** preloaded etag file; `If-None-Match` sent.
- **Deps/integration/risk notes:** Ensure save step doesn’t corrupt existing etag on not-modified.

### `sources/base-system/curl/tests/data/test3205`
- **Purpose:** Cipher suite name lookup unit tests.
- **Key symbols/config:** `unittest cipher_suite`.
- **Deps/integration/risk notes:** TLS naming compatibility logic.

### `sources/base-system/curl/tests/data/test3206`
- **Purpose:** IMAP custom `FETCH` command with large literal (~7KB).
- **Key symbols/config:** `-X 'FETCH 456 ("fake {50}" BODY[TEXT])'`.
- **Deps/integration/risk notes:** Literal parser must ignore `{50}` inside quoted string.

### `sources/base-system/curl/tests/data/test3207`
- **Purpose:** Concurrent HTTPS GETs with shared SSL session cache.
- **Key symbols/config:** libtest, OpenSSL, repeated output, allocation cap.
- **Deps/integration/risk notes:** Session cache sharing and concurrency safety.

### `sources/base-system/curl/tests/data/test3208`
- **Purpose:** easy_perform → multi_perform → easy_perform on same handle.
- **Key symbols/config:** libtest with HTTPS server.
- **Deps/integration/risk notes:** State transitions and reuse across APIs.

### `sources/base-system/curl/tests/data/test3209`
- **Purpose:** IMAP APPEND upload with explicit flags set.
- **Key symbols/config:** `--upload-flags answered,deleted,draft,flagged,seen`.
- **Deps/integration/risk notes:** Flag mapping to IMAP system flags.

### `sources/base-system/curl/tests/data/test321`
- **Purpose:** TLS-SRP auth failure (bad user+password).
- **Key symbols/config:** expected error `35`.
- **Deps/integration/risk notes:** SRP handshake failure mapping.

### `sources/base-system/curl/tests/data/test3210`
- **Purpose:** IMAP upload with `--upload-flags -seen` (unread).
- **Key symbols/config:** APPEND command without `\Seen`.
- **Deps/integration/risk notes:** Negative flag semantics.

### `sources/base-system/curl/tests/data/test3211`
- **Purpose:** `uint_bset` unit tests.
- **Key symbols/config:** unittest only.
- **Deps/integration/risk notes:** Bitset primitive correctness.

### `sources/base-system/curl/tests/data/test3212`
- **Purpose:** Additional `uint_bset` unit coverage.
- **Key symbols/config:** duplicate keyword/name.
- **Deps/integration/risk notes:** Likely variant build/config path.

### `sources/base-system/curl/tests/data/test3213`
- **Purpose:** `uint_spbset` unit tests.
- **Key symbols/config:** sparse bitset utility.
- **Deps/integration/risk notes:** Memory/perf behavior of sparse representation.

### `sources/base-system/curl/tests/data/test3214`
- **Purpose:** Struct size checks.
- **Key symbols/config:** unittest `size`.
- **Deps/integration/risk notes:** ABI/layout drift detection.

### `sources/base-system/curl/tests/data/test3215`
- **Purpose:** SMTP DSN parameter support.
- **Key symbols/config:** `MAIL FROM ... RET=HDRS`, `RCPT TO ... NOTIFY=...`.
- **Deps/integration/risk notes:** DSN token passthrough to SMTP commands.

### `sources/base-system/curl/tests/data/test3216`
- **Purpose:** Rate-limit unit tests.
- **Key symbols/config:** unittest `ratelimit`.
- **Deps/integration/risk notes:** Throughput control math and edge timing.

### `sources/base-system/curl/tests/data/test3217`
- **Purpose:** FTP PWD response containing control char `%03` should fail.
- **Key symbols/config:** server PWD crafted with control byte; error `8`.
- **Deps/integration/risk notes:** Control-channel sanitization.

### `sources/base-system/curl/tests/data/test3218`
- **Purpose:** FTP PWD with embedded CR should fail.
- **Key symbols/config:** `%0d` in path; error `8`.
- **Deps/integration/risk notes:** CRLF injection defense.

### `sources/base-system/curl/tests/data/test3219`
- **Purpose:** `CURLPROTO_MASK` definition/unit checks.
- **Key symbols/config:** keyword `define`.
- **Deps/integration/risk notes:** Compile-time protocol mask consistency.

### `sources/base-system/curl/tests/data/test322`
- **Purpose:** TLS-SRP failure with valid user but bad password.
- **Key symbols/config:** expected error `35`.
- **Deps/integration/risk notes:** Auth-failure branch distinct from unknown user.

### `sources/base-system/curl/tests/data/test3220`
- **Purpose:** PROXY protocol with spoofed global IPv6 client IP.
- **Key symbols/config:** `--haproxy-clientip "2a04:4e42::347"`.
- **Deps/integration/risk notes:** TCP6 PROXY line generation for non-local addresses.

### `sources/base-system/curl/tests/data/test323`
- **Purpose:** SRP requested against non-SRP HTTPS server.
- **Key symbols/config:** server `https`, client `--tlsauthtype SRP`; error `35`.
- **Deps/integration/risk notes:** Capability mismatch handling.

### `sources/base-system/curl/tests/data/test324`
- **Purpose:** SRP server with certificate verification enabled (no `--insecure`) fails.
- **Key symbols/config:** expected error `60`.
- **Deps/integration/risk notes:** Cert validation still enforced with SRP.

### `sources/base-system/curl/tests/data/test325`
- **Purpose:** Redirect denied by `--proto-redir -http`.
- **Key symbols/config:** HTTPS response redirects to HTTP; error `1`.
- **Deps/integration/risk notes:** Redirect protocol policy enforcement.

### `sources/base-system/curl/tests/data/test326`
- **Purpose:** `--raw` preserves chunked wire format in output.
- **Key symbols/config:** response chunked; datacheck expects raw chunks.
- **Deps/integration/risk notes:** Decoder bypass behavior.

### `sources/base-system/curl/tests/data/test327`
- **Purpose:** Cookiejar file must still be created when final cookie set is empty.
- **Key symbols/config:** set then expire same cookie in second request.
- **Deps/integration/risk notes:** Avoid stale cookie file reuse bugs.

### `sources/base-system/curl/tests/data/test328`
- **Purpose:** `Content-Encoding: none` with `--compressed`.
- **Key symbols/config:** verifies request/accept-encoding behavior, successful plain body.
- **Deps/integration/risk notes:** Unknown/identity-like encoding handling.

### `sources/base-system/curl/tests/data/test329`
- **Purpose:** Cookie expiry via `Max-Age=0/-1` removes cookie.
- **Key symbols/config:** preload jars, host override, two requests.
- **Deps/integration/risk notes:** Expiration semantics and cookie merge order.

### `sources/base-system/curl/tests/data/test33`
- **Purpose:** HTTP PUT resume using `Content-Range`.
- **Key symbols/config:** `-T file -C 50`; verifies `Content-Range: bytes 50-99/100`.
- **Deps/integration/risk notes:** Upload resume offset math.

### `sources/base-system/curl/tests/data/test330`
- **Purpose:** Custom `Cookie:` header should not be forwarded on redirect to new host.
- **Key symbols/config:** proxy mode + `--location`.
- **Deps/integration/risk notes:** Sensitive header scoping like auth case.

### `sources/base-system/curl/tests/data/test3300`
- **Purpose:** `thrdpool` unit tests.
- **Key symbols/config:** unittest threads.
- **Deps/integration/risk notes:** Thread pool scheduling/race coverage.

### `sources/base-system/curl/tests/data/test3301`
- **Purpose:** `thrdqueue` unit tests.
- **Key symbols/config:** unittest threads.
- **Deps/integration/risk notes:** Queue synchronization correctness.

### `sources/base-system/curl/tests/data/test3302`
- **Purpose:** `CURLOPT_GSSAPI_DELEGATION` stores flags in set struct.
- **Key symbols/config:** unittest keyword references GSS-API/SSPI builds.
- **Deps/integration/risk notes:** Option storage consistency across auth backends.

### `sources/base-system/curl/tests/data/test3303`
- **Purpose:** Connection reuse matching distinguishes mTLS key/cert fields.
- **Key symbols/config:** unittest TLS/mTLS.
- **Deps/integration/risk notes:** Prevent unsafe reuse across different client cert identities.

### `sources/base-system/curl/tests/data/test3304`
- **Purpose:** TLS session cache peer-key discrimination on mTLS fields.
- **Key symbols/config:** key/key_type/cert_type compared.
- **Deps/integration/risk notes:** Session cache isolation by client-auth material.

### `sources/base-system/curl/tests/data/test331`
- **Purpose:** Cookie handling with short hostname (`moo`) through proxy.
- **Key symbols/config:** first response sets cookie; second request sends it.
- **Deps/integration/risk notes:** Hostname/domain matching edge with non-FQDN hosts.

### `sources/base-system/curl/tests/data/test332`
- **Purpose:** TFTP retrieve with custom `--tftp-blksize 400`.
- **Key symbols/config:** RRQ includes `blksize=400`.
- **Deps/integration/risk notes:** Non-default block size negotiation.

### `sources/base-system/curl/tests/data/test333`
- **Purpose:** Reject invalid `--no-` form on non-boolean option.
- **Key symbols/config:** `--no-proxy "hey"`; error `2`.
- **Deps/integration/risk notes:** Command-line UX/parser safeguards.

### `sources/base-system/curl/tests/data/test334`
- **Purpose:** HTTP 204 with `Transfer-Encoding: chunked`.
- **Key symbols/config:** no body expected despite TE header.
- **Deps/integration/risk notes:** Status-code semantics override body framing.

### `sources/base-system/curl/tests/data/test335`
- **Purpose:** Dual digest auth: proxy digest + origin digest with creds in URLs.
- **Key symbols/config:** sequential 407 then 401 then 200; both digest headers on final request.
- **Deps/integration/risk notes:** Multi-layer auth state machine.

### `sources/base-system/curl/tests/data/test336`
- **Purpose:** FTP range download when `SIZE` unsupported.
- **Key symbols/config:** `REPLY SIZE 500`; uses `REST` + `RETR`, then `ABOR`.
- **Deps/integration/risk notes:** Resume/range fallback without reliable size.

### `sources/base-system/curl/tests/data/test337`
- **Purpose:** FTP range with noisy `SIZE` response text.
- **Key symbols/config:** `SIZE` line includes extra words; still parse size.
- **Deps/integration/risk notes:** Robust numeric extraction from atypical server replies.

### `sources/base-system/curl/tests/data/test338`
- **Purpose:** `--anyauth` should not reuse prior unauthenticated connection incorrectly.
- **Key symbols/config:** `--next` second transfer with anyauth/user creds, server monitors disconnect.
- **Deps/integration/risk notes:** Connection reuse/auth race prevention.

### `sources/base-system/curl/tests/data/test339`
- **Purpose:** `--etag-save` captures weak ETag from chunked+trailer response.
- **Key symbols/config:** header `ETag: W/"asdf"`; file should contain that exact token.
- **Deps/integration/risk notes:** Header parsing independent of transfer encoding.

### `sources/base-system/curl/tests/data/test34`
- **Purpose:** Standard chunked transfer decode success.
- **Key symbols/config:** multiple chunks including extension `;heresatest=...`.
- **Deps/integration/risk notes:** Chunk parser baseline and extension tolerance.

### `sources/base-system/curl/tests/data/test340`
- **Purpose:** FTP URL containing `%00` in path should fail early.
- **Key symbols/config:** `--ftp-method singlecwd`; expected error `3`.
- **Deps/integration/risk notes:** NUL-byte URL sanitization.

### `sources/base-system/curl/tests/data/test341`
- **Purpose:** `--etag-compare` with missing file sends empty ETag.
- **Key symbols/config:** request header `If-None-Match: ""`.
- **Deps/integration/risk notes:** Missing-state fallback behavior.

### `sources/base-system/curl/tests/data/test342`
- **Purpose:** `--etag-compare` sends stored ETag.
- **Key symbols/config:** preexisting file with quoted etag.
- **Deps/integration/risk notes:** Input file parsing + conditional request generation.

### `sources/base-system/curl/tests/data/test343`
- **Purpose:** `--etag-compare` + `--etag-save` writing new ETag to separate file.
- **Key symbols/config:** compare old, save new `"21025-dc7-11111"`.
- **Deps/integration/risk notes:** Simultaneous compare/save path.

### `sources/base-system/curl/tests/data/test344`
- **Purpose:** Compare/save when compare file doesn’t exist.
- **Key symbols/config:** sends `If-None-Match: ""`, saves new ETag to same path.
- **Deps/integration/risk notes:** Bootstrap behavior for first-run etag files.

### `sources/base-system/curl/tests/data/test345`
- **Purpose:** Compare/save to same existing file updates in place.
- **Key symbols/config:** preexisting ETag overwritten with new one.
- **Deps/integration/risk notes:** Read-then-write atomicity expectations.

### `sources/base-system/curl/tests/data/test346`
- **Purpose:** Proxy and server basic auth with blank passwords.
- **Key symbols/config:** `-U puser:` and `-u suser:` produce base64 with trailing colon.
- **Deps/integration/risk notes:** Empty-password auth encoding.

### `sources/base-system/curl/tests/data/test347`
- **Purpose:** `--etag-save` when incoming ETag header is blank.
- **Key symbols/config:** header `ETag:` empty; output file should be empty.
- **Deps/integration/risk notes:** Avoid writing invalid placeholder data.

### `sources/base-system/curl/tests/data/test348`
- **Purpose:** FTP upload fails with `552 disk full`.
- **Key symbols/config:** servercmd `STOR 552`; expected error `70`.
- **Deps/integration/risk notes:** Maps remote storage failure to specific curl code.

### `sources/base-system/curl/tests/data/test349`
- **Purpose:** `--fail-with-body` on HTTP 404.
- **Key symbols/config:** response body exists; expected error `22`.
- **Deps/integration/risk notes:** Confirms fail-on-status while preserving body behavior semantics.

### `sources/base-system/curl/tests/data/test35`
- **Purpose:** `--data-binary` POST with embedded NUL byte.
- **Key symbols/config:** file contains `%00`; verify correct `Content-Length`.
- **Deps/integration/risk notes:** Binary-safe body sending.

### `sources/base-system/curl/tests/data/test350`
- **Purpose:** FTP root listing with `--ftp-method multicwd`.
- **Key symbols/config:** URL `//` causes `CWD /`.
- **Deps/integration/risk notes:** Root-path handling under multicwd strategy.

### `sources/base-system/curl/tests/data/test351`
- **Purpose:** FTP root listing with `--ftp-method nocwd`.
- **Key symbols/config:** sends `LIST /` without changing directory.
- **Deps/integration/risk notes:** Root path composition in nocwd mode.

### `sources/base-system/curl/tests/data/test352`
- **Purpose:** FTP root listing with `--ftp-method singlecwd`.
- **Key symbols/config:** single `CWD /` then `LIST`.
- **Deps/integration/risk notes:** Consistency across ftp-method modes.

### `sources/base-system/curl/tests/data/test353`
- **Purpose:** FTP home-directory list with `singlecwd`.
- **Key symbols/config:** URL `/` (not `//`) yields no explicit CWD.
- **Deps/integration/risk notes:** Distinguishes root vs home semantics.

### `sources/base-system/curl/tests/data/test354`
- **Purpose:** FTP login where USER reply indicates no password needed.
- **Key symbols/config:** server replies `200` to USER; client skips PASS.
- **Deps/integration/risk notes:** Flexible login state transitions.

### `sources/base-system/curl/tests/data/test355`
- **Purpose:** Alt-Svc cache file parser with malformed long timestamp.
- **Key symbols/config:** preloaded alt-svc line with invalid date.
- **Deps/integration/risk notes:** Cache parser robustness to bad entries.

### `sources/base-system/curl/tests/data/test356`
- **Purpose:** Parse incoming Alt-Svc headers; keep only valid mapping.
- **Key symbols/config:** several invalid ports/tokens; valid `h1="nowhere.foo:81"` saved.
- **Deps/integration/risk notes:** Alt-Svc sanitization and persistence.

### `sources/base-system/curl/tests/data/test357`
- **Purpose:** PUT with `Expect: 100-continue` retried after `417`.
- **Key symbols/config:** first request with Expect rejected, second without Expect sends body.
- **Deps/integration/risk notes:** Expect fallback logic for large uploads.

### `sources/base-system/curl/tests/data/test358`
- **Purpose:** Alt-Svc upgrade from HTTP to HTTP/2 (`h2c`) and cache update.
- **Key symbols/config:** `--http2 --alt-svc file` over two URLs.
- **Deps/integration/risk notes:** Alt-Svc resolution + protocol-switch integration.

### `sources/base-system/curl/tests/data/test359`
- **Purpose:** Similar Alt-Svc HTTP/2 translation case with HTTPS port in URL string.
- **Key symbols/config:** preloaded h2 mapping for `%HTTPSPORT`.
- **Deps/integration/risk notes:** Cache keying by authority/port and repeated use.

### `sources/base-system/curl/tests/data/test36`
- **Purpose:** Bad chunked transfer should error.
- **Key symbols/config:** illegal chunk token after first chunk; error `56`.
- **Deps/integration/risk notes:** Decoder must fail after partial delivery.

### `sources/base-system/curl/tests/data/test360`
- **Purpose:** Conflict when both `--fail` and `--fail-with-body` passed.
- **Key symbols/config:** stderr warns `--fail` deselects fail-with-body.
- **Deps/integration/risk notes:** Option precedence UX guardrail.

### `sources/base-system/curl/tests/data/test361`
- **Purpose:** `--fail-with-body` behavior with multiple URLs.
- **Key symbols/config:** two 404 fetches; overall error `22`.
- **Deps/integration/risk notes:** Multi-transfer error propagation.

### `sources/base-system/curl/tests/data/test362`
- **Purpose:** FTP resumed upload (`--continue-at -`) when target absent.
- **Key symbols/config:** issues `SIZE` then falls back to full `STOR`.
- **Deps/integration/risk notes:** Resume bootstrap for missing remote file.

### `sources/base-system/curl/tests/data/test363`
- **Purpose:** CONNECT tunnel with intentionally tiny send chunks.
- **Key symbols/config:** env `CURL_SMALLREQSEND=8`, `CURL_SMALLSENDS=8`.
- **Deps/integration/risk notes:** Partial-send robustness on proxy and tunneled POST paths.

### `sources/base-system/curl/tests/data/test364`
- **Purpose:** HTTPS PUT of small file.
- **Key symbols/config:** `-T file`, content-length verification.
- **Deps/integration/risk notes:** TLS upload baseline.

### `sources/base-system/curl/tests/data/test365`
- **Purpose:** Response containing both `Content-Length` and `Transfer-Encoding: chunked`.
- **Key symbols/config:** chunked body should be used.
- **Deps/integration/risk notes:** Correct precedence (TE over CL) to avoid smuggling issues.

### `sources/base-system/curl/tests/data/test366`
- **Purpose:** `--retry-max-time` with very long `Retry-After`.
- **Key symbols/config:** server sends `Retry-After: 200`, max retry time `10`.
- **Deps/integration/risk notes:** Retry scheduler should respect upper bound.

### `sources/base-system/curl/tests/data/test367`
- **Purpose:** URL with empty username and non-empty password (`:example@`).
- **Key symbols/config:** basic auth header `:example`.
- **Deps/integration/risk notes:** Credential parsing edge.

### `sources/base-system/curl/tests/data/test368`
- **Purpose:** Range syntax normalization for `-r 4`.
- **Key symbols/config:** sends `Range: bytes=4-`.
- **Deps/integration/risk notes:** CLI range parser behavior.

### `sources/base-system/curl/tests/data/test369`
- **Purpose:** `--etag-save` to bad path should not break subsequent `--next` transfer.
- **Key symbols/config:** first transfer bad etag path; second transfer with `--include -o`.
- **Deps/integration/risk notes:** Per-transfer error isolation and continuation.

### `sources/base-system/curl/tests/data/test37`
- **Purpose:** HTTP GET with empty server response -> error path.
- **Key symbols/config:** expected `52`.
- **Deps/integration/risk notes:** Duplicate coverage of empty-reply classification.

### `sources/base-system/curl/tests/data/test370`
- **Purpose:** `--etag-save` with bad path and no reachable server.
- **Key symbols/config:** `NOLISTENPORT`; expected local/file error `26`.
- **Deps/integration/risk notes:** Confirms failure source precedence.

### `sources/base-system/curl/tests/data/test371`
- **Purpose:** More `-o` outputs than URLs should warn.
- **Key symbols/config:** one URL, two output files; warning text verified.
- **Deps/integration/risk notes:** User-facing diagnostic stability.

### `sources/base-system/curl/tests/data/test372`
- **Purpose:** Binary zero in response body (not headers) is allowed.
- **Key symbols/config:** `--raw`, `Content-Length: 2`, body includes `%00`.
- **Deps/integration/risk notes:** Distinguishes body binary-safety from header strictness.

### `sources/base-system/curl/tests/data/test373`
- **Purpose:** Chunked transfer with binary-zero payload across multiple chunks.
- **Key symbols/config:** four `0x100` chunks of zeros.
- **Deps/integration/risk notes:** Dechunk path must remain binary-safe.

### `sources/base-system/curl/tests/data/test374`
- **Purpose:** GIF binary payload (no trailing newline in data block).
- **Key symbols/config:** raw hex GIF data in body.
- **Deps/integration/risk notes:** Binary payload integrity in test harness and transfer stack.

### `sources/base-system/curl/tests/data/test375`
- **Purpose:** Build without proxy support should reject `--proxy`.
- **Key symbols/config:** feature `!proxy`; error `4`.
- **Deps/integration/risk notes:** Compile-time feature gating + clear diagnostics.

### `sources/base-system/curl/tests/data/test376`
- **Purpose:** `--remove-on-error` removes partial output on transfer error (`18`).
- **Key symbols/config:** misleading `Content-Length` larger than body.
- **Deps/integration/risk notes:** Prevents stale partial files after short reads.

### `sources/base-system/curl/tests/data/test378`
- **Purpose:** Reject simultaneous `-T` (PUT) and `-d` (POST).
- **Key symbols/config:** expected error `2` + explicit warnings.
- **Deps/integration/risk notes:** CLI method-conflict validation.

### `sources/base-system/curl/tests/data/test379`
- **Purpose:** `--remove-on-error` with `--no-clobber` when alternate filename is used.
- **Key symbols/config:** existing `save` preserved; new `save.1` created then emptied on error.
- **Deps/integration/risk notes:** No-clobber numbering + cleanup interaction.

### `sources/base-system/curl/tests/data/test38`
- **Purpose:** Resume download request when server doesn’t support ranges.
- **Key symbols/config:** sends `Range: bytes=78-`; error `33`; file unchanged.
- **Deps/integration/risk notes:** Resume-failure data safety.

### `sources/base-system/curl/tests/data/test380`
- **Purpose:** netrc credential selection based on username from URL.
- **Key symbols/config:** URL `mary@host`; netrc has multiple logins for same machine.
- **Deps/integration/risk notes:** Correct user-specific netrc lookup.

### `sources/base-system/curl/tests/data/test381`
- **Purpose:** `--netrc-optional` lets URL password override netrc.
- **Key symbols/config:** URL `mary:drfrank@...` with netrc entry for mary.
- **Deps/integration/risk notes:** Credential source precedence (URL over optional netrc).

