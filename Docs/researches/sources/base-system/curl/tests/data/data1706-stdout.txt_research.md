# Research: sources/base-system/curl/tests/data/data1706-stdout.txt

Source group: `group-001379-db5512ad05f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/curl/tests/data/.gitignore`
- Purpose: ignore local override file for test disables. Symbols/config: `DISABLED.local`. Dependencies/integration: git hygiene for `tests/data`. Risks: accidental commit of machine-local skips if file renamed. Study note: pair with `DISABLED` for deterministic CI.

## `sources/base-system/curl/tests/data/DISABLED`
- Purpose: central skiplist for flaky/unsupported tests in `runtests.pl`. Symbols/config: numeric IDs plus conditional blocks (`%if win32`, `WinIDN`, `!Unicode`, `libidn2`). Dependencies/integration: test harness preprocessor/feature detection. Risks: stale skips hide regressions; platform branches can drift. Study note: comments document historical failure causes.

## `sources/base-system/curl/tests/data/Makefile.am`
- Purpose: enumerates distributed test assets and testcase files. Symbols/config: huge `TESTCASES` list, `EXTRA_DIST`, no-op `all/install/test` targets. Dependencies/integration: autotools packaging and test discovery consistency. Risks: manual list maintenance (duplicates like `test1190`, missing IDs) can desync. Study note: authoritative manifest for file presence, not behavior.

## `sources/base-system/curl/tests/data/data-xml1`
- Purpose: realistic XML payload fixture (freshmeat-style project listing). Symbols/config: `%CR` placeholders and rich nested fields. Dependencies/integration: used by transfer/content decoding tests. Risks: legacy external references/encoding assumptions (`ISO-8859-1`). Study note: good corpus for chunked+compressed decode validation.

## `sources/base-system/curl/tests/data/data1400.c`
- Purpose: generated libcurl sample for simple HTTP GET. Symbols/config: `CURLOPT_URL`, `USERAGENT`, `MAXREDIRS`, keepalive, verbose. Dependencies/integration: compile-time example artifact under tests/data distribution. Risks: no `curl_easy_init` NULL check. Study note: baseline for code-generator output shape.

## `sources/base-system/curl/tests/data/data1401.c`
- Purpose: generated sample with auth, headers, cookie, protocol allowlist. Symbols/config: `curl_slist`, `CURLOPT_HTTPAUTH`, `CURLOPT_PROTOCOLS_STR`. Dependencies/integration: exercises generated handling of list options and cleanup. Risks: same missing init checks; relies on proper slist lifetime. Study note: covers header list emit in generator.

## `sources/base-system/curl/tests/data/data1402.c`
- Purpose: generated POST sample with explicit body size. Symbols/config: `CURLOPT_POSTFIELDS`, `CURLOPT_POSTFIELDSIZE_LARGE`. Dependencies/integration: validates generator for fixed-size payloads. Risks: hardcoded size must match literal bytes. Study note: contrasts with stdin/chunked cases elsewhere.

## `sources/base-system/curl/tests/data/data1403.c`
- Purpose: generated GET with query in URL literal. Symbols/config: escaped `\?` in C string. Dependencies/integration: URL escaping behavior in generator output. Risks: readability/confusion around escape necessity. Study note: useful for URI literal emission tests.

## `sources/base-system/curl/tests/data/data1404.c`
- Purpose: generated multipart MIME tree sample with nested subparts and custom headers. Symbols/config: `curl_mime_*`, nested `mime1/mime2`, header transfer ownership via `curl_mime_headers(...,1)`. Dependencies/integration: validates complex form generation path. Risks: nuanced ownership/lifecycle; double-free avoided by nulling pointers. Study note: key reference for MIME API sequencing.

## `sources/base-system/curl/tests/data/data1405.c`
- Purpose: generated FTP quote/prequote/postquote command sample. Symbols/config: `CURLOPT_QUOTE`, `PREQUOTE`, `POSTQUOTE`, `FTP_SKIP_PASV_IP`. Dependencies/integration: FTP command injection behavior tests. Risks: command semantics server-dependent (`*FAIL`). Study note: maps CLI quote options to libcurl API.

## `sources/base-system/curl/tests/data/data1406.c`
- Purpose: generated SMTP upload sample with sender/recipients. Symbols/config: `CURLOPT_MAIL_FROM`, `MAIL_RCPT`, `UPLOAD`, infile size. Dependencies/integration: mail protocol example coverage. Risks: requires callback pointers in real use (not generated). Study note: recipient list lifetime pattern mirrors HTTP header lists.

## `sources/base-system/curl/tests/data/data1407.c`
- Purpose: generated POP3 listing sample. Symbols/config: `CURLOPT_DIRLISTONLY`, `USERPWD`. Dependencies/integration: POP3 protocol path smoke coverage. Risks: fixed credentials; no runtime checks. Study note: minimal non-HTTP generated sample.

## `sources/base-system/curl/tests/data/data1420.c`
- Purpose: generated IMAP fetch sample using `MAILINDEX` URI parameter. Symbols/config: IMAP URL, `USERPWD`, user-agent. Dependencies/integration: IMAP URL parser/command generation coverage. Risks: mailbox/index semantics server-specific. Study note: demonstrates protocol-specific URL grammar in generated code.

## `sources/base-system/curl/tests/data/data1461.txt`
- Purpose: expected compact `curl --help` output fixture. Symbols/config: `%SP` placeholders for wrapped lines/categories. Dependencies/integration: help text regression tests. Risks: output format churn causes brittle failures. Study note: sentinel for option list and category taxonomy.

## `sources/base-system/curl/tests/data/data1463.txt`
- Purpose: expected category help (`file:`) snippet fixture. Symbols/config: selected option lines and spacing. Dependencies/integration: command help renderer tests. Risks: formatting-sensitive. Study note: validates grouping and short/long option pairing.

## `sources/base-system/curl/tests/data/data1465.c`
- Purpose: generated POST sample with binary/escaped bytes in literal payload. Symbols/config: octal/hex escapes, explicit `POSTFIELDSIZE_LARGE`. Dependencies/integration: verifies generator escaping and byte-accurate sizing. Risks: easy size mismatch if edited. Study note: good reference for non-text body handling.

## `sources/base-system/curl/tests/data/data1481.c`
- Purpose: generated proxy+TLS version constraints sample. Symbols/config: `CURLOPT_SSLVERSION` min/max bitwise combo, `CURLOPT_PROXY_SSLVERSION`. Dependencies/integration: TLS option serialization in generator. Risks: backend support variance for version flags. Study note: explicit proxy TLS policy example.

## `sources/base-system/curl/tests/data/data1705-1.md`
- Purpose: source markdown fragment for DESCRIPTION man section. Symbols/config: protocol list text. Dependencies/integration: consumed by manpage generator tests. Risks: protocol list must track build/document updates. Study note: canonical prose source, not rendered output.

## `sources/base-system/curl/tests/data/data1705-2.md`
- Purpose: option markdown+frontmatter fixture for `--fakeitreal`/verbose path. Symbols/config: YAML keys (`Short`, `Long`, `Mutexed`, `Multi`, examples) and body including quote block. Dependencies/integration: parser/rendering to man/plain text. Risks: malformed metadata breaks generation. Study note: intentionally rich formatting edge cases.

## `sources/base-system/curl/tests/data/data1705-3.md`
- Purpose: markdown fixture for `--proto` option docs. Symbols/config: frontmatter (`Arg`, `Multi: single`) and headings for modifiers `+ - =`. Dependencies/integration: option doc rendering and semantics text tests. Risks: metadata/body mismatch. Study note: checks multi-instance interpretation text.

