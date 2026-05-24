# Research: sources/base-system/curl/tests/data/test1234

Source group: `group-001380-345cbdb53442`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/curl/tests/data/test1142`
Purpose: Proxy + `-L` redirect parsing edge case (`Location: http:////...`).  
Symbols/config: `-x`, `-L`, expected `CURLE_URL_MALFORMAT(3)`.  
Deps/integration: HTTP client + proxy URL parser + redirect resolver.  
Risks/study: Guards against accepting malformed absolute URLs during proxy-follow redirect flow.

## `sources/base-system/curl/tests/data/test1143`
Purpose: Accept `http:/host/...` (single slash) URL form.  
Symbols/config: `MSYS2_ARG_CONV_EXCL=http:/` to avoid shell path rewriting.  
Deps/integration: URL parser normalization + platform argv handling.  
Risks/study: Platform-dependent parsing; ensures curl canonicalizes sloppy but valid input.

## `sources/base-system/curl/tests/data/test1144`
Purpose: `HEAD` request with HTTP/0.9-style body-only response.  
Symbols/config: `-I --http0.9`, expected `CURLE_WEIRD_SERVER_REPLY(8)`.  
Deps/integration: Method semantics vs protocol parser.  
Risks/study: Prevents treating body-only replies as valid HEAD responses.

## `sources/base-system/curl/tests/data/test1145`
Purpose: Reject `file://` with non-local host.  
Symbols/config: `file://bad-host...`, expects `3`.  
Deps/integration: file URL host validation (localhost/127.0.0.1 only).  
Risks/study: Prevents ambiguous remote-host file semantics.

## `sources/base-system/curl/tests/data/test1146`
Purpose: Validate `--proto-default file` for path-only input.  
Symbols/config: `--proto-default file %PWD/...`, expects success.  
Deps/integration: scheme inference logic.  
Risks/study: Confirms default protocol substitution works for local file reads.

## `sources/base-system/curl/tests/data/test1147`
Purpose: Load request headers from file via `-H @file`.  
Symbols/config: includes valid/invalid lines, blank `User-Agent:` removal behavior.  
Deps/integration: header-file parser + internal default header override rules.  
Risks/study: Ensures malformed header lines are ignored and explicit blanking works.

## `sources/base-system/curl/tests/data/test1148`
Purpose: Progress bar format validation.  
Symbols/config: `-#`, stderr capture, regex strip to match locale decimal separator.  
Deps/integration: transfer meter output path.  
Risks/study: Output formatting regressions; locale-sensitive decimal handling.

## `sources/base-system/curl/tests/data/test1149`
Purpose: Compare FTP `--ftp-method multicwd` then `nocwd` in one invocation.  
Symbols/config: `--next`, expected CWD/LIST command sequence differences.  
Deps/integration: FTP path state machine and per-transfer option scoping.  
Risks/study: Prevents cross-transfer state leakage.

## `sources/base-system/curl/tests/data/test115`
Purpose: FTP PASV/EPSV failure path.  
Symbols/config: server returns `314` to EPSV/PASV, expect `13`.  
Deps/integration: passive-mode negotiation fallback/error mapping.  
Risks/study: Correct failure classification for malformed passive replies.

## `sources/base-system/curl/tests/data/test1150`
Purpose: Proxy requests to same host with different ports must keep distinct Host/request lines.  
Symbols/config: two URLs via `--proxy`.  
Deps/integration: proxy absolute-URI generation + per-URL host:port handling.  
Risks/study: Avoid cache/key conflation across ports.

## `sources/base-system/curl/tests/data/test1151`
Purpose: Cookie size-limit enforcement for long names/values.  
Symbols/config: boundary cases around 4096 and 3000+ bytes.  
Deps/integration: cookie parser/storage limits.  
Risks/study: Prevent overlong-cookie acceptance and memory abuse.

## `sources/base-system/curl/tests/data/test1152`
Purpose: FTP `PWD` with unclosed quote should fail cleanly.  
Symbols/config: malformed `257 "just one`, expect `8`.  
Deps/integration: FTP quoted-path parser.  
Risks/study: Defensive parsing; avoid undefined path state.

## `sources/base-system/curl/tests/data/test1153`
Purpose: FTP `PWD` with escaped quotes (`"/""hello"""`) parsing.  
Symbols/config: expects successful CWD/LIST sequence.  
Deps/integration: quote-unescape logic in FTP path handling.  
Risks/study: Correctly parse RFC-style double-quote escapes.

## `sources/base-system/curl/tests/data/test1154`
Purpose: Reject extremely large response header line (~100K).  
Symbols/config: oversized `Long:` header, expect `CURLE_TOO_LARGE(100)`.  
Deps/integration: HTTP header size limits.  
Risks/study: DoS/memory protection boundary.

## `sources/base-system/curl/tests/data/test1155`
Purpose: Cookie with attribute keyword used as cookie name (`domain=value`).  
Symbols/config: `Set-Cookie: domain=value;path=/`.  
Deps/integration: cookie tokenization between name/value and attributes.  
Risks/study: Avoid mis-parsing reserved words as attributes when in name position.

## `sources/base-system/curl/tests/data/test1156`
Purpose: Resume/range error combinations via libtest helper (`lib%TESTNUMBER`).  
Symbols/config: varied `Content-Range` + `416` patterns; stdout `0`; alloc limit.  
Deps/integration: range/resume validation logic in libcurl API path.  
Risks/study: subtle protocol-state combinations; memory-footprint guard.

## `sources/base-system/curl/tests/data/test1157`
Purpose: `-H @emptyfile` should add nothing extra.  
Symbols/config: empty header file.  
Deps/integration: header-file parser empty-input behavior.  
Risks/study: no phantom blank headers.

## `sources/base-system/curl/tests/data/test1158`
Purpose: Multipart form escaping when filename contains `"`.  
Symbols/config: multiple `-F` variants, `%22` encoding expectation.  
Deps/integration: MIME/form filename quoting and percent-escaping.  
Risks/study: injection-safe header generation for multipart parts.

## `sources/base-system/curl/tests/data/test1159`
Purpose: `%{redirect_url}` output when Location has unsupported scheme.  
Symbols/config: `Location: ht3p://...`, `-w %{redirect_url}`.  
Deps/integration: redirect parser + write-out variables.  
Risks/study: should expose redirect target without following invalid scheme.

## `sources/base-system/curl/tests/data/test116`
Purpose: Active FTP (`-P`) with EPRT rejected then PORT malformed reply.  
Symbols/config: IPv6 feature required, expect `30`.  
Deps/integration: EPRT→PORT fallback and active-connect error mapping.  
Risks/study: mixed active-mode failures on dual-stack builds.

## `sources/base-system/curl/tests/data/test1160`
Purpose: Reject oversized odd-format cookie (`4000` name + `4096` value).  
Symbols/config: cookie jar expected empty.  
Deps/integration: cookie max-size and parser rejection path.  
Risks/study: memory/CPU hardening.

## `sources/base-system/curl/tests/data/test1161`
Purpose: duplicate `path` attributes in one cookie.  
Symbols/config: `path=;path=/`, output should use `/`.  
Deps/integration: attribute precedence resolution.  
Risks/study: deterministic handling of duplicated attrs.

## `sources/base-system/curl/tests/data/test1162`
Purpose: FTP wildcard parser robustness with unusual pattern chars.  
Symbols/config: lib576, MSYS2 backslash conversion exclusion, expect `78`.  
Deps/integration: wildcard/ftplist parser + platform argv behavior.  
Risks/study: pattern parser hardening; marked `flaky`.

## `sources/base-system/curl/tests/data/test1163`
Purpose: wildcard pattern ending with open bracket.  
Symbols/config: `*[][` pattern, expect `78`.  
Deps/integration: wildcard tokenizer error-tolerance.  
Risks/study: malformed glob should fail predictably, not crash.

## `sources/base-system/curl/tests/data/test1164`
Purpose: HTTP/0.9 body of many NUL bytes, verify size accounting.  
Symbols/config: `--http0.9 -w %{size_download}`, expected `208`.  
Deps/integration: raw body read path + byte-count accuracy.  
Risks/study: binary-safe counting with no headers.

## `sources/base-system/curl/tests/data/test1165`
Purpose: source-analysis script to sync `CURL_DISABLE_*` configure/source definitions.  
Symbols/config: Perl `test1165.pl`.  
Deps/integration: build-system feature guards vs source `#ifdef`s.  
Risks/study: prevents dead/inconsistent feature toggles.

## `sources/base-system/curl/tests/data/test1166`
Purpose: Ensure cookies are not reused unless cookie engine enabled.  
Symbols/config: two same URLs without `-b/-c`; no `Cookie:` on second request.  
Deps/integration: cookie engine activation semantics.  
Risks/study: avoids implicit cookie persistence surprises.