## `sources/base-system/curl/tests/data/data1705-4.md`
- Purpose: markdown section fixture for proxy protocol prefixes. Symbols/config: heading hierarchy and prefix bullets (`http://`, `socks5h://`). Dependencies/integration: section rendering into final manuals. Risks: wording drift with actual supported schemes. Study note: explicit mapping from URI scheme to proxy mode.

## `sources/base-system/curl/tests/data/data1705-stdout.1`
- Purpose: expected generated nroff manpage output from `1705-*` inputs. Symbols/config: roff macros, escaped glyphs, rendered examples/mutex notes. Dependencies/integration: golden output for manpage generator. Risks: tiny formatting changes cause diffs. Study note: validates metadata-to-nroff transformation end-to-end.

## `sources/base-system/curl/tests/data/data1706-1.md`
- Purpose: same DESCRIPTION source as 1705 variant for alternate output mode tests. Symbols/config: protocol listing markdown. Dependencies/integration: plain-text generator pipeline. Risks: duplicated source can diverge. Study note: paired with `data1706-stdout.txt`.

## `sources/base-system/curl/tests/data/data1706-2.md`
- Purpose: option markdown fixture for plain-text help rendering. Symbols/config: same frontmatter minus extra trailing sample text from 1705 variant. Dependencies/integration: checks stable text wrapping/output mode differences. Risks: metadata parser fragility. Study note: compare against `1705` for format-specific behavior.

## `sources/base-system/curl/tests/data/data1706-3.md`
- Purpose: `--proto` markdown source for plain-text output tests. Symbols/config: modifier sections and examples. Dependencies/integration: text formatter correctness. Risks: section marker `##` blank heading edge case may stress parser. Study note: verifies warning/last-value notes rendering.

## `sources/base-system/curl/tests/data/data1706-4.md`
- Purpose: proxy-prefix markdown section for plain-text output pipeline. Symbols/config: scheme headings and descriptions. Dependencies/integration: merged into generated plain manual excerpt. Risks: duplicated docs maintenance. Study note: confirms scheme table translation.

## `sources/base-system/curl/tests/data/data1706-stdout.txt`
- Purpose: expected plain-text generated manual from `1706-*` inputs. Symbols/config: indentation/wrapping, option prose, examples. Dependencies/integration: golden for non-nroff generator path. Risks: whitespace-sensitive failures. Study note: useful to understand post-render normalization rules.

## `sources/base-system/curl/tests/data/data320.html`
- Purpose: static HTML/TLS session page fixture (SRP-related). Symbols/config: `%CR` placeholders, protocol/cipher table. Dependencies/integration: used by tests expecting specific body/header content. Risks: references legacy TLS/SRP assumptions. Study note: likely tied to disabled SRP-related test IDs.

## `sources/base-system/curl/tests/data/test1`
- Purpose: baseline HTTP GET testcase. Symbols/config: XML sections `<reply>/<client>/<verify>`, allocation limits. Dependencies/integration: core harness format and protocol transcript matching. Risks: brittle header expectations. Study note: canonical minimal testcase template.

## `sources/base-system/curl/tests/data/test10`
- Purpose: HTTP PUT file upload behavior test. Symbols/config: inline `<file>`, expected request body/length. Dependencies/integration: verifies `-T` serialization. Risks: newline/length coupling can break on edits. Study note: base PUT fixture reused conceptually by many later tests.

## `sources/base-system/curl/tests/data/test100`
- Purpose: FTP directory listing via passive mode. Symbols/config: expected command sequence includes `EPSV`, `TYPE A`, `LIST`. Dependencies/integration: FTP control-channel parser/command planner. Risks: server dialect differences hidden by harness emulation. Study note: PASV/EPSV baseline.

## `sources/base-system/curl/tests/data/test1000`
- Purpose: FTP list with `-I/--head` (nobody semantics). Symbols/config: no data transfer expected, protocol ends after CWD. Dependencies/integration: ensures head mode suppresses LIST/RETR. Risks: behavior may vary with FTP server features. Study note: verifies FTP HEAD mapping.

## `sources/base-system/curl/tests/data/test1001`
- Purpose: proxy + digest + resume + custom method edge case. Symbols/config: 100/401 handshake, `-C 2`, `-X GET`, content-range verification. Dependencies/integration: auth retry state machine through proxy. Risks: digest response hashes brittle to auth implementation changes. Study note: high-value complex interaction test.

## `sources/base-system/curl/tests/data/test1002`
- Purpose: multi-URL variant of 1001, repeated resumed digest uploads. Symbols/config: two URLs in one command, per-URL digest URIs/hashes. Dependencies/integration: per-transfer state reset correctness. Risks: cross-transfer auth leakage regressions. Study note: validates iteration isolation.

## `sources/base-system/curl/tests/data/test1003`
- Purpose: FTP parser robustness to one extremely long response line. Symbols/config: `%repeat` to ~17KB CWD reply. Dependencies/integration: control reply buffering logic. Risks: boundary overrun/hang regressions. Study note: stress case for line-length handling.

## `sources/base-system/curl/tests/data/test1004`
- Purpose: HTTP GET with explicit empty proxy string. Symbols/config: `--proxy ""` and direct-origin request verification. Dependencies/integration: proxy option override semantics. Risks: environment proxy interactions. Study note: confirms empty value disables proxy.

## `sources/base-system/curl/tests/data/test1005`
- Purpose: FTP parser stress with many multiline responses. Symbols/config: `%repeat[226 x 250-...]` then final `250`. Dependencies/integration: multiline reply accumulator. Risks: memory/perf and parser termination bugs. Study note: complements single-line oversized cases.

## `sources/base-system/curl/tests/data/test1006`
- Purpose: FTP multiline response boundary condition (historical hang). Symbols/config: carefully sized first line + repeats. Dependencies/integration: off-by-one handling in reply buffer. Risks: timing/parser deadlock. Study note: explicit regression guard.

## `sources/base-system/curl/tests/data/test1007`
- Purpose: TFTP write failure mapping (`Access Violation`). Symbols/config: `-T`, expected error code `69`, pseudo-protocol dump. Dependencies/integration: TFTP opcode/error translation and stderr text. Risks: timeout noise stripped via regex. Study note: validates user-facing error mapping.

## `sources/base-system/curl/tests/data/test1008`
- Purpose: CONNECT tunnel with NTLM proxy auth and chunked 407 payload. Symbols/config: two CONNECT requests with NTLM type1/type3 tokens, ignored chunked body. Dependencies/integration: proxy auth handshake/parser robustness. Risks: auth token expectations are implementation-sensitive. Study note: large-body discard under auth challenge.

## `sources/base-system/curl/tests/data/test1009`
- Purpose: TFTP RRQ with local port range binding. Symbols/config: `--local-port 44444-45444`. Dependencies/integration: socket bind policy before transfer. Risks: port availability on host. Study note: verifies option plumbing to UDP source port selection.

## `sources/base-system/curl/tests/data/test101`
- Purpose: FTP active mode listing with explicit client IP. Symbols/config: `-P %CLIENTIP`; strip regex allows PORT/EPRT variants. Dependencies/integration: active mode negotiation. Risks: network-stack differences masked by strip. Study note: captures acceptable command variance policy.

## `sources/base-system/curl/tests/data/test1010`
- Purpose: FTP listing with `--ftp-method nocwd` across two URLs. Symbols/config: absolute `LIST /path` and repeated transfer. Dependencies/integration: path handling strategy switch. Risks: connection reuse differences. Study note: confirms nocwd suppresses chained CWD.

## `sources/base-system/curl/tests/data/test1011`
- Purpose: POST + 301 redirect default method switch behavior. Symbols/config: `-L -d`, verify POST then GET. Dependencies/integration: redirect policy defaults. Risks: concatenated protocol block sensitive to newline formatting. Study note: baseline for `--post301` contrast.

## `sources/base-system/curl/tests/data/test1012`
- Purpose: POST + 301 with `--post301` preserving POST on redirect. Symbols/config: `nonewline="yes"` protocol concatenation. Dependencies/integration: redirect method retention logic. Risks: body replay correctness. Study note: pairwise regression with test1011.

## `sources/base-system/curl/tests/data/test1013`
- Purpose: consistency check `curl --version` vs `curl-config --protocols`. Symbols/config: Perl `postcheck`. Dependencies/integration: toolchain metadata synchronization. Risks: build packaging/path assumptions. Study note: catches config drift in distributed binaries.

## `sources/base-system/curl/tests/data/test1014`
- Purpose: consistency check `curl --version` vs `curl-config --features`. Symbols/config: reuses script from 1013. Dependencies/integration: feature flag export correctness. Risks: script output redirection dependencies. Study note: metadata parity test.

## `sources/base-system/curl/tests/data/test1015`
- Purpose: `--data-urlencode` encoding semantics across literals and file inputs. Symbols/config: multiple forms (`name`, `name=value`, `@file`). Dependencies/integration: URL-encoding and payload assembly. Risks: expected length/content highly sensitive to encoding rules. Study note: strong coverage for mixed data-urlencode modes.

## `sources/base-system/curl/tests/data/test1016`
- Purpose: FILE protocol byte range `1-4`. Symbols/config: feature gate `file`, stdout exact check. Dependencies/integration: local file range slicing. Risks: path templating `%FILE_PWD`. Study note: start-offset range baseline.

## `sources/base-system/curl/tests/data/test1017`
- Purpose: FILE range `0-3` behavior. Symbols/config: expected `1234`. Dependencies/integration: inclusive range handling. Risks: off-by-one bugs detectable. Study note: lower-bound coverage.

## `sources/base-system/curl/tests/data/test1018`
- Purpose: FILE single-byte range `4-4`. Symbols/config: expected `5`. Dependencies/integration: degenerate range path. Risks: parser normalization issues. Study note: single-index correctness check.

## `sources/base-system/curl/tests/data/test1019`
- Purpose: FILE open-ended range `7-`. Symbols/config: multiline expected tail. Dependencies/integration: suffix extraction from offset. Risks: newline handling across fixture content. Study note: open upper bound behavior.

## `sources/base-system/curl/tests/data/test102`
- Purpose: FTP RETR with EPSV failure fallback to PASV. Symbols/config: server replies `EPSV 500`. Dependencies/integration: fallback logic. Risks: command ordering regressions. Study note: key dual-mode interoperability check.

## `sources/base-system/curl/tests/data/test1020`
- Purpose: FILE suffix range `-9`. Symbols/config: expected last bytes only. Dependencies/integration: negative range semantics. Risks: interpretation mismatch with RFC behavior. Study note: complements open-start tests.

## `sources/base-system/curl/tests/data/test1021`
- Purpose: proxy tunnel with `--proxy-anyauth` and connection-close during NTLM negotiation. Symbols/config: initial `407 ... close`, subsequent NTLM challenge. Dependencies/integration: auth scheme discovery + reconnect flow. Risks: state-machine complexity. Study note: anyauth fallback robustness.

## `sources/base-system/curl/tests/data/test1022`
- Purpose: `curl --version` vs `curl-config --version` parity. Symbols/config: Perl postcheck. Dependencies/integration: release metadata consistency. Risks: wrapper script path assumptions. Study note: version string synchronization.

## `sources/base-system/curl/tests/data/test1023`
- Purpose: `curl --version` vs `curl-config --vernum` parity. Symbols/config: dedicated Perl script. Dependencies/integration: numeric version mapping correctness. Risks: format changes in outputs. Study note: binary compatibility metadata guard.

## `sources/base-system/curl/tests/data/test1024`
- Purpose: redirect+cookie path scoping behavior. Symbols/config: two `Set-Cookie` with distinct paths; `-L -c`. Dependencies/integration: cookie engine across redirects. Risks: subtle path-match semantics. Study note: verifies only matching cookie sent on third request.

## `sources/base-system/curl/tests/data/test1025`
- Purpose: redirect with both forced cookie (`-b`) and server cookies. Symbols/config: cookie header accumulation order. Dependencies/integration: merge of user-provided and jar-managed cookies. Risks: ordering/duplication differences. Study note: command-line cookie persistence across redirects.

## `sources/base-system/curl/tests/data/test1026`
- Purpose: smoke test for `--manual` output completeness. Symbols/config: Perl postcheck scans sentinel lines. Dependencies/integration: manual build/embedding path. Risks: false positives from minimal sentinel strategy. Study note: pragmatic large-output validation.

## `sources/base-system/curl/tests/data/test1027`
- Purpose: smoke test for `--help` output and exit code. Symbols/config: postcheck for usage/version lines. Dependencies/integration: CLI help renderer health. Risks: brittle regex if text changes. Study note: low-cost regression detector.

## `sources/base-system/curl/tests/data/test1028`
- Purpose: cross-protocol redirect from HTTP to FTP with `-L`. Symbols/config: mixed server set `http` + `ftp`, expected combined transcript. Dependencies/integration: redirect URL scheme transition. Risks: security policy regressions around protocol redirects. Study note: validates allowed follow to FTP.

## `sources/base-system/curl/tests/data/test1029`
- Purpose: `%{redirect_url}` write-out variable without following redirect. Symbols/config: `-w '%{redirect_url} %{url} %{exitcode} %{errormsg}'`. Dependencies/integration: write-out variables for redirect metadata. Risks: URL resolution formatting drift. Study note: distinguishes source URL vs resolved redirect URL.

## `sources/base-system/curl/tests/data/test103`
- Purpose: FTP active mode RETR with nested CWD path and `-P -`. Symbols/config: strip PORT/EPRT variability; expected CWD chain. Dependencies/integration: active mode auto-address behavior. Risks: stack-specific active-mode commands. Study note: path traversal plus active data channel.

## `sources/base-system/curl/tests/data/test1030`
- Purpose: `--anyauth` selection should pick Digest for PUT. Symbols/config: multiple `WWW-Authenticate` headers including bogus scheme. Dependencies/integration: auth preference logic. Risks: hash/token generation sensitive to algorithm changes. Study note: validates scheme ranking.

## `sources/base-system/curl/tests/data/test1031`
- Purpose: redirect where `Location` is query-only relative target. Symbols/config: `Location: ?...` expected URL merge. Dependencies/integration: URL join logic for query replacement. Risks: RFC edge-case parsing. Study note: useful for URI resolver behavior.

## `sources/base-system/curl/tests/data/test1032`
- Purpose: HEAD request with range header. Symbols/config: `--range` + `--head`, expect `Range: bytes=1-3`. Dependencies/integration: method/header composition. Risks: accidental body expectations. Study note: confirms range header allowed on HEAD.

## `sources/base-system/curl/tests/data/test1033`
- Purpose: unexpected HTTP 1xx (102) then final 200 should not hang. Symbols/config: comment notes pre-7.19.0 hang. Dependencies/integration: interim response loop handling. Risks: parser state deadlocks. Study note: historical regression guard.

## `sources/base-system/curl/tests/data/test1034`
- Purpose: malformed UTF-8 IDN over proxy should fail. Symbols/config: config-from-stdin (`-K -`), `LC_ALL=C.UTF-8`, expected code `3`. Dependencies/integration: IDN conversion error path. Risks: locale/libidn variability. Study note: validates fail-fast on invalid host encoding.

## `sources/base-system/curl/tests/data/test1035`
- Purpose: too-long IDN hostname failure path. Symbols/config: UTF-8 chars in host, proxy enabled, error `3`. Dependencies/integration: IDN length validation. Risks: backend-specific limit behavior. Study note: complements malformed-sequence test1034.