## `sources/base-system/curl/tests/data/test1167`
Purpose: source-analysis of public symbol prefixing in headers.  
Symbols/config: Perl `test1167.pl`.  
Deps/integration: API namespace hygiene.  
Risks/study: prevents accidental exported symbol collisions.

## `sources/base-system/curl/tests/data/test1168`
Purpose: redirect + credentials containing `#` in user/pass.  
Symbols/config: `-u "catmai#d:#DZa..." -L`; auth header must persist across redirect.  
Deps/integration: credential parser, URL fragment delimiter handling, redirect auth reuse.  
Risks/study: parser ambiguity around `#` in auth segment.

## `sources/base-system/curl/tests/data/test1169`
Purpose: verify `runtests.pl -L` library hook execution.  
Symbols/config: custom Perl snippet exits `123`; expect same code.  
Deps/integration: test harness extensibility option parsing.  
Risks/study: CI tooling compatibility.

## `sources/base-system/curl/tests/data/test117`
Purpose: FTP TYPE command failure after passive negotiation fallback.  
Symbols/config: EPSV/PASV failures then `TYPE I` returns `314`, expect `17`.  
Deps/integration: FTP transfer-mode negotiation and error mapping.  
Risks/study: correct propagation of TYPE failures.

## `sources/base-system/curl/tests/data/test1170`
Purpose: `--tr-encoding` decode `Transfer-Encoding: gzip, chunked` with removed `Connection:` header.  
Symbols/config: `-H "Connection:"`, expects TE negotiation headers.  
Deps/integration: TE header generation and decoding pipeline.  
Risks/study: ensure explicit header removal does not break required `Connection: TE`.

## `sources/base-system/curl/tests/data/test1171`
Purpose: same as 1170 but blanked header syntax `-H "Connection;"`.  
Symbols/config: alternate blank-header notation.  
Deps/integration: header override parser equivalence.  
Risks/study: consistency between `:` and `;` blanking forms.

## `sources/base-system/curl/tests/data/test1172`
Purpose: deny HTTP/0.9 response with `--no-http0.9`.  
Symbols/config: body-only response, expect `1`.  
Deps/integration: protocol downgrade guard.  
Risks/study: security posture against ambiguous non-HTTP replies.

## `sources/base-system/curl/tests/data/test1173`
Purpose: manpage syntax checker across docs sets.  
Symbols/config: Perl script scans `.1`/`.3` docs + symbols file; expects `ok`.  
Deps/integration: docs consistency tooling.  
Risks/study: broken manual formatting/linkage.

## `sources/base-system/curl/tests/data/test1174`
Purpose: default behavior also denies HTTP/0.9 (without explicit flag).  
Symbols/config: expect `1`.  
Deps/integration: default protocol strictness.  
Risks/study: regression guard for default security baseline.

## `sources/base-system/curl/tests/data/test1175`
Purpose: verify `symbols-in-versions` and `libcurl-errors.3` sync.  
Symbols/config: Perl `test1175.pl`.  
Deps/integration: ABI/doc synchronization.  
Risks/study: stale docs for error enums.

## `sources/base-system/curl/tests/data/test1176`
Purpose: output filename pattern `#0` when URL is not glob-expanded.  
Symbols/config: `-o base-#0`.  
Deps/integration: output template expansion only when globbing variables exist.  
Risks/study: avoid accidental placeholder substitution.

## `sources/base-system/curl/tests/data/test1177`
Purpose: verify `CURL_VERSION_*` names are consistent in docs/headers/source.  
Symbols/config: Perl `test1177.pl` inputs specific files.  
Deps/integration: feature-bit API/documentation sync.  
Risks/study: mismatched feature reporting.

## `sources/base-system/curl/tests/data/test1178`
Purpose: proxy auth with very long credentials (>256 bytes).  
Symbols/config: `-U` with 400/600 char parts, expected full Basic header.  
Deps/integration: credential storage/base64 encoding size handling.  
Risks/study: truncation/overflow regressions.

## `sources/base-system/curl/tests/data/test1179`
Purpose: unknown CLI option error text and code.  
Symbols/config: `--never-implemented`, expect code `2` and help hint.  
Deps/integration: cmdline parser + manual feature-gated diagnostics.  
Risks/study: user-facing UX consistency.

## `sources/base-system/curl/tests/data/test118`
Purpose: FTP RETR failure path (SIZE unsupported fallback).  
Symbols/config: `RETR 314`, expect `19`.  
Deps/integration: download command sequence and RETR error mapping.  
Risks/study: distinguish RETR failure vs connect failure.

## `sources/base-system/curl/tests/data/test1180`
Purpose: proxy request with user-supplied `Proxy-Connection` via `-H`.  
Symbols/config: `-H "Proxy-Connection: Keep-Alive"` + proxy mode.  
Deps/integration: header forwarding to proxy request path.  
Risks/study: duplicate/conflicting proxy headers.

## `sources/base-system/curl/tests/data/test1181`
Purpose: same proxy header test using `--proxy-header`.  
Symbols/config: `--proxy-header "Proxy-Connection: Keep-Alive"`.  
Deps/integration: proxy-only header channel correctness.  
Risks/study: ensures proxy header scoping is honored.

## `sources/base-system/curl/tests/data/test1182`
Purpose: verify `runtests.pl -E` exclude-file support.  
Symbols/config: dynamic test dir/log dir + exclude file + postcheck grep.  
Deps/integration: test harness filtering logic.  
Risks/study: CI test selection reliability.

## `sources/base-system/curl/tests/data/test1183`
Purpose: verify `%TESTNUMBER` token substitution in command expansion.  
Symbols/config: URL/path should resolve to actual test number.  
Deps/integration: test harness variable templating.  
Risks/study: prevents false positives from unresolved placeholders.

## `sources/base-system/curl/tests/data/test1184`
Purpose: CONNECT tunnel + redirect + custom User-Agent propagation.  
Symbols/config: `-p -x ... -L -H "User-Agent: ..."`; two CONNECTs and two GETs.  
Deps/integration: proxy tunnel lifecycle, redirect handling, custom header persistence.  
Risks/study: ensure tunnel reconnect and header continuity across redirects.

## `sources/base-system/curl/tests/data/test1185`
Purpose: `checksrc.pl` rule coverage test using intentionally bad C file.  
Symbols/config: many warning/error categories; expect exact diagnostics and exit `5`.  
Deps/integration: style/lint gate tooling.  
Risks/study: regression in lint rules or reporter formatting.

## `sources/base-system/curl/tests/data/test1186`
Purpose: `--form-escape` behavior for quoted filenames in multipart posts.  
Symbols/config: backslash-escaped `"` preserved differently than percent encoding.  
Deps/integration: MIME content-disposition escaping mode toggle.  
Risks/study: interoperability with servers expecting backslash escapes.

## `sources/base-system/curl/tests/data/test1187`
Purpose: SMTP multipart with escaped filename in attachment disposition.  
Symbols/config: `-F` mail form fields; verify SMTP DATA content headers.  
Deps/integration: MIME builder shared by SMTP path.  
Risks/study: proper quoting/backslash escaping in mail attachments.

## `sources/base-system/curl/tests/data/test1188`
Purpose: `%{onerror}%{stderr}%{urlnum}` write-out for multi-URL failures.  
Symbols/config: `-f -s -w ...` with two 404 URLs; expect two stderr lines + code `22`.  
Deps/integration: write-out conditionals and per-transfer variables.  
Risks/study: correct sequencing for multiple URL attempts.

## `sources/base-system/curl/tests/data/test1189`
Purpose: complex `--form-escape` with escaped `name`/`filename` and mixed forms.  
Symbols/config: `-F`, `--form-string`, escaped filename patterns.  
Deps/integration: multipart parser/generator across many form syntaxes.  
Risks/study: header injection/escaping correctness under complex inputs.

## `sources/base-system/curl/tests/data/test119`
Purpose: active FTP (`-P -`) RETR failure mapping.  
Symbols/config: `RETR 314`, expect `19`; strip variable PORT/EPRT lines.  
Deps/integration: active mode command path.  
Risks/study: portability across different active-address formats.

## `sources/base-system/curl/tests/data/test1190`
Purpose: MQTT SUBSCRIBE handshake baseline.  
Symbols/config: binary trace protocol hex; strips random client-id suffix.  
Deps/integration: MQTT packet encoder/decoder + trace output.  
Risks/study: protocol wire compatibility.

## `sources/base-system/curl/tests/data/test1191`
Purpose: MQTT PUBLISH baseline with `-d something`.  
Symbols/config: verify CONNECT/CONNACK/PUBLISH/DISCONNECT frames.  
Deps/integration: MQTT publish path.  
Risks/study: packet length/topic/payload framing correctness.