## `sources/base-system/curl/tests/data/test1036`
- Purpose: FTP resume download with local file already containing prefix. Symbols/config: `-C -`, expected `REST 20`, output file append check. Dependencies/integration: resume offset from local size. Risks: size synchronization assumptions. Study note: verifies correct REST calculation.

## `sources/base-system/curl/tests/data/test1037`
- Purpose: resume from empty local file should not use REST. Symbols/config: `-C -` with empty output file, expected direct RETR. Dependencies/integration: resume conditional path. Risks: zero-length handling. Study note: negative control for test1036.

## `sources/base-system/curl/tests/data/test1038`
- Purpose: FTP upload resume with remote size >0 should APPE tail. Symbols/config: server `<size>17`, expected `APPE`, upload tail content check. Dependencies/integration: resume-upload offset logic. Risks: server size trust. Study note: append semantics validation.

## `sources/base-system/curl/tests/data/test1039`
- Purpose: upload resume when remote size 0 should use STOR full upload. Symbols/config: `<size>0`, expected `STOR`. Dependencies/integration: decision boundary between STOR/APPE. Risks: misclassification causes corruption. Study note: companion to test1038.

## `sources/base-system/curl/tests/data/test104`
- Purpose: FTP `--head` metadata retrieval. Symbols/config: expected `MDTM`, `SIZE`, `REST 0` without RETR. Dependencies/integration: FTP HEAD emulation behavior. Risks: server command support differences. Study note: confirms no body transfer for size-only query.

## `sources/base-system/curl/tests/data/test1040`
- Purpose: HTTP resume from fully downloaded file, server returns 416. Symbols/config: preexisting output file, request `Range: bytes=100-`. Dependencies/integration: resume logic and 416 handling. Risks: existing file retention behavior. Study note: ensures no destructive rewrite on 416.

## `sources/base-system/curl/tests/data/test1041`
- Purpose: PUT with `-C -` when remote size unknown should send full file. Symbols/config: expected `Content-Range: bytes 0-99/100`. Dependencies/integration: upload resume fallback semantics. Risks: surprising full resend if user expects skip. Study note: documented behavior encoded in test comment.

## `sources/base-system/curl/tests/data/test1042`
- Purpose: resume beyond EOF where server ignores range (200) should fail. Symbols/config: expected error `33`. Dependencies/integration: safety check against appending wrong full content. Risks: server noncompliance handling. Study note: protects against silent corruption.

## `sources/base-system/curl/tests/data/test1043`
- Purpose: successful HTTP resume with 206 partial response append. Symbols/config: local file prefix, `Content-Range` 40-99/100. Dependencies/integration: range request/append correctness. Risks: header parsing of content-range. Study note: positive counterpart to 1040/1042.

## `sources/base-system/curl/tests/data/test1044`
- Purpose: FTP HEAD largefile metadata (10-digit size). Symbols/config: `Largefile` feature gate, expected headers output. Dependencies/integration: 64-bit size handling and date conversion. Risks: overflow on 32-bit builds. Study note: large file support guard.

## `sources/base-system/curl/tests/data/test1045`
- Purpose: HTTP GET bound to numeric interface address. Symbols/config: `--interface %CLIENTIP`. Dependencies/integration: local bind path for TCP client sockets. Risks: environment address mismatch. Study note: basic interface option correctness.

## `sources/base-system/curl/tests/data/test1046`
- Purpose: IPv6 HTTP GET with interface bind. Symbols/config: `-g` URL, `%CLIENT6IP-NB`, feature `IPv6`. Dependencies/integration: IPv6 bind/connect path. Risks: platform IPv6 stack variability. Study note: IPv6 parity with test1045.

## `sources/base-system/curl/tests/data/test1047`
- Purpose: FTP PASV listing with interface bind (IPv4). Symbols/config: `--interface %CLIENTIP`. Dependencies/integration: data/control channel binding behavior. Risks: passive channel source address assumptions. Study note: protocol-specific interface behavior.

## `sources/base-system/curl/tests/data/test1048`
- Purpose: FTP-IPv6 PASV listing with interface bind. Symbols/config: `ftp-ipv6`, `--interface %CLIENT6IP-NB`. Dependencies/integration: IPv6 FTP stack path. Risks: network namespace/env constraints. Study note: IPv6 FTP coverage.

## `sources/base-system/curl/tests/data/test1049`
- Purpose: TFTP RRQ with interface bind. Symbols/config: pseudo-protocol verification of RRQ packet fields. Dependencies/integration: UDP socket bind with interface option. Risks: timeout variations stripped. Study note: extends interface tests to UDP protocols.

## `sources/base-system/curl/tests/data/test105`
- Purpose: FTP download with credentials in URL and ASCII mode. Symbols/config: `--use-ascii`, expected `TYPE A`. Dependencies/integration: URL auth parsing and transfer type override. Risks: credential leakage risk in URLs (outside test). Study note: verifies URL user/pass precedence.

## `sources/base-system/curl/tests/data/test1050`
- Purpose: FTP IPv6 active mode with explicit address (`-P`). Symbols/config: `EPRT |2|::1|...` stripped partially. Dependencies/integration: IPv6 active data channel negotiation. Risks: dynamic port variability handled via regex transform. Study note: active mode IPv6 guard.

## `sources/base-system/curl/tests/data/test1051`
- Purpose: HTTP PUT + redirect follow with body replay. Symbols/config: 301 then 100/200; comment explains server reads full body first. Dependencies/integration: upload rewind/resend on redirect. Risks: non-rewindable streams would fail in real-world. Study note: critical for redirected upload semantics.

## `sources/base-system/curl/tests/data/test1052`
- Purpose: HTTP/1.0 PUT redirect replay behavior. Symbols/config: `-0 -L -T`, two full PUTs expected. Dependencies/integration: redirect handling under HTTP/1.0. Risks: protocol downgrade interactions. Study note: parallels 1051 across HTTP versions.

## `sources/base-system/curl/tests/data/test1053`
- Purpose: multipart form upload replay across 307 redirect. Symbols/config: `-F` fields/file, boundary stripped in verify. Dependencies/integration: MIME rewind + redirect method preservation. Risks: boundary randomness addressed with strip. Study note: strong RFC307 behavior check.

## `sources/base-system/curl/tests/data/test1054`
- Purpose: POST-from-file with 301 and `--post301` retain POST. Symbols/config: `-d @file`, two POST bodies expected. Dependencies/integration: redirect method override for 301. Risks: payload replay needs buffering. Study note: file-backed body replay coverage.

## `sources/base-system/curl/tests/data/test1055`
- Purpose: HTTP PUT redirected to FTP STOR. Symbols/config: 307 Location to `ftp://...`, verifies HTTP then FTP command/upload. Dependencies/integration: cross-scheme redirect with upload continuation. Risks: security/policy implications of protocol switch. Study note: complex multi-protocol redirect path.

## `sources/base-system/curl/tests/data/test1056`
- Purpose: redirect from IPv4 URL to IPv6 literal with scope id in Location. Symbols/config: excludes Windows/Cygwin, expects scope ignored for `::1`. Dependencies/integration: URI parser and IPv6 host normalization. Risks: platform-specific scope handling. Study note: targeted interoperability edge case.

## `sources/base-system/curl/tests/data/test1057`
- Purpose: FTP suffix range retrieval (`-r -12`). Symbols/config: computes `REST 52` from size 64. Dependencies/integration: FTP range-to-REST translation. Risks: arithmetic off-by-one errors. Study note: FTP equivalent of HTTP suffix ranges.

## `sources/base-system/curl/tests/data/test1058`
- Purpose: HTTP suffix range request generation. Symbols/config: expected `Range: bytes=-101`. Dependencies/integration: request header formation only. Risks: none beyond parser changes. Study note: complements server-side range handling tests.

## `sources/base-system/curl/tests/data/test1059`
- Purpose: proxytunnel CONNECT failure for FTP target over HTTP proxy. Symbols/config: proxy returns 501, expected error `7`. Dependencies/integration: CONNECT error propagation. Risks: misleading generic connect errors. Study note: unsupported tunnel target behavior.

## `sources/base-system/curl/tests/data/test106`
- Purpose: FTP URL with encoded spaces and `;type=A` semantics. Symbols/config: path decoding `%20`, `TYPE A` expected despite slash quirks. Dependencies/integration: FTP URL parser and type parameter precedence. Risks: path normalization corner cases. Study note: URL grammar stress case.

## `sources/base-system/curl/tests/data/test1060`
- Purpose: Digest proxy-auth over CONNECT with very large headers/body in 407 response. Symbols/config: huge `X-tra-long-header`, `Content-Length: 35701`. Dependencies/integration: header/body discard before retrying auth. Risks: buffer handling and memory pressure. Study note: robustness against oversized proxy responses.

## `sources/base-system/curl/tests/data/test1061`
- Purpose: same as 1060 but chunked 407 body. Symbols/config: `Transfer-Encoding: chunked` with large chunk payload. Dependencies/integration: chunk decoder in proxy-auth path. Risks: partial-read/leftover bytes corrupt next response. Study note: chunked discard correctness.

## `sources/base-system/curl/tests/data/test1062`
- Purpose: FTP multiline response exact buffer-boundary test. Symbols/config: crafted CWD responses include boundary-filling line. Dependencies/integration: FTP response parser boundaries. Risks: off-by-one can hang/crash. Study note: precision regression test.

## `sources/base-system/curl/tests/data/test1063`
- Purpose: invalid large file range on `file://` should fail with Largefile support. Symbols/config: `-r 4294967303-`, expected error `36`. Dependencies/integration: 64-bit range parsing. Risks: truncation to 32-bit would falsely pass. Study note: detects integer width bugs.

## `sources/base-system/curl/tests/data/test1064`
- Purpose: two explicit PUT operations in one invocation. Symbols/config: repeated `-T file URL` pairs, `Expect:` removed. Dependencies/integration: per-URL method assignment and body reuse. Risks: transfer-state carryover. Study note: sequential upload semantics.

## `sources/base-system/curl/tests/data/test1065`
- Purpose: one `-T` then second URL without `-T` should become GET. Symbols/config: mixed PUT then GET expected. Dependencies/integration: option scoping across URL list. Risks: surprising behavior if users expect upload for all URLs. Study note: documents command-line state machine.

## `sources/base-system/curl/tests/data/test1066`
- Purpose: `--dump-header -` behavior across two URLs. Symbols/config: stdout interleaves headers/body; duplicate status lines in expected output. Dependencies/integration: header dumping pipeline. Risks: formatting fragile. Study note: multi-transfer header-output composition.

## `sources/base-system/curl/tests/data/test1067`
- Purpose: auto referer update across redirects. Symbols/config: `--referer "firstone.html;auto"`, write-out `%{referer}` to stderr. Dependencies/integration: referer state update on follow. Risks: privacy-sensitive header propagation behavior. Study note: distinguishes initial custom referer vs auto-updated one.

## `sources/base-system/curl/tests/data/test1068`
- Purpose: PUT from stdin should use chunked transfer with Expect. Symbols/config: `-T -` and explicit chunk framing in verify. Dependencies/integration: streaming upload path. Risks: server compatibility with chunked + Expect. Study note: key streaming upload baseline.

## `sources/base-system/curl/tests/data/test1069`
- Purpose: HTTP/1.0 PUT from stdin without content length must fail. Symbols/config: `-0 -T -`, error `25`. Dependencies/integration: protocol constraints on unknown-sized upload. Risks: none; intended failure. Study note: complements 1068’s HTTP/1.1 chunked success.

## `sources/base-system/curl/tests/data/test107`
- Purpose: FTP passive upload from file. Symbols/config: expected `STOR` and upload body check. Dependencies/integration: core FTP upload path. Risks: minimal; baseline transfer test. Study note: canonical FTP upload fixture.

## `sources/base-system/curl/tests/data/test1070`
- Purpose: POST where server closes early before body fully sent. Symbols/config: `Expect: 100-continue`, large input, server `skip`. Dependencies/integration: partial-send handling and early response consumption. Risks: timing sensitivity. Study note: ensures client handles premature close gracefully.

## `sources/base-system/curl/tests/data/test1071`
- Purpose: auth challenge reveals HTTP/1.0 server; retry should downgrade protocol. Symbols/config: first request HTTP/1.1, second authenticated request HTTP/1.0. Dependencies/integration: protocol version adaptation with auth retry. Risks: wrong-version resend. Study note: nuanced retry-state behavior.

## `sources/base-system/curl/tests/data/test1072`
- Purpose: chunked stdin PUT + auth to HTTP/1.0 must fail (no chunked). Symbols/config: error `25` after initial chunked request. Dependencies/integration: downgrade feasibility check. Risks: accidental fallback that corrupts semantics. Study note: impossible-request safeguard.

## `sources/base-system/curl/tests/data/test1073`
- Purpose: redirect-triggered HTTP/1.0 downgrade with chunked stdin PUT should fail. Symbols/config: `-L -T -`, error `25`. Dependencies/integration: redirect + streaming upload constraints. Risks: hangs/retries with non-rewindable stream. Study note: redirect equivalent of 1072.

## `sources/base-system/curl/tests/data/test1074`
- Purpose: connection reuse then downgrade to HTTP/1.0 on second request. Symbols/config: delayed second response, expected first GET HTTP/1.1 then HTTP/1.0. Dependencies/integration: per-connection protocol learning. Risks: timing-dependent reuse decisions. Study note: regression for mixed-version server behavior.

## `sources/base-system/curl/tests/data/test1075`
- Purpose: `--anyauth` should pick Basic when Digest unavailable/unsupported. Symbols/config: auth headers include bogus schemes; second PUT uses Basic auth header. Dependencies/integration: auth selection fallback. Risks: server keeps 401 so success judged by request form only. Study note: selection logic test, not transfer success.

## `sources/base-system/curl/tests/data/test1076`
- Purpose: POST + 302 with `--post302` retains POST on redirect. Symbols/config: two POST requests/bodies expected. Dependencies/integration: method retention for 302 override option. Risks: body replay support required. Study note: pairs with default POST->GET behavior tests.

## `sources/base-system/curl/tests/data/test1077`
- Purpose: FTP over HTTP proxy with protocol downgrade to HTTP/1.0 on second request. Symbols/config: proxied `GET ftp://...` first 1.1 then 1.0. Dependencies/integration: proxy protocol-version adaptation. Risks: persistent-connection assumptions with proxy. Study note: multi-protocol proxy path.

## `sources/base-system/curl/tests/data/test1078`
- Purpose: `--proxy1.0` CONNECT tunnel and subsequent request downgrade behavior across repeated URL. Symbols/config: proxy transcript separate from origin protocol transcript. Dependencies/integration: proxy protocol versioning + tunnel reuse. Risks: mixed 1.1/1.0 transitions are subtle. Study note: verifies proxy-side and origin-side version choices independently.

## `sources/base-system/curl/tests/data/test1079`
- Purpose: digest retry then empty response from server should return error 52. Symbols/config: second response intentionally blank. Dependencies/integration: auth retry plus empty-reply error mapping. Risks: flaky if server simulation differs. Study note: validates CURLE_GOT_NOTHING path after auth.