## `sources/base-system/curl/tests/data/test1192`
Purpose: MQTT subscribe with very long topic (~2K).  
Symbols/config: `%repeat[2048 x A]%/...` in URL; long variable-length field checks.  
Deps/integration: MQTT remaining-length encoding and URL-to-topic parsing.  
Risks/study: boundary handling for large topics.

## `sources/base-system/curl/tests/data/test1193`
Purpose: MQTT publish with ~2K payload from file.  
Symbols/config: large payload hex verification.  
Deps/integration: upload-file to MQTT payload path.  
Risks/study: payload chunking/length field overflow regressions.

## `sources/base-system/curl/tests/data/test1194`
Purpose: MQTT SUBSCRIBE where server sends PUBLISH before SUBACK.  
Symbols/config: servercmd `PUBLISH-before-SUBACK TRUE`.  
Deps/integration: out-of-order control/data packet handling.  
Risks/study: state machine robustness.

## `sources/base-system/curl/tests/data/test1195`
Purpose: MQTT SUBSCRIBE with truncated/short PUBLISH packet.  
Symbols/config: `short-PUBLISH TRUE`, expect `CURLE_PARTIAL_FILE(18)`.  
Deps/integration: MQTT frame length validation.  
Risks/study: malformed packet detection.

## `sources/base-system/curl/tests/data/test1196`
Purpose: MQTT CONNACK error mapping.  
Symbols/config: `error-CONNACK 1`, expect `8`.  
Deps/integration: CONNACK return-code handling.  
Risks/study: proper surfacing of broker rejection.

## `sources/base-system/curl/tests/data/test1197`
Purpose: POST redirected to GET semantics + `%{method}` write-out.  
Symbols/config: `-L -d ... -w %{method}`; 302 then 200.  
Deps/integration: redirect method-switch logic and write-out method variable.  
Risks/study: RFC-compliant method transitions.

## `sources/base-system/curl/tests/data/test1198`
Purpose: MQTT publish empty payload to topic `%20` (single-space topic).  
Symbols/config: `-d ""` and topic decoding.  
Deps/integration: URL decoding to MQTT topic + zero-length payload handling.  
Risks/study: empty payload framing.

## `sources/base-system/curl/tests/data/test1199`
Purpose: MQTT publish empty payload with no topic should fail.  
Symbols/config: URL without topic + `-d ""`, expect `3`.  
Deps/integration: URL validation before MQTT publish.  
Risks/study: prevents invalid publish packet generation.

## `sources/base-system/curl/tests/data/test12`
Purpose: HTTP byte-range request header generation.  
Symbols/config: `-r 100-200`, expect `Range: bytes=100-200` and 206 response support.  
Deps/integration: range request construction.  
Risks/study: compatibility with partial-content workflows.

## `sources/base-system/curl/tests/data/test120`
Purpose: FTP `post-quote` command execution after transfer.  
Symbols/config: `-Q "-DELE file"`.  
Deps/integration: post-transfer quote command queue.  
Risks/study: ordering with RETR and session teardown.

## `sources/base-system/curl/tests/data/test1200`
Purpose: Gopher index request selector formatting.  
Symbols/config: URL `/1/%TESTNUMBER`, expected sent selector `/%TESTNUMBER`.  
Deps/integration: gopher URL-to-selector mapping.  
Risks/study: protocol-specific path construction.

## `sources/base-system/curl/tests/data/test1201`
Purpose: Gopher selector path preservation.  
Symbols/config: `/1/selector/SELECTOR/...` mapping.  
Deps/integration: gopher selector escaping and transmission.  
Risks/study: exact selector bytes matter for legacy servers.

## `sources/base-system/curl/tests/data/test1202`
Purpose: Gopher query (`item type 7`) tab-separated selector+query encoding.  
Symbols/config: `%09` and `%20` decoding.  
Deps/integration: gopher query formatter.  
Risks/study: proper tab delimiter handling.

## `sources/base-system/curl/tests/data/test1203`
Purpose: Gopher over IPv6 server endpoint.  
Symbols/config: `-g gopher://%HOST6IP:%GOPHER6PORT/...`, feature `IPv6`.  
Deps/integration: IPv6 addressing in gopher transport.  
Risks/study: family-specific connect/address formatting.

## `sources/base-system/curl/tests/data/test1204`
Purpose: `--anyauth` parsing when `WWW-Authenticate` has multiple schemes on one line.  
Symbols/config: unknown + Basic in same header line; second request must be Basic.  
Deps/integration: auth challenge parser and selection logic.  
Risks/study: nonstandard header formats in wild servers.

## `sources/base-system/curl/tests/data/test1205`
Purpose: accept large but not-too-large header (~18KB).  
Symbols/config: long custom header value; no explicit error expected.  
Deps/integration: header buffer growth within limits.  
Risks/study: boundary below hard cap.

## `sources/base-system/curl/tests/data/test1206`
Purpose: active FTP data-connection failure with `425`.  
Symbols/config: `NODATACONN425`, `-P -`, expect `10`.  
Deps/integration: active data accept/connect error mapping.  
Risks/study: timely failure and QUIT behavior.

## `sources/base-system/curl/tests/data/test1207`
Purpose: active FTP data-connection failure with `421`.  
Symbols/config: `NODATACONN421`, expect `10`.  
Deps/integration: transient/connection-closure reply handling.  
Risks/study: same error class as 425 path.

## `sources/base-system/curl/tests/data/test1208`
Purpose: no data connection + preliminary `150` leads to timeout path.  
Symbols/config: `NODATACONN150`, max-time, expect `28`; no QUIT expected.  
Deps/integration: multi state-machine timeout + FTP disconnect policy.  
Risks/study: marked flaky/timing-dependent.

## `sources/base-system/curl/tests/data/test1209`
Purpose: no data connection and no preliminary reply timeout behavior.  
Symbols/config: `NODATACONN`, expect `28`.  
Deps/integration: timeout and control-channel validity assumptions.  
Risks/study: subtle cleanup behavior under generic timeout.

## `sources/base-system/curl/tests/data/test121`
Purpose: pre-quote + post-quote around FTP RETR.  
Symbols/config: `-Q "DELE before_transfer"` and `-Q "-DELE after_transfer"`.  
Deps/integration: quote command ordering.  
Risks/study: verify both phases execute in right sequence.

## `sources/base-system/curl/tests/data/test1210`
Purpose: `-J -O` fallback filename when no `Content-Disposition`.  
Symbols/config: URL has query; saved filename should be `%TESTNUMBER`.  
Deps/integration: remote-name extraction logic.  
Risks/study: query stripping, deterministic naming.

## `sources/base-system/curl/tests/data/test1211`
Purpose: FTP PORT + 425 without custom max-time; expected timeout (`28`).  
Symbols/config: `NODATACONN425` and no QUIT in protocol capture.  
Deps/integration: timeout fallback path.  
Risks/study: behavior differs from test1206 due to timing/defaults.

## `sources/base-system/curl/tests/data/test1212`
Purpose: `--noproxy` should bypass SOCKS5 proxy for matching host.  
Symbols/config: `--socks5 ... --noproxy %HOSTIP`.  
Deps/integration: proxy selection precedence.  
Risks/study: avoid accidental proxy attempt and timeout.

## `sources/base-system/curl/tests/data/test1213`
Purpose: host-only URL with proxy should be normalized to `http://host/`.  
Symbols/config: sloppy URL input + `-x`.  
Deps/integration: URL normalization in proxy absolute-form requests.  
Risks/study: ensure proxy path contains trailing slash canonicalization.

## `sources/base-system/curl/tests/data/test1214`
Purpose: URL with query but no slash must normalize before proxy send.  
Symbols/config: `http://host?moo=foo` -> `http://host/?moo=foo`.  
Deps/integration: URL parser + proxy request target generation.  
Risks/study: malformed request-target prevention.

## `sources/base-system/curl/tests/data/test1215`
Purpose: NTLM auth over HTTP proxy request flow.  
Symbols/config: two NTLM Authorization rounds, `--ntlm --proxy`.  
Deps/integration: NTLM handshake state machine in proxied HTTP.  
Risks/study: feature-gated (`NTLM`, `!SSPI`) behavior divergence.

## `sources/base-system/curl/tests/data/test1216`
Purpose: cookie domain tail-matching correctness (`example.fake` vs `bexample.fake`).  
Symbols/config: preloaded cookie jar with host-only and domain cookies; proxy usage.  
Deps/integration: cookie domain-match algorithm.  
Risks/study: prevent over-broad cookie leakage to lookalike domains.