## `sources/base-system/curl/tests/data/test108`
- Purpose: FTP active mode upload with nested CWD path. Symbols/config: `-P -`, expected CWD chain then STOR. Dependencies/integration: active upload command order. Risks: PORT/EPRT variability handled by strip patterns. Study note: active-mode upload baseline.

## `sources/base-system/curl/tests/data/test1080`
- Purpose: `%{redirect_url}` write-out with two independent URLs. Symbols/config: two outputs each with redirect target. Dependencies/integration: per-transfer write-out scoping. Risks: state carryover could print stale value. Study note: multi-transfer variable reset check.

## `sources/base-system/curl/tests/data/test1081`
- Purpose: write-out redirect_url where second URL has no redirect. Symbols/config: first prints URL, second prints empty line. Dependencies/integration: per-transfer null handling. Risks: stale redirect_url leak. Study note: negative case for 1080.

## `sources/base-system/curl/tests/data/test1082`
- Purpose: `--interface 127.0.0.1` with explicit IPv4 request. Symbols/config: precheck ensures `%CLIENTIP` default. Dependencies/integration: environment-dependent guard. Risks: skipped/failing on non-default test networking. Study note: deterministic precheck pattern example.

## `sources/base-system/curl/tests/data/test1083`
- Purpose: IPv6 interface by hostname (`ip6-localhost`). Symbols/config: precheck resolves hostname and `%CLIENT6IP` expectation. Dependencies/integration: name-to-interface resolution path. Risks: resolver/platform alias differences. Study note: interface option supports names, not only numeric IP.

## `sources/base-system/curl/tests/data/test1084`
- Purpose: invalid interface hostname should fail. Symbols/config: expected error `45`. Dependencies/integration: interface resolution error handling. Risks: DNS behavior could vary but target intentionally nonexistent. Study note: negative validation for interface binding.

## `sources/base-system/curl/tests/data/test1085`
- Purpose: IPv6 variant of invalid interface failure. Symbols/config: feature `IPv6`, precheck `RESOLVE --ipv6 ::1`, error `45`. Dependencies/integration: IPv6 stack availability plus interface error path. Risks: environment prerequisites. Study note: parity coverage across stacks.

## `sources/base-system/curl/tests/data/test1086`
- Purpose: FTP transfer timeout under intentionally slowed data channel. Symbols/config: `SLOWDOWNDATA`, `-m 5`, expected error `28`. Dependencies/integration: timeout enforcement during data phase. Risks: marked flaky/timing-dependent. Study note: killserver directive indicates cleanup sensitivity.

## `sources/base-system/curl/tests/data/test1087`
- Purpose: proxy + `--anyauth` with redirect to new host should not forward origin creds by default. Symbols/config: first host gets Basic after 401, redirected host no Authorization. Dependencies/integration: auth scope across redirects/proxy mode. Risks: credential leakage regressions. Study note: security-critical behavior.

## `sources/base-system/curl/tests/data/test1088`
- Purpose: same as 1087 but `--location-trusted` should forward creds to redirected host. Symbols/config: redirected request includes Authorization. Dependencies/integration: trusted redirect auth propagation. Risks: intentional credential forwarding must remain opt-in. Study note: contrasts directly with 1087.

## `sources/base-system/curl/tests/data/test1089`
- Purpose: write-out metrics with redirect (`num_connects`, `num_redirects`, etc.). Symbols/config: `-L -w` and expected metric values. Dependencies/integration: statistics counters and effective URL tracking. Risks: connection reuse changes can alter counters. Study note: operational telemetry regression test.

## `sources/base-system/curl/tests/data/test109`
- Purpose: FTP upload append mode. Symbols/config: `--append` -> expected `APPE`. Dependencies/integration: FTP command selection for append uploads. Risks: server append semantics may vary outside harness. Study note: simple APPE correctness check.

## `sources/base-system/curl/tests/data/test1090`
- Purpose: write-out metrics with redirected chunked final response. Symbols/config: chunked body decoded to size 15. Dependencies/integration: chunk decoder + stats accounting. Risks: decoded vs encoded byte counts confusion. Study note: validates `size_download` reflects decoded body bytes received.

## `sources/base-system/curl/tests/data/test1091`
- Purpose: FTP URL `;type=i` should force binary despite `--use-ascii`. Symbols/config: encoded absolute path `%2f...`. Dependencies/integration: URL type parameter precedence. Risks: parser precedence regressions. Study note: confirms URL-specified type overrides global ascii toggle.

## `sources/base-system/curl/tests/data/test1092`
- Purpose: FTP over HTTP proxy preserving `;type=i` in proxied URL. Symbols/config: expected HTTP GET with full FTP URL including type suffix. Dependencies/integration: proxy request URL formation. Risks: encoding normalization changes. Study note: cross-layer URL fidelity test.

## `sources/base-system/curl/tests/data/test1093`
- Purpose: TFTP mode parameter handling with `mode=octet`. Symbols/config: URL `;mode=octet`, pseudo-protocol verify mode field. Dependencies/integration: TFTP URL parser mapping to RRQ options. Risks: mode default collisions with `--use-ascii`. Study note: explicit mode precedence.

## `sources/base-system/curl/tests/data/test1094`
- Purpose: TFTP netascii retrieval mode. Symbols/config: `mode=netascii`, datacheck of text payload. Dependencies/integration: TFTP transfer mode semantics. Risks: newline conversion behavior differences. Study note: complement to octet mode test1093.

## `sources/base-system/curl/tests/data/test1095`
- Purpose: digest auth parsing when realm contains escaped quotes. Symbols/config: `realm="test \"this\" realm!!"` and expected Authorization echo. Dependencies/integration: quoted-string parsing/serialization in digest headers. Risks: escaping bugs can break auth. Study note: valuable parser edge case.

## `sources/base-system/curl/tests/data/test1096`
- Purpose: two FTP downloads over reused control connection with RETR failures. Symbols/config: `RETR 550`, `SIZE 500`, final error `78`. Dependencies/integration: failure recovery and connection reuse. Risks: wrong early abort could skip second attempt. Study note: multi-transfer error handling on persistent control socket.

## `sources/base-system/curl/tests/data/test1097`
- Purpose: CONNECT with `--proxy-ntlm` when proxy does not challenge. Symbols/config: NTLM type1 still sent, tunnel established, POST proceeds. Dependencies/integration: preemptive proxy auth behavior. Risks: unnecessary credential emission. Study note: verifies behavior under permissive proxy responses.

## `sources/base-system/curl/tests/data/test1098`
- Purpose: FTP over HTTP proxy twice to confirm persistent proxy connection. Symbols/config: two identical proxied `GET ftp://...` requests. Dependencies/integration: proxy reuse/pipelined transfer loop. Risks: host header port formatting assumptions. Study note: checks `CURLOPT_PROXY` behavior indirectly through CLI.

## `sources/base-system/curl/tests/data/test1099`
- Purpose: TFTP multi-URL where first file missing then second succeeds. Symbols/config: protocol shows two RRQs, stdout contains only second data. Dependencies/integration: continued processing after per-URL failure. Risks: error aggregation semantics can vary. Study note: resilience in URL list execution.

## `sources/base-system/curl/tests/data/test11`
- Purpose: simple HTTP redirect following baseline (`-L`). Symbols/config: 301 then 200 expected sequence. Dependencies/integration: core followlocation behavior. Risks: relative URL resolution regressions. Study note: foundational redirect testcase.

## `sources/base-system/curl/tests/data/test110`
- Purpose: FTP resume download with explicit offset (`-C 20`). Symbols/config: expected `REST 20`. Dependencies/integration: manual resume offset handling. Risks: server size mismatch not validated here. Study note: explicit-offset counterpart to auto-resume tests.

## `sources/base-system/curl/tests/data/test1100`
- Purpose: NTLM-authenticated POST that then follows 302 redirect. Symbols/config: two-phase NTLM POST (empty then real body), then redirected GET. Dependencies/integration: auth handshake plus redirect chain. Risks: body resend and method transitions are complex. Study note: deep state-machine coverage.

## `sources/base-system/curl/tests/data/test1101`
- Purpose: `NO_PROXY` bypass with URL userinfo auth. Symbols/config: env `no_proxy`, `http_proxy`, expected direct request with Basic header. Dependencies/integration: proxy bypass matching + auth parsing. Risks: case/format differences in env handling. Study note: operational env-variable precedence test.

## `sources/base-system/curl/tests/data/test1102`
- Purpose: FTP OS/400 detection and NAMEFMT command path. Symbols/config: `SYST` returns OS/400, expects `SITE NAMEFMT 1`. Dependencies/integration: server-type heuristics. Risks: false positives could send unsupported SITE commands. Study note: platform-specific FTP behavior.

## `sources/base-system/curl/tests/data/test1103`
- Purpose: non-OS/400 FTP should skip NAMEFMT logic. Symbols/config: `SYST unknown-OS`, expected no `SITE`. Dependencies/integration: negative control for OS/400 path detection. Risks: heuristic regressions. Study note: pair with 1102.

## `sources/base-system/curl/tests/data/test1104`
- Purpose: cookie expiration handling at Unix epoch boundary through proxy+redirect. Symbols/config: two cookies (expired and future), only future sent later. Dependencies/integration: cookie parser/time logic and proxy path. Risks: time zone/date parse edge cases. Study note: expiry correctness guard.

## `sources/base-system/curl/tests/data/test1105`
- Purpose: cookie parser robustness with odd domains/paths/tab chars and jar output. Symbols/config: multiple `Set-Cookie` variants, expected Netscape jar lines. Dependencies/integration: cookie normalization and persistence. Risks: strict parser changes alter acceptance/rejection. Study note: excellent edge-case cookie corpus.

## `sources/base-system/curl/tests/data/test1106`
- Purpose: `ftp_proxy` env use even with explicit FTP URL port. Symbols/config: env `ftp_proxy=http://...`, expected proxied HTTP GET form. Dependencies/integration: proxy environment resolution. Risks: precedence with other proxy vars. Study note: confirms FTP URL host:port retained in proxied request target.

## `sources/base-system/curl/tests/data/test1107`
- Purpose: FTP PRET support success path. Symbols/config: `--ftp-pret`, expect `PRET RETR ...` before EPSV. Dependencies/integration: servers requiring PRET before passive commands. Risks: command order critical. Study note: specialized FTP extension support.

## `sources/base-system/curl/tests/data/test1108`
- Purpose: FTP PRET unsupported should fail with specific code. Symbols/config: `PRET 550`, expected error `84`. Dependencies/integration: extension-negotiation failure handling. Risks: fallback behavior changes could alter expectations. Study note: negative PRET path.

## `sources/base-system/curl/tests/data/test1109`
- Purpose: URL fragment (`#...`) must not be sent in HTTP request path. Symbols/config: command includes fragment. Dependencies/integration: URL parser strip-fragment logic. Risks: leakage of fragment to server. Study note: security/privacy relevant URI semantics.

## `sources/base-system/curl/tests/data/test111`
- Purpose: FTP resume offset beyond remote size should fail. Symbols/config: `-C 2000`, expected error `36`, no RETR. Dependencies/integration: sanity check after SIZE. Risks: incorrect fallback to full transfer. Study note: protects against invalid resume behavior.

## `sources/base-system/curl/tests/data/test1110`
- Purpose: fragment after query must be stripped from request. Symbols/config: URL `...?q=...#fragment`, verify query retained only. Dependencies/integration: URL parsing precedence query vs fragment. Risks: malformed path if parser naïve. Study note: fragment stripping with query context.

## `sources/base-system/curl/tests/data/test1111`
- Purpose: malformed double-`#` fragment still must not alter request path/query. Symbols/config: illegal URI form with two fragments. Dependencies/integration: tolerant parsing behavior. Risks: parser crash or path contamination. Study note: robustness against non-RFC input.

## `sources/base-system/curl/tests/data/test1112`
- Purpose: FTPS analog of timeout-under-slow-data (test1086). Symbols/config: `--ftp-ssl-control`, expected commands include `PBSZ`/`PROT C`, error `28`. Dependencies/integration: timeout handling in encrypted-control FTP. Risks: timing-dependent/flaky. Study note: protocol parity regression check.

## `sources/base-system/curl/tests/data/test1113`
- Purpose: libcurl wildcard FTP download twice with changed `fnmatch` callback behavior. Symbols/config: tool `lib574`, expects repeated LIST/RETR sequence without extra login/SIZE. Dependencies/integration: wildcard parser + callback state across multiple performs. Risks: marked flaky; platform fnmatch differences. Study note: stresses ftplistparser and callback lifecycle.

## `sources/base-system/curl/tests/data/test1114`
- Purpose: wildcard FTP correctness and skip behavior with DOS listing format. Symbols/config: tool `lib576`, detailed stdout metadata and selective content skipping marker. Dependencies/integration: LIST parser classification and callback controls. Risks: parser differences across locale/date formatting. Study note: rich fixture for wildcard parser validation.

## `sources/base-system/curl/tests/data/test1115`
- Purpose: unexpected 1xx code (104) handling before 200 response. Symbols/config: interim response block then final status. Dependencies/integration: HTTP response state machine for unknown informational codes. Risks: hangs/mis-parse of subsequent headers. Study note: modern analog to earlier 102 case.

## `sources/base-system/curl/tests/data/test1116`
- Purpose: chunked response with trailers but no `Trailer:` header announcement. Symbols/config: trailer capture via `-D`, delayed writes. Dependencies/integration: chunk decoder and trailer forwarding into dumped headers. Risks: trailer loss or premature connection close handling. Study note: validates permissive trailer processing.

## `sources/base-system/curl/tests/data/test1117`
- Purpose: invalid-range 416 on first URL followed by second URL success path. Symbols/config: delayed packets, same `-r` applied to both URLs. Dependencies/integration: per-URL continuation after error responses. Risks: abort-on-first-error behavior regressions. Study note: multi-URL resilience with range errors.

## `sources/base-system/curl/tests/data/test1118`
- Purpose: URL without explicit path but query containing `@`. Symbols/config: request should be `GET /?email=...`. Dependencies/integration: URL normalization default path insertion. Risks: parser confusion with userinfo delimiter. Study note: disambiguates `@` in query vs authority userinfo.

## `sources/base-system/curl/tests/data/test1119`
- Purpose: source-analysis check that `symbols-in-versions` matches headers. Symbols/config: Perl script invocation, expected `OK`. Dependencies/integration: API export/version metadata consistency. Risks: header/version drift in release process. Study note: ABI documentation integrity test.

## `sources/base-system/curl/tests/data/test112`
- Purpose: FTP upload resume from fixed offset (`-C 41`) using APPE tail upload. Symbols/config: expected upload suffix only. Dependencies/integration: offset slicing for upload file data. Risks: byte-offset miscalculation. Study note: explicit resume-upload offset test.

## `sources/base-system/curl/tests/data/test1120`
- Purpose: FTP server `421 Timeout!` should map to operation timeout error. Symbols/config: forced `CWD` 421; expected error `28`. Dependencies/integration: FTP control error mapping. Risks: ambiguous mapping between timeout and server-side close. Study note: error normalization test.

## `sources/base-system/curl/tests/data/test1121`
- Purpose: multiple user-provided `Host:` headers; curl should send first one. Symbols/config: three `-H "Host:..."`, verify `Host: host1`. Dependencies/integration: custom header deduplication/replacement logic. Risks: host-header injection semantics changes. Study note: deterministic Host precedence behavior.