## `sources/base-system/curl/tests/data/test1217`
Purpose: parse FTP `257` response with garbage before quoted path.  
Symbols/config: server PWD reply includes rubbish + `"/this/is/the/path"`.  
Deps/integration: PWD parser and directory reset between transfers.  
Risks/study: robust extraction of current dir.

## `sources/base-system/curl/tests/data/test1218`
Purpose: set cookie on `example.fake`, ensure not sent to prefixed `bexample.fake`.  
Symbols/config: server sets `domain=.example.fake`; repeated URLs through proxy.  
Deps/integration: runtime cookie store + domain matching.  
Risks/study: same-prefix domain confusion defense.

## `sources/base-system/curl/tests/data/test1219`
Purpose: FTP login flow when server sends `230` at welcome (no USER/PASS exchange).  
Symbols/config: servercmd `welcome 230 ...`.  
Deps/integration: FTP auth state shortcut handling.  
Risks/study: tolerate servers with immediate authenticated session.

## `sources/base-system/curl/tests/data/test122`
Purpose: FTP resume download where local size equals remote size.  
Symbols/config: `-C 5`, `SIZE` returns `5`; no RETR should happen.  
Deps/integration: resume logic short-circuit.  
Risks/study: avoid redundant transfer.

## `sources/base-system/curl/tests/data/test1220`
Purpose: `file://` URL ignores query/fragment when reading local file.  
Symbols/config: `file://localhost...txt?a_query...#afragment`.  
Deps/integration: file URL parser path extraction.  
Risks/study: ensure query does not alter filesystem path resolution.

## `sources/base-system/curl/tests/data/test1221`
Purpose: combine `--url-query` variants with `--data-urlencode` POST body.  
Symbols/config: literal, key/value, `@file`, raw `+` prefix semantics.  
Deps/integration: query builder + body encoder co-existence.  
Risks/study: encoding correctness and ordering in final URL.

## `sources/base-system/curl/tests/data/test1222`
Purpose: source-analysis deprecation status/version consistency check.  
Symbols/config: Perl `test1222.pl`.  
Deps/integration: API lifecycle metadata across tree/docs.  
Risks/study: stale deprecation annotations.

## `sources/base-system/curl/tests/data/test1223`
Purpose: write-out vars `%{remote_ip}` and `%{remote_port}`.  
Symbols/config: `-w 'IP ... PORT ...'`.  
Deps/integration: connection info exposure to write-out engine.  
Risks/study: incorrect socket endpoint reporting.

## `sources/base-system/curl/tests/data/test1224`
Purpose: FTP absolute root path fetch using `//path` URL.  
Symbols/config: expects `CWD /` then transfer.  
Deps/integration: FTP path semantics for double slash.  
Risks/study: absolute vs relative path ambiguity.

## `sources/base-system/curl/tests/data/test1225`
Purpose: multiple absolute FTP URLs in one run.  
Symbols/config: two `//foo/...` URLs.  
Deps/integration: per-transfer cwd reset + absolute path handling.  
Risks/study: state carryover between requests.

## `sources/base-system/curl/tests/data/test1226`
Purpose: absolute root fetch with `--ftp-method singlecwd`.  
Symbols/config: single CWD to `/`.  
Deps/integration: singlecwd algorithm with absolute paths.  
Risks/study: method-specific path conversion.

## `sources/base-system/curl/tests/data/test1227`
Purpose: absolute root fetch with `--ftp-method nocwd`.  
Symbols/config: no CWD; uses `SIZE /file`, `RETR /file`.  
Deps/integration: command-path construction in nocwd mode.  
Risks/study: path prefix correctness.

## `sources/base-system/curl/tests/data/test1228`
Purpose: cookie path matching (`/` vs `/hoge`) semantics.  
Symbols/config: two cookies set, second request `/hogege/` should get only root cookie.  
Deps/integration: cookie path-match algorithm (`/hoge` not prefix of `/hogege` boundary).  
Risks/study: subtle path boundary bugs.

## `sources/base-system/curl/tests/data/test1229`
Purpose: Digest auth with username needing escapes (`\` and `"`).  
Symbols/config: URL creds `http://%5cuser%22:... --digest`.  
Deps/integration: digest header quoting/escaping.  
Risks/study: malformed header or auth bypass if escaping wrong.

## `sources/base-system/curl/tests/data/test123`
Purpose: FTP upload resume when remote already complete (`-C 51`).  
Symbols/config: upload file length equals offset, no STOR should occur.  
Deps/integration: upload resume short-circuit.  
Risks/study: prevent accidental append/overwrite.

## `sources/base-system/curl/tests/data/test1230`
Purpose: HTTP CONNECT to IPv6 numeric host through proxy.  
Symbols/config: URL host `[1234:...::4ce]`, `-p -x`.  
Deps/integration: bracketed IPv6 host formatting in CONNECT and Host headers.  
Risks/study: parsing/serialization correctness for IPv6 literals.

## `sources/base-system/curl/tests/data/test1231`
Purpose: remove `..` segments from direct HTTP URL path (but not query/fragment).  
Symbols/config: two URLs with path/query/fragment dotdots.  
Deps/integration: URL path normalization algorithm.  
Risks/study: directory traversal normalization consistency.

## `sources/base-system/curl/tests/data/test1232`
Purpose: same dotdot normalization behavior when using HTTP proxy absolute-form URLs.  
Symbols/config: `--proxy` with remote host+port URLs.  
Deps/integration: normalization before proxy request-line build.  
Risks/study: proxy path mismatch/security regressions.

## `sources/base-system/curl/tests/data/test1233`
Purpose: EPSV port connect failure fallback to PASV.  
Symbols/config: server gives EPSV port 1 (assumed closed).  
Deps/integration: passive mode retry strategy.  
Risks/study: robust fallback on data-port connect errors.

## `sources/base-system/curl/tests/data/test1234`
Purpose: malformed `{}` glob syntax should fail URL parse.  
Symbols/config: broken brace patterns, expect `3`.  
Deps/integration: glob parser validation.  
Risks/study: avoid parser crashes/overflow.

## `sources/base-system/curl/tests/data/test1235`
Purpose: nested brace expansion ordering (`{%A,%A}{0001,0002}`).  
Symbols/config: expects four requests in deterministic order.  
Deps/integration: URL glob expansion cartesian product.  
Risks/study: ordering regressions can break scripts.

## `sources/base-system/curl/tests/data/test1236`
Purpose: detect glob range-counter overflow (`2^62` bounds).  
Symbols/config: huge numeric ranges, expect `3`.  
Deps/integration: safe arithmetic in glob expansion.  
Risks/study: integer overflow/DoS prevention.

## `sources/base-system/curl/tests/data/test1237`
Purpose: very long URL credentials in basic auth.  
Symbols/config: 1000+ username/password; verify full Authorization.  
Deps/integration: URL credential parsing and base64 buffer sizing.  
Risks/study: truncation/overflow.

## `sources/base-system/curl/tests/data/test1238`
Purpose: TFTP low-speed abort via `-Y`/`-y` thresholds.  
Symbols/config: delayed server writes, killserver cleanup, expect timeout `28`.  
Deps/integration: transfer-speed watchdog and TFTP client loop.  
Risks/study: timing-sensitive; test isolation needed.

## `sources/base-system/curl/tests/data/test1239`
Purpose: `-z` conditional request header + `%{response_code}` write-out behavior.  
Symbols/config: `If-Unmodified-Since` from date string; output shows simulated `304`.  
Deps/integration: time parser, conditional-header generation, write-out response code.  
Risks/study: date parsing locale/timezone issues.

## `sources/base-system/curl/tests/data/test124`
Purpose: FTP PWD failure tolerated if transfer can proceed.  
Symbols/config: `PWD 314`, still attempts EPSV/PASV/RETR.  
Deps/integration: non-fatal PWD handling in FTP state machine.  
Risks/study: interoperability with quirky servers.

## `sources/base-system/curl/tests/data/test1240`
Purpose: regression guard: `[0-1]` glob with trailing path segments.  
Symbols/config: `/0[0-1]/...` expands to `/00/` and `/01/`.  
Deps/integration: glob parser with suffix text.  
Risks/study: parsing bug reintroduction (noted 7.33.0 regression).

## `sources/base-system/curl/tests/data/test1241`
Purpose: disable dotdot normalization with `--path-as-is` even via proxy.  
Symbols/config: raw `../../` remains in request target.  
Deps/integration: path normalization toggle.  
Risks/study: option must reliably bypass sanitizer.

## `sources/base-system/curl/tests/data/test1242`
Purpose: TFTP RRQ without options (`--tftp-no-options`).  
Symbols/config: verify request omits `tsize`/`blksize`.  
Deps/integration: TFTP option-negotiation switch.  
Risks/study: compatibility with minimal TFTP servers.

## `sources/base-system/curl/tests/data/test1243`
Purpose: TFTP WRQ upload without options.  
Symbols/config: `-T file ... --tftp-no-options`; verify upload body + WRQ fields.  
Deps/integration: TFTP upload request formatting.  
Risks/study: optionless mode correctness.

## `sources/base-system/curl/tests/data/test1244`
Purpose: same target URL with different proxy ports; second should fail.  
Symbols/config: `--next` changes proxy port to HTTPS port, expect `56`.  
Deps/integration: per-transfer proxy connection reuse/isolation.  
Risks/study: stale connection/proxy state bleed.

## `sources/base-system/curl/tests/data/test1245`
Purpose: `--proto` denylist overrides `--proto-redir` allowlist.  
Symbols/config: redirect to FTP while `--proto +all,-ftp`; expect `1`.  
Deps/integration: protocol policy precedence.  
Risks/study: security policy bypass prevention.

## `sources/base-system/curl/tests/data/test1246`
Purpose: hostname ending with `#` edge case, prevent authority confusion.  
Symbols/config: proxy absolute URLs with `#@...` fragments.  
Deps/integration: URL parser authority/fragment split.  
Risks/study: spoofing-style parsing ambiguities.

## `sources/base-system/curl/tests/data/test1247`
Purpose: `--fail-early` should stop after first URL fatal parse/protocol error.  
Symbols/config: first URL has unsupported scheme, second valid URL should not run.  
Deps/integration: multi-URL control flow and fail-early semantics.  
Risks/study: unnecessary network attempts after hard failure.

## `sources/base-system/curl/tests/data/test1248`
Purpose: `--noproxy` overrides explicit `--proxy` for matching host.  
Symbols/config: proxy points to dummy host; direct request must succeed.  
Deps/integration: proxy bypass precedence.  
Risks/study: wrong precedence causes false proxy usage.

## `sources/base-system/curl/tests/data/test1249`
Purpose: `NO_PROXY` env bypass with explicit `--proxy`.  
Symbols/config: `NO_PROXY=%HOSTIP`, request should go direct.  
Deps/integration: env-driven proxy bypass.  
Risks/study: env parsing consistency.

## `sources/base-system/curl/tests/data/test125`
Purpose: FTP CWD failure fatality.  
Symbols/config: `CWD 314`, expect error `9` after first path component.  
Deps/integration: directory traversal failure handling.  
Risks/study: stop early on path navigation errors.

## `sources/base-system/curl/tests/data/test1250`
Purpose: `http_proxy` env plus `--noproxy` direct-connect behavior.  
Symbols/config: env proxy set; host in `--noproxy`.  
Deps/integration: CLI bypass over env proxy.  
Risks/study: option precedence.

## `sources/base-system/curl/tests/data/test1251`
Purpose: `http_proxy` + `NO_PROXY` env direct-connect behavior.  
Symbols/config: both env vars, no CLI bypass option.  
Deps/integration: env precedence and matching.  
Risks/study: case-sensitive env handling across platforms.

## `sources/base-system/curl/tests/data/test1252`
Purpose: override `NO_PROXY` by explicit `--noproxy %HOSTIP` in proxy mode, direct connect.  
Symbols/config: env `NO_PROXY=example.com`.  
Deps/integration: combined proxy/no-proxy resolution logic.  
Risks/study: matching target host vs bypass list.

## `sources/base-system/curl/tests/data/test1253`
Purpose: same override setup but target should still go through proxy.  
Symbols/config: target `somewhere.example.com`; `--noproxy %HOSTIP` irrelevant to target.  
Deps/integration: exact host matching in no-proxy list.  
Risks/study: overly broad bypass matching.

## `sources/base-system/curl/tests/data/test1254`
Purpose: `--noproxy ""` should disable bypass and force proxy despite `NO_PROXY`.  
Symbols/config: empty string override.  
Deps/integration: special empty-list semantics.  
Risks/study: ambiguous empty-value interpretation.

## `sources/base-system/curl/tests/data/test1255`
Purpose: `http_proxy` env + `NO_PROXY`, then `--noproxy %HOSTIP` direct for target host.  
Symbols/config: target is `%HOSTIP`.  
Deps/integration: CLI no-proxy override of env no-proxy list.  
Risks/study: precedence matrix correctness.

## `sources/base-system/curl/tests/data/test1256`
Purpose: same env setup; target different host should still proxy.  
Symbols/config: target `somewhere.example.com`, `--noproxy %HOSTIP`.  
Deps/integration: no-proxy matching specificity.  
Risks/study: incorrect wildcarding.

## `sources/base-system/curl/tests/data/test1257`
Purpose: `--noproxy ""` with `http_proxy` should force proxy for env-excluded domain.  
Symbols/config: target `somewhere.example.com`.  
Deps/integration: empty override clearing `NO_PROXY`.  
Risks/study: script compatibility around explicit empty string.

## `sources/base-system/curl/tests/data/test1258`
Purpose: cookie domain `localhost` with replaced `Host: localhost` header.  
Symbols/config: two requests, second should send cookie.  
Deps/integration: cookie host matching uses effective Host header for HTTP layer behavior in tests.  
Risks/study: host-header override interactions.

## `sources/base-system/curl/tests/data/test1259`
Purpose: semicolon in URL password parsing.  
Symbols/config: `user:pass;word@...` -> Authorization must include full password.  
Deps/integration: URL credential tokenizer.  
Risks/study: delimiter confusion in userinfo.

## `sources/base-system/curl/tests/data/test126`
Purpose: FTP RETR with unusual multi-reply server behavior (`RETRWEIRDO`).  
Symbols/config: path traversal + RETR flow.  
Deps/integration: FTP response parser resilience to unexpected sequencing.  
Risks/study: robustness against nonstandard servers.

## `sources/base-system/curl/tests/data/test1260`
Purpose: reject rubbish after port in HTTP URLs.  
Symbols/config: malformed IPv4/IPv6/userinfo forms, expect `3`.  
Deps/integration: strict URL authority parser.  
Risks/study: prevents ambiguous host/port parsing.

## `sources/base-system/curl/tests/data/test1261`
Purpose: `%{redirect_url}` with `--location --max-redirs 0`.  
Symbols/config: relative Location, expect error `47` but still output absolute redirect URL.  
Deps/integration: redirect URL resolution + write-out on redirect-limit failure.  
Risks/study: diagnostics correctness when not following.

## `sources/base-system/curl/tests/data/test1262`
Purpose: FTP `-z` condition denies download when remote file older/newer per condition.  
Symbols/config: MDTM `200304...`, `-z "-1 jan 2001"`; only MDTM command expected.  
Deps/integration: FTP time-conditional transfer gating.  
Risks/study: date comparison correctness.

## `sources/base-system/curl/tests/data/test1263`
Purpose: reject malformed URLs after IPv6 closing bracket.  
Symbols/config: garbage after `]`, double bracket host, bad userinfo host forms.  
Deps/integration: IPv6 authority parser strictness.  
Risks/study: parser security hardening.

## `sources/base-system/curl/tests/data/test1264`
Purpose: reject hostname containing space.  
Symbols/config: malformed URL with embedded space, expect `3`.  
Deps/integration: hostname validation.  
Risks/study: prevent split/command injection style ambiguities.

## `sources/base-system/curl/tests/data/test1265`
Purpose: `NO_PROXY` with IPv6 numeric address.  
Symbols/config: `http_proxy` set, `NO_PROXY=::1`, target `%HOST6IP`.  
Deps/integration: IPv6 no-proxy matching.  
Risks/study: bracketed/unbracketed normalization.

## `sources/base-system/curl/tests/data/test1266`
Purpose: allow single-byte HTTP/0.9 response when `--http0.9` enabled.  
Symbols/config: response body `o`.  
Deps/integration: 0.9 fallback parser minimal payload support.  
Risks/study: tiny-response edge behavior.

## `sources/base-system/curl/tests/data/test1267`
Purpose: treat invalid `HTTP/1` prefix-ish line as acceptable 0.9 payload under `--http0.9`.  
Symbols/config: body `HTTPr`.  
Deps/integration: protocol-line detection threshold.  
Risks/study: loose detection can misclassify malformed HTTP/1 as 0.9.

## `sources/base-system/curl/tests/data/test1268`
Purpose: warning when option argument looks like flag filename (`-q`).  
Symbols/config: `--unix-socket -q`; stderr warning + protocol error expected.  
Deps/integration: CLI argument diagnostics.  
Risks/study: usability safeguard against accidental flag/filename confusion.

## `sources/base-system/curl/tests/data/test1269`
Purpose: overflow/too-large value handling for `--retry-delay`.  
Symbols/config: huge integer, expect cmdline error `2`.  
Deps/integration: numeric option parsing bounds checks.  
Risks/study: integer overflow prevention.

## `sources/base-system/curl/tests/data/test127`
Purpose: `--disable-epsv` forces PASV in FTP.  
Symbols/config: expected no EPSV command.  
Deps/integration: passive mode selection flags.  
Risks/study: option regression affecting legacy servers.

## `sources/base-system/curl/tests/data/test1270`
Purpose: basic `%{redirect_url}` write-out from 302 response.  
Symbols/config: `-w`, `-s`; output normalized with trailing `/`.  
Deps/integration: redirect target canonicalization for write-out.  
Risks/study: subtle normalization differences in URL formatting.

## `sources/base-system/curl/tests/data/test1271`
Purpose: `-w @file` with empty file should produce no write-out text.  
Symbols/config: blank file input.  
Deps/integration: write-out file loader.  
Risks/study: no stray newline/output.

## `sources/base-system/curl/tests/data/test1272`
Purpose: secure gopher (`gophers`) index request.  
Symbols/config: `--insecure`, dedicated gophers server, killserver cleanup.  
Deps/integration: TLS-wrapped gopher transport path.  
Risks/study: niche protocol coverage.

## `sources/base-system/curl/tests/data/test1273`
Purpose: resume with `-C - -f` when file already complete and server returns 416.  
Symbols/config: preexisting output file + 416 response.  
Deps/integration: resume logic with fail-on-http-errors semantics.  
Risks/study: avoid corrupting existing file on unsatisfiable range.

## `sources/base-system/curl/tests/data/test1274`
Purpose: HTTP header line folding normalization (`obs-fold`) into flattened headers.  
Symbols/config: folded lines with spaces/tabs, output header file expected normalized values.  
Deps/integration: HTTP header parser continuation handling.  
Risks/study: security and compatibility around folded headers.

## `sources/base-system/curl/tests/data/test1275`
Purpose: markdown style lint (capital letter after period).  
Symbols/config: Perl `test1275.pl`.  
Deps/integration: docs quality checks.  
Risks/study: documentation consistency.

## `sources/base-system/curl/tests/data/test1276`
Purpose: verify generated option table (`lib/optiontable.pl`) consistency.  
Symbols/config: Perl `test1276.pl`.  
Deps/integration: option metadata/code generation pipeline.  
Risks/study: stale generated tables.

## `sources/base-system/curl/tests/data/test1277`
Purpose: combined `Transfer-Encoding` + `Content-Encoding` decode path (`--tr-encoding --compressed`).  
Symbols/config: TE `gzip, chunked` + CE `deflate`, large encoded body.  
Deps/integration: stacked decoder pipeline order.  
Risks/study: double-decoding/order bugs and decompression integrity.

## `sources/base-system/curl/tests/data/test1278`
Purpose: `--no-remote-name` neutrality when explicit `-o` already used.  
Symbols/config: `--no-progress-meter -o ... --no-remote-name -w`.  
Deps/integration: option interaction with output naming.  
Risks/study: avoid side effects from redundant option.

## `sources/base-system/curl/tests/data/test1279`
Purpose: source-analysis sync `libcurl.def` exports vs `CURL_EXTERN`.  
Symbols/config: runs `test1135.pl`, compares with generated stdout file.  
Deps/integration: Windows export list/ABI control.  
Risks/study: missing or extra exported symbols.

## `sources/base-system/curl/tests/data/test128`
Purpose: FTP upload with `--crlf` newline conversion.  
Symbols/config: `-T ... --crlf`, upload verified with CRLF.  
Deps/integration: upload content filter pipeline.  
Risks/study: line-ending conversion correctness.

## `sources/base-system/curl/tests/data/test1280`
Purpose: simple alpha range glob expansion `[a-d]`.  
Symbols/config: four GETs expected.  
Deps/integration: URL glob range engine.  
Risks/study: deterministic range expansion.

## `sources/base-system/curl/tests/data/test1281`
Purpose: reject non-numeric port token (`:alpha`).  
Symbols/config: expect `3`.  
Deps/integration: URL port parser strictness.  
Risks/study: invalid authority acceptance regression.

## `sources/base-system/curl/tests/data/test1282`
Purpose: FTP authentication response `633` handling.  
Symbols/config: PASS returns 633 with binary bytes, expect `67` (login denied).  
Deps/integration: FTP auth response classification.  
Risks/study: nonstandard response code resilience.

## `sources/base-system/curl/tests/data/test1283`
Purpose: glob ranges where start==stop; ensure one expansion and `#n` output vars map correctly.  
Symbols/config: `[a-a][1-1][b-b:1][2-2:1]` + output filename template.  
Deps/integration: range iterator and placeholder indexing.  
Risks/study: off-by-one in glob variables.

## `sources/base-system/curl/tests/data/test1284`
Purpose: Digest POST should send `Content-Length: 0` on auth probe despite user header.  
Symbols/config: user `-H "Content-Length: 11"` + `--digest -d ...`.  
Deps/integration: auth negotiation request-body suppression.  
Risks/study: protocol correctness and server interoperability.

## `sources/base-system/curl/tests/data/test1285`
Purpose: same as 1284 for PUT upload with large body.  
Symbols/config: user `Content-Length: 85`, `--digest -T file`.  
Deps/integration: PUT auth probe behavior.  
Risks/study: avoid premature body send before auth handshake.

## `sources/base-system/curl/tests/data/test1286`
Purpose: Digest auth nonce-count increments across redirect (`nc=1` then `nc=2`).  
Symbols/config: `--location --digest`, strippart normalizes order/random fields.  
Deps/integration: digest session state across redirected URIs.  
Risks/study: replay/nonce misuse if count not incremented.

## `sources/base-system/curl/tests/data/test1287`
Purpose: CONNECT 2xx headers `Content-Length`/`Transfer-Encoding` must be ignored.  
Symbols/config: verbose logs expected: ignoring CL/TE.  
Deps/integration: HTTP proxy tunnel parser + verbose diagnostics.  
Risks/study: treating tunnel response headers as payload framing would break tunnel.

## `sources/base-system/curl/tests/data/test1288`
Purpose: `--suppress-connect-headers` behavior boundaries.  
Symbols/config: proxytunnel + include/dump-header/write-out; CONNECT headers suppressed in output but counted in stats.  
Deps/integration: output channels vs internal accounting separation.  
Risks/study: leakage or over-suppression across channels.

## `sources/base-system/curl/tests/data/test1289`
Purpose: globbing parser should fail on overflow/bad syntax input.  
Symbols/config: malformed URL with huge range and bad bracket; expect `3`.  
Deps/integration: parser error handling.  
Risks/study: overflow and diagnostics stability.

## `sources/base-system/curl/tests/data/test129`
Purpose: reject unsupported HTTP version `HTTP/1.2`.  
Symbols/config: expect `1`.  
Deps/integration: response status-line version validator.  
Risks/study: avoid accepting unknown major/minor variants.

## `sources/base-system/curl/tests/data/test1290`
Purpose: literal `[]` in URL path should not trigger globbing expansion here.  
Symbols/config: quoted URL contains `/[]/`.  
Deps/integration: glob detector edge case.  
Risks/study: accidental glob parsing of literal characters.

## `sources/base-system/curl/tests/data/test1291`
Purpose: performance/memory check for parsing many config entries (1000 uploads) with fail-early.  
Symbols/config: generated `-K` config, invalid scheme, alloc limit.  
Deps/integration: config parser scalability + early abort behavior.  
Risks/study: quadratic parsing or excess allocations.

## `sources/base-system/curl/tests/data/test1292`
Purpose: blanking internal headers with `-H "Host;" -H "Accept;"`.  
Symbols/config: expect empty `Host:` and `Accept:` lines.  
Deps/integration: header replacement semantics.  
Risks/study: user override of mandatory-ish headers.

## `sources/base-system/curl/tests/data/test1293`
Purpose: multipart formpost across two URLs where first fails; second still sends form.  
Symbols/config: `-F=` minimal form + two URLs.  
Deps/integration: per-URL transfer continuation and MIME setup reuse.  
Risks/study: failed first URL must not corrupt second request state.

## `sources/base-system/curl/tests/data/test1294`
Purpose: debug mode split initial send (`CURL_SMALLREQSEND=128`) for long GET headers/path.  
Symbols/config: large path and huge custom header.  
Deps/integration: send-buffer partial write handling.  
Risks/study: request corruption on fragmented sends.

## `sources/base-system/curl/tests/data/test1295`
Purpose: split initial send for POST with body (`CURL_SMALLREQSEND=100`).  
Symbols/config: long header/path + body + `%{size_upload}`.  
Deps/integration: fragmented send across headers/body boundaries.  
Risks/study: content-length/body integrity under partial sends.

## `sources/base-system/curl/tests/data/test1296`
Purpose: `%0a` in username part should remain encoded in Authorization input.  
Symbols/config: URL user `user%0aname`.  
Deps/integration: userinfo percent-decoding policy for basic auth.  
Risks/study: newline injection handling.

## `sources/base-system/curl/tests/data/test1297`
Purpose: proxytunnel to peer that returns no response body/data.  
Symbols/config: CONNECT succeeds; origin returns nothing; expect `52`.  
Deps/integration: tunnel read/error mapping.  
Risks/study: correct “empty reply” classification.

## `sources/base-system/curl/tests/data/test1298`
Purpose: custom request target for GET via `--request-target`.  
Symbols/config: target `XXX`; URL host still sets Host header.  
Deps/integration: request-line override facility.  
Risks/study: ensure only target changes, not authority.

## `sources/base-system/curl/tests/data/test1299`
Purpose: `OPTIONS *` via `--request-target '*' -X OPTIONS`.  
Symbols/config: verifies literal asterisk target.  
Deps/integration: HTTP method/target override path.  
Risks/study: server-wide options requests support.

## `sources/base-system/curl/tests/data/test13`
Purpose: custom HTTP method request (`-X DELETE`).  
Symbols/config: verify request line `DELETE ...`.  
Deps/integration: method override core behavior.  
Risks/study: no unwanted method rewriting.

## `sources/base-system/curl/tests/data/test130`
Purpose: optional netrc credentials with no user in URL.  
Symbols/config: `--netrc-optional --netrc-file`, picks first host match entry.  
Deps/integration: netrc parser and selection logic.  
Risks/study: correct machine/default precedence.

## `sources/base-system/curl/tests/data/test1300`
Purpose: unit test harness entry for linked-list (`llist`).  
Symbols/config: `unittest` feature gate.  
Deps/integration: internal unit-test runner mapping by test id.  
Risks/study: coverage for core container utility.

## `sources/base-system/curl/tests/data/test1301`
Purpose: libtest for `curl_strequal`.  
Symbols/config: `tool=lib%TESTNUMBER`.  
Deps/integration: case-insensitive compare utility behavior.  
Risks/study: foundational string-compare correctness.

## `sources/base-system/curl/tests/data/test1302`
Purpose: base64 encode/decode unittests.  
Symbols/config: `unittest` feature.  
Deps/integration: auth and protocol helpers relying on base64.  
Risks/study: encoding correctness/security.

## `sources/base-system/curl/tests/data/test1303`
Purpose: `Curl_timeleft_ms` unittests.  
Symbols/config: `unittest` feature.  
Deps/integration: timeout calculation primitives used broadly.  
Risks/study: timeout underflow/overflow and scheduling bugs.

## `sources/base-system/curl/tests/data/test1304`
Purpose: netrc parsing unittests with sample file argument.  
Symbols/config: command points to generated netrc path.  
Deps/integration: parser edge behavior under unit harness.  
Risks/study: auth credential lookup reliability.

## `sources/base-system/curl/tests/data/test1305`
Purpose: internal hash create/destroy tests.  
Symbols/config: `unittest`, command `%TESTNUMBER`.  
Deps/integration: hash table lifecycle correctness.  
Risks/study: memory management regressions.

## `sources/base-system/curl/tests/data/test1306`
Purpose: internal hash create/add/destroy tests (reuses `unit1305`).  
Symbols/config: tool override `unit1305`.  
Deps/integration: hash insertion path.  
Risks/study: collision/insertion handling.

## `sources/base-system/curl/tests/data/test1307`
Purpose: `Curl_fnmatch()` wildcardmatch unittests.  
Symbols/config: `unittest` + `ftp` feature.  
Deps/integration: FTP wildcard and glob-related matching utility.  
Risks/study: pattern parser correctness.

## `sources/base-system/curl/tests/data/test1308`
Purpose: `curl_formadd`/`curl_formget` API tests through libtest tool.  
Symbols/config: feature `form-api`; temp file argument.  
Deps/integration: legacy form API behavior compatibility.  
Risks/study: backward compatibility for deprecated-but-used APIs.

## `sources/base-system/curl/tests/data/test1309`
Purpose: splay tree unit test with extensive deterministic stdout transcript.  
Symbols/config: verifies insert/remove/rebalance and threshold removals.  
Deps/integration: timer/event scheduling data structure behavior.  
Risks/study: structure invariants; brittle expected-output coupling.

## `sources/base-system/curl/tests/data/test131`
Purpose: optional netrc with explicit URL username and no password.  
Symbols/config: URL `user2@...`, netrc provides password.  
Deps/integration: credential merge rules (URL user + netrc pass).  
Risks/study: correct fallback for partial credentials.

## `sources/base-system/curl/tests/data/test1310`
Purpose: `-J -O --show-headers` writes headers+body into filename from `Content-Disposition`.  
Symbols/config: output file `name%TESTNUMBER` contains full response.  
Deps/integration: remote-name selection with include/show-headers mode.  
Risks/study: output composition with headers.

## `sources/base-system/curl/tests/data/test1311`
Purpose: `-J -O` parse unquoted `filename=` among extra CD params.  
Symbols/config: `Content-Disposition: filename=name...; charset=...`.  
Deps/integration: Content-Disposition parser robustness.  
Risks/study: parameter parsing precedence.

## `sources/base-system/curl/tests/data/test1312`
Purpose: `-J -O` filename containing semicolon inside quoted value.  
Symbols/config: filename `"name...;weird"`.  
Deps/integration: quoted-parameter parsing without splitting on internal `;`.  
Risks/study: parser correctness under quoted delimiters.

## `sources/base-system/curl/tests/data/test1313`
Purpose: uneven quotes in Content-Disposition filename should degrade safely.  
Symbols/config: `filename='name...` (broken quote).  
Deps/integration: fallback naming from malformed header.  
Risks/study: avoid parser crash and path injection.

## `sources/base-system/curl/tests/data/test1314`
Purpose: follow `Location: //host/path` (scheme-relative) via proxy.  
Symbols/config: `-L -x`; host switches from firstplace to somewhere.  
Deps/integration: redirect resolver for scheme-relative URLs.  
Risks/study: correct host/scheme inheritance.

## `sources/base-system/curl/tests/data/test1315`
Purpose: multipart form with one field and multiple files (`multipart/mixed`) including explicit type.  
Symbols/config: `-F 'file=@a,b;type=...,c'`.  
Deps/integration: legacy RFC1867 multi-file form encoding.  
Risks/study: multipart nesting correctness.

## `sources/base-system/curl/tests/data/test1316`
Purpose: FTP LIST tunneled through HTTP CONNECT proxy.  
Symbols/config: `-p -x`, `connectport` override to FTP port.  
Deps/integration: generic CONNECT tunneling for non-HTTP protocols.  
Risks/study: protocol layering correctness.

## `sources/base-system/curl/tests/data/test1317`
Purpose: `--resolve` host:port mapping.  
Symbols/config: `--resolve example.com:port:ip`.  
Deps/integration: DNS override table and Host header behavior.  
Risks/study: map key includes port; routing correctness.

## `sources/base-system/curl/tests/data/test1318`
Purpose: `--resolve` hostname case-insensitive matching across differently cased URLs.  
Symbols/config: resolve entry mixed-case host, second URL lower-case same host.  
Deps/integration: host normalization in resolve lookup.  
Risks/study: case-sensitive mismatch regression.

## `sources/base-system/curl/tests/data/test1319`
Purpose: POP3 RETR tunneled via HTTP CONNECT proxy.  
Symbols/config: `-p -x`, user/pass auth, proxy CONNECT verification.  
Deps/integration: POP3 protocol over CONNECT transport abstraction.  
Risks/study: non-HTTP tunneled protocol stability.

## `sources/base-system/curl/tests/data/test132`
Purpose: optional netrc should be ignored when URL user+password supplied.  
Symbols/config: URL `mary:mark@...`, netrc has different creds.  
Deps/integration: credential priority ordering.  
Risks/study: prevent unintended credential override.

## `sources/base-system/curl/tests/data/test1320`
Purpose: SMTP send tunneled through HTTP proxy.  
Symbols/config: stdin message upload, CONNECT verification.  
Deps/integration: SMTP state machine over CONNECT socket.  
Risks/study: cross-protocol proxy tunnel support.

## `sources/base-system/curl/tests/data/test1321`
Purpose: IMAP FETCH through HTTP CONNECT proxy.  
Symbols/config: mailbox select + fetch command sequence.  
Deps/integration: IMAP over proxytunnel transport.  
Risks/study: command pipelining/state over tunnel.

## `sources/base-system/curl/tests/data/test1322`
Purpose: `--resolve` with trailing-dot hostname.  
Symbols/config: `example.com.` mapping and URL.  
Deps/integration: canonical host matching with trailing dot preserved for Host header.  
Risks/study: DNS canonicalization edge cases.

## `sources/base-system/curl/tests/data/test1323`
Purpose: unit test hook for `curlx_tvdiff`.  
Symbols/config: `unittest` gated.  
Deps/integration: time-difference helper used in timeout logic.  
Risks/study: signed arithmetic/time delta correctness.

## `sources/base-system/curl/tests/data/test1324`
Purpose: `--resolve` with IPv6 backend target and named host.  
Symbols/config: feature `IPv6`, server `http-ipv6`.  
Deps/integration: resolve table storing IPv6 addresses.  
Risks/study: address-family selection correctness.

## `sources/base-system/curl/tests/data/test1325`
Purpose: HTTP 308 redirect preserves POST method/body on `-L`.  
Symbols/config: first 308, second 200; both requests are POST with same body.  
Deps/integration: redirect method policy for 308.  
Risks/study: accidental method rewriting.

## `sources/base-system/curl/tests/data/test1326`
Purpose: TELNET upload to HTTP server via stdin (`--upload-file -`).  
Symbols/config: sends raw HTTP/1.0 request text.  
Deps/integration: telnet protocol path used as generic TCP send/recv.  
Risks/study: raw upload path behavior.

## `sources/base-system/curl/tests/data/test1327`
Purpose: TELNET upload from file (`-T`) with stdout redirected off.  
Symbols/config: input file contains HTTP request text.  
Deps/integration: file-upload path for telnet scheme.  
Risks/study: no dependence on interactive stdin/stdout.

## `sources/base-system/curl/tests/data/test1328`
Purpose: globbed range with `-f` should continue to next URL after 404 and save successful one.  
Symbols/config: `[n0000-n0001]` with output template `#1`.  
Deps/integration: fail-on-HTTP-error interaction with glob loops.  
Risks/study: partial success behavior in multi-transfer operations.

## `sources/base-system/curl/tests/data/test1329`
Purpose: proxy hostname beginning with `/` should fail resolve.  
Symbols/config: `-x "/server"`, expect `5`.  
Deps/integration: proxy URL/host validation.  
Risks/study: malformed proxy strings.

## `sources/base-system/curl/tests/data/test133`
Purpose: mandatory netrc (`-n`) should override URL password.  
Symbols/config: URL `mary:mark`, netrc has `mary/drfrank`.  
Deps/integration: strict netrc mode precedence.  
Risks/study: credential selection security/expectations.

## `sources/base-system/curl/tests/data/test1330`
Purpose: TrackMemory unittest verifies allocation logging format.  
Symbols/config: memdump strip normalization expected malloc/free lines.  
Deps/integration: test memory instrumentation hooks.  
Risks/study: missing mem hooks could hide leaks in test runs.

## `sources/base-system/curl/tests/data/test1331`
Purpose: proxy auth negotiation with 407 that also sets cookie; cookie reused on retry.  
Symbols/config: `--proxy-anyauth -U ... -x ... -c ...`.  
Deps/integration: proxy auth + cookie engine interaction in proxy context.  
Risks/study: proxy cookies must attach to proxy request scope correctly.

## `sources/base-system/curl/tests/data/test1332`
Purpose: 303 redirect behavior with `--post303` (keep POST).  
Symbols/config: POST then redirected POST.  
Deps/integration: redirect method policy override flag.  
Risks/study: compatibility with non-default semantics.

## `sources/base-system/curl/tests/data/test1333`
Purpose: zero-length POST with explicit `Transfer-Encoding: chunked`.  
Symbols/config: `-d "" --header "Transfer-Encoding: chunked"`, expects chunk terminator `0`.  
Deps/integration: request body framing decision logic.  
Risks/study: TE/CL conflicts and empty-body framing correctness.

## `sources/base-system/curl/tests/data/test1334`
Purpose: `-O` (no CD) with `-D file` output split.  
Symbols/config: body to `%TESTNUMBER`, headers to `heads%TESTNUMBER`, stdout empty.  
Deps/integration: output routing between body/header/stdout channels.  
Risks/study: descriptor routing regressions.

## `sources/base-system/curl/tests/data/test1335`
Purpose: same as 1334 but `-D -` (stdout).  
Symbols/config: headers in stdout file; body saved to `%TESTNUMBER`.  
Deps/integration: stdout header dump behavior.  
Risks/study: interleaving/duplication issues.

## `sources/base-system/curl/tests/data/test1336`
Purpose: with CD present but without `-J`, `-O` should ignore CD for filename.  
Symbols/config: expects body saved as URL basename `%TESTNUMBER`; CD only in dumped headers.  
Deps/integration: remote-name precedence rules.  
Risks/study: accidental CD filename adoption without `-J`.

## `sources/base-system/curl/tests/data/test1337`
Purpose: same as 1336 with `-D -`.  
Symbols/config: headers to stdout, file remains `%TESTNUMBER`, `name%TESTNUMBER` must not exist.  
Deps/integration: `-O`+CD+stdout behavior.  
Risks/study: unintended file creation from CD.

## `sources/base-system/curl/tests/data/test1338`
Purpose: `-O -J` without CD + `-D file`.  
Symbols/config: fallback filename `%TESTNUMBER`; headers to file.  
Deps/integration: `-J` no-op fallback path.  
Risks/study: ensure `-J` doesn’t break default naming.

## `sources/base-system/curl/tests/data/test1339`
Purpose: same as 1338 with `-D -`.  
Symbols/config: headers to stdout; body to `%TESTNUMBER`.  
Deps/integration: fallback naming plus stdout dump.  
Risks/study: channel separation consistency.

## `sources/base-system/curl/tests/data/test134`
Purpose: netrc optional + `-u` should override netrc and URL creds.  
Symbols/config: `-u romulus:rhemus` + URL/user + netrc present.  
Deps/integration: credential precedence matrix (`-u` > netrc > URL).  
Risks/study: predictable auth source order.

## `sources/base-system/curl/tests/data/test1340`
Purpose: `-O -J` with CD + `filename_effective` write-out.  
Symbols/config: saved file `name%TESTNUMBER`; write-out prints full output path.  
Deps/integration: filename resolution and write-out variable plumbing.  
Risks/study: path reporting correctness.

## `sources/base-system/curl/tests/data/test1341`
Purpose: same as 1340 but with `-D -` (stdout includes headers + filename_effective line).  
Symbols/config: combined output stream validation.  
Deps/integration: write-out ordering with dumped headers.  
Risks/study: output composition stability.

## `sources/base-system/curl/tests/data/test1342`
Purpose: `-i -O` without CD + `-D file`: body file includes headers (`-i`) while headers also dumped (`-D`).  
Symbols/config: `%TESTNUMBER` file contains full response incl headers.  
Deps/integration: include-header in body output + separate header dump duplication.  
Risks/study: expected duplicate headers across channels.

## `sources/base-system/curl/tests/data/test1343`
Purpose: same as 1342 with `-D -`.  
Symbols/config: stdout gets dumped headers; saved file still includes headers via `-i`.  
Deps/integration: dual-header-output behavior.  
Risks/study: avoid missing/extra header blocks.

## `sources/base-system/curl/tests/data/test1344`
Purpose: `-i -O` with CD present but without `-J`; CD should not rename output.  
Symbols/config: saved file `%TESTNUMBER` includes headers+body; `name%TESTNUMBER` absent.  
Deps/integration: CD ignored unless `-J`.  
Risks/study: naming policy regression.

## `sources/base-system/curl/tests/data/test1345`
Purpose: same as 1344 with `-D -`.  
Symbols/config: stdout contains dumped headers; no `name%TESTNUMBER` file.  
Deps/integration: output routing with `-i` + `-D -`.  
Risks/study: consistent non-use of CD filename.

## `sources/base-system/curl/tests/data/test1346`
Purpose: `-i -O` without CD and without `-D`.  
Symbols/config: saved file `%TESTNUMBER` should contain headers+body; stdout empty.  
Deps/integration: include-header default file output path.  
Risks/study: final baseline for `-i`/`-O` interaction.

---

### Cross-cut study notes for this work item
- Main coverage clusters: URL parsing hardening, proxy/no_proxy precedence, FTP state-machine edge cases, auth handshakes (Basic/Digest/NTLM), multipart escaping, and legacy protocol support (MQTT/Gopher/TFTP/Telnet).  
- Many tests are regression sentinels for subtle parser/state bugs; preserving exact wire-level command order is critical.  
- `source analysis` tests (`1165`, `1167`, `1173`, `1175`, `1177`, `1222`, `1275`, `1276`, `1279`) enforce repo-wide consistency between code/docs/build metadata; failures here often indicate process drift rather than runtime protocol bugs.