## `sources/base-system/curl/tests/data/test1122`
- Purpose: transfer-encoded gzip decoding with `--tr-encoding`. Symbols/config: `Transfer-Encoding: gzip`, TE request headers expected. Dependencies/integration: TE negotiation and gzip decoder pipeline. Risks: ignores Content-Length intentionally; decoder correctness critical. Study note: TE (not Content-Encoding) path coverage.

## `sources/base-system/curl/tests/data/test1123`
- Purpose: `Transfer-Encoding: deflate, chunked` decode chain with included XML payload. Symbols/config: huge hex blob, datacheck includes `%includetext data-xml1`. Dependencies/integration: stacked transfer decoding (chunked + deflate). Risks: decoder ordering bugs. Study note: heavyweight end-to-end decode test.

## `sources/base-system/curl/tests/data/test1124`
- Purpose: gzip + chunked TE decoding using compact fixture. Symbols/config: `Transfer-Encoding: gzip, chunked`, chunk with gzip bytes. Dependencies/integration: multi-TE decode support with modernized date/server text. Risks: parser strictness around TE token order. Study note: streamlined variant of older TE tests.

## `sources/base-system/curl/tests/data/test1125`
- Purpose: `--tr-encoding` with custom `Connection:` header should append `, TE`. Symbols/config: send `-H "Connection: close"`; expect `Connection: close, TE`. Dependencies/integration: header merge rules. Risks: duplicate/conflicting connection tokens. Study note: verifies additive behavior rather than replacement.

## `sources/base-system/curl/tests/data/test1126`
- Purpose: If-Modified-Since request where document is newer (should transfer body). Symbols/config: `-z` parsed date -> `If-Modified-Since` header. Dependencies/integration: date parsing and conditional request header formatting. Risks: locale/date parser variance. Study note: positive transfer case.

## `sources/base-system/curl/tests/data/test1127`
- Purpose: If-Modified-Since with older document; verifies header still sent and response processing. Symbols/config: old `Last-Modified`, datacheck omits body. Dependencies/integration: conditional GET semantics handling by client. Risks: expected behavior tied to server fixture choices. Study note: contrasts with 1126/1128.

## `sources/base-system/curl/tests/data/test1128`
- Purpose: two URLs with `-z`; first old doc body suppressed in expected stdout, second newer doc shown. Symbols/config: mixed `nocheck`/checked replies. Dependencies/integration: per-transfer conditional handling. Risks: output expectations subtle due to server behavior. Study note: multi-URL conditional retrieval coverage.

## `sources/base-system/curl/tests/data/test1129`
- Purpose: large POST + Expect 100 where server returns 404 immediately; ensure body not sent. Symbols/config: big file, `--expect100-timeout 99`, `skip` servercmd. Dependencies/integration: Expect/continue wait logic and early final response handling. Risks: memory usage (allocation limit included). Study note: key optimization/safety behavior.

## `sources/base-system/curl/tests/data/test113`
- Purpose: FTP login failure on USER command. Symbols/config: `REPLY USER 314`, expected error `67`. Dependencies/integration: auth failure code mapping. Risks: server-specific numeric codes normalized by client. Study note: minimal negative auth path.

## `sources/base-system/curl/tests/data/test1130`
- Purpose: forced `Expect: 100-continue` on small POST with immediate 404; repeated URLs. Symbols/config: explicit header, long expect timeout, no payload send in protocol. Dependencies/integration: continue-wait logic independent of body size. Risks: timing-dependent but deterministic via `skip`. Study note: explicit-header variant of 1129.

## `sources/base-system/curl/tests/data/test1131`
- Purpose: PUT counterpart to test1130 for Expect handling with 400 responses. Symbols/config: two PUT URLs, explicit Expect, no body sent. Dependencies/integration: upload path + expect timeout behavior. Risks: method-specific differences in continue handling. Study note: extends Expect logic coverage to PUT.

## `sources/base-system/curl/tests/data/test1132`
- Purpose: MQTT protocol validation on malformed CONNACK remaining length. Symbols/config: `remlen-CONNACK 3`, binary trace verification, expected error `8`. Dependencies/integration: MQTT packet parser strictness. Risks: random client-id bytes stripped by regex. Study note: protocol-level robustness test outside HTTP/FTP core.

## `sources/base-system/curl/tests/data/test1133`
- Purpose: multipart formpost parsing with tricky quoting/comma/semicolon in filenames/types. Symbols/config: multiple `-F` variants including mixed multipart/mixed generation and JSON field. Dependencies/integration: MIME/form parser and serializer correctness. Risks: extremely syntax-sensitive; boundary stripped for stability. Study note: high-value grammar edge-case test.

## `sources/base-system/curl/tests/data/test1134`
- Purpose: connection reuse with different credentials across `--next`. Symbols/config: two URLs with different `-u`; expected disconnect marker. Dependencies/integration: auth scope and connection reuse security decisions. Risks: credential cross-contamination if reuse mishandled. Study note: important auth isolation test.

## `sources/base-system/curl/tests/data/test1135`
- Purpose: source-analysis check preserving `CURL_EXTERN` symbol order for ABI tooling (VMS/OS400). Symbols/config: Perl script prints expected exported symbol sequence. Dependencies/integration: public API binary compatibility process. Risks: reorder breaks consumers unless SONAME bump. Study note: explicit compatibility contract encoded as test.

## `sources/base-system/curl/tests/data/test1136`
- Purpose: cookie domain validation against Public Suffix List via proxy. Symbols/config: `PSL` feature, expected jar includes only allowed domains. Dependencies/integration: PSL library + cookie engine. Risks: PSL updates can change accept/reject outcomes. Study note: security-focused cookie scoping test.

## `sources/base-system/curl/tests/data/test1137`
- Purpose: FTP RETR with `--ignore-content-length` should skip SIZE and just transfer. Symbols/config: expected protocol omits `SIZE`. Dependencies/integration: FTP content-length trust toggle. Risks: can mask truncation issues if server lies. Study note: option semantics check.

## `sources/base-system/curl/tests/data/test1138`
- Purpose: redirect with UTF-8 characters in Location URL. Symbols/config: hex-encoded UTF-8 bytes in reply; expected percent-encoded UTF-8 request path. Dependencies/integration: redirect URL normalization/encoding. Risks: charset handling regressions. Study note: internationalized redirect handling.

## `sources/base-system/curl/tests/data/test1139`
- Purpose: source-analysis check that libcurl options have manual pages. Symbols/config: Perl script returns stderr `0` missing pages. Dependencies/integration: docs completeness gate. Risks: new options without docs fail release quality. Study note: documentation coverage automation.

## `sources/base-system/curl/tests/data/test114`
- Purpose: FTP login failure on PASS command. Symbols/config: `REPLY PASS 314`, expected error `67`. Dependencies/integration: auth failure handling after USER success. Risks: none beyond mapping consistency. Study note: complements test113 at next auth step.

## `sources/base-system/curl/tests/data/test1140`
- Purpose: source-analysis validation of generated/manpage nroff correctness. Symbols/config: Perl script checks docs trees and outputs `OK`. Dependencies/integration: documentation build hygiene. Risks: malformed roff can silently degrade packaging/manual output. Study note: release-quality doc lint gate.

## `sources/base-system/curl/tests/data/test1141`
- Purpose: redirect parsing for malformed-but-seen `http:///host/path` form under proxy. Symbols/config: follow from proxied initial URL to normalized host URL. Dependencies/integration: URL parser tolerance and redirect normalization. Risks: permissive parsing could hide malformed URLs; strict parsing could break compatibility. Study note: interoperability edge-case for triple-slash HTTP URLs.

