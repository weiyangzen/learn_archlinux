# Research: sources/base-system/curl/tests/data/test1372

Source group: `group-001381-e54c59343535`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/curl/tests/data/test1347`
- Purpose/role: HTTP `-i -O --output-dir` with `Content-Disposition` but no `-D`; verifies remote-name logic does not rename to header filename when headers are included in body output.
- Key config/deps/risks/study: Uses fake HTTP reply and checks `%LOGDIR/%TESTNUMBER` contains headers+body, `stdout` empty, `name%TESTNUMBER` absent; guards header-driven filename regression.

### `sources/base-system/curl/tests/data/test1348`
- Purpose/role: FTP `-O` baseline download without content-disposition semantics; ensures URL basename is used.
- Key config/deps/risks/study: Validates `CWD/SIZE/RETR` flow and file `%LOGDIR/file%TESTNUMBER`; catches accidental FTP filename rewrite behavior.

### `sources/base-system/curl/tests/data/test1349`
- Purpose/role: FTP `-O -D <file>`; verifies body file naming plus control-channel header dump to a file.
- Key config/deps/risks/study: Asserts `heads%TESTNUMBER` contains FTP replies (with stripped PASV); protects separation of payload vs diagnostic header output.

### `sources/base-system/curl/tests/data/test135`
- Purpose/role: FTP range retrieval (`-r 4-16`) with `REST`; validates partial transfer path.
- Key config/deps/risks/study: Checks `REST 4`, `RETR`, and `ABOR`; important for resume/range correctness and off-by-one boundaries.

### `sources/base-system/curl/tests/data/test1350`
- Purpose/role: FTP `-O -D -`; verifies control responses go to stdout while data file still saved by remote name.
- Key config/deps/risks/study: Ensures stdout contains FTP transcript and payload goes to `%LOGDIR/file%TESTNUMBER`; catches stream-routing regressions.

### `sources/base-system/curl/tests/data/test1351`
- Purpose/role: FTP `-O -J -D <file>` without real C-D metadata; ensures `-J` is inert for FTP payload.
- Key config/deps/risks/study: Verifies output remains `file%TESTNUMBER`; checks `heads` transcript; avoids false C-D parsing on raw FTP data path.

### `sources/base-system/curl/tests/data/test1352`
- Purpose/role: FTP `-O -J -D -`; same as 1351 with headers to stdout.
- Key config/deps/risks/study: Confirms remote-name output and stdout transcript; validates `-J` + `-D -` interaction.

### `sources/base-system/curl/tests/data/test1353`
- Purpose/role: FTP `-O -i -D <file>`; tests include-headers mode against FTP control output behavior.
- Key config/deps/risks/study: Confirms payload file unchanged and FTP replies captured in `heads`; prevents `-i` from corrupting FTP payload stream rules.

### `sources/base-system/curl/tests/data/test1354`
- Purpose/role: FTP `-O -i -D -`; include/headers-to-stdout variant.
- Key config/deps/risks/study: Ensures stdout has only control transcript and payload file contains data; guards option-combination routing.

### `sources/base-system/curl/tests/data/test1355`
- Purpose/role: FTP `-O -i` without `-D`; baseline for include mode.
- Key config/deps/risks/study: Verifies normal saved file and empty stdout artifact; ensures no accidental extra output file creation.

### `sources/base-system/curl/tests/data/test1356`
- Purpose/role: FTP `-O` where file content itself looks like HTTP headers including `Content-Disposition`.
- Key config/deps/risks/study: Confirms payload is treated opaque; `name%TESTNUMBER` must not be created; protects against cross-protocol C-D misinterpretation.

### `sources/base-system/curl/tests/data/test1357`
- Purpose/role: 1356 plus `-D <file>`; ensures FTP transcript dumping still works with HTTP-like payload.
- Key config/deps/risks/study: Verifies `SIZE` reflects larger pseudo-header payload and no C-D rename; catches parser confusion.

### `sources/base-system/curl/tests/data/test1358`
- Purpose/role: 1356 plus `-D -`.
- Key config/deps/risks/study: Payload stays in `file%TESTNUMBER`; stdout gets FTP replies; protects stream split in confusing-content case.

### `sources/base-system/curl/tests/data/test1359`
- Purpose/role: 1357 plus `-J`; verifies `-J` still ignored for FTP data.
- Key config/deps/risks/study: No `name%TESTNUMBER` file expected; confirms `-J` gate is protocol/response-header aware.

### `sources/base-system/curl/tests/data/test136`
- Purpose/role: FTP auth with user and empty password (`-u user:`).
- Key config/deps/risks/study: Asserts `USER user` followed by blank `PASS`; prevents auth formatting regressions.

### `sources/base-system/curl/tests/data/test1360`
- Purpose/role: 1358 plus `-J`; stdout header-dump path.
- Key config/deps/risks/study: Confirms unchanged filename semantics and no C-D extraction from FTP payload.

### `sources/base-system/curl/tests/data/test1361`
- Purpose/role: FTP `-O -i -D <file>` with HTTP-like payload containing C-D.
- Key config/deps/risks/study: Ensures payload stays literal and transcript in `heads`; guards include-mode behavior on non-HTTP protocols.

### `sources/base-system/curl/tests/data/test1362`
- Purpose/role: 1361 with `-D -`.
- Key config/deps/risks/study: Same invariants but stdout target; prevents accidental file creation from C-D string.

### `sources/base-system/curl/tests/data/test1363`
- Purpose/role: FTP `-O -i` with pseudo-HTTP payload and no `-D`.
- Key config/deps/risks/study: Output file should contain headers+body text; `name%TESTNUMBER` absent; checks remote-name precedence.

### `sources/base-system/curl/tests/data/test1364`
- Purpose/role: HTTP `-o explicit -D file` without C-D; verifies explicit output path dominates.
- Key config/deps/risks/study: Confirms body in `outfile`, headers in `heads`, no `%TESTNUMBER` auto-name; baseline for explicit output behavior.

### `sources/base-system/curl/tests/data/test1365`
- Purpose/role: 1364 with `-D -` to stdout.
- Key config/deps/risks/study: Verifies header emission target switching and preserved `-o` output destination.

### `sources/base-system/curl/tests/data/test1366`
- Purpose/role: HTTP `-o explicit -D file` with C-D present.
- Key config/deps/risks/study: Ensures C-D does not override explicit `-o`; tests precedence and avoids unintended alternate filename creation.

### `sources/base-system/curl/tests/data/test1367`
- Purpose/role: 1366 with `-D -`.
- Key config/deps/risks/study: Same precedence checks while routing headers to stdout.

### `sources/base-system/curl/tests/data/test1368`
- Purpose/role: HTTP `-J -o explicit -D file` without C-D.
- Key config/deps/risks/study: Verifies `-J` no-op without C-D and `-o` still authoritative.

### `sources/base-system/curl/tests/data/test1369`
- Purpose/role: 1368 with `-D -`.
- Key config/deps/risks/study: Confirms stable explicit-output behavior with header stream to stdout.

### `sources/base-system/curl/tests/data/test137`
- Purpose/role: FTP download where RETR response string omits size (`RETRNOSIZE`).
- Key config/deps/risks/study: Ensures transfer succeeds without parsing size from `150`; defends compatibility with nonstandard FTP servers.

### `sources/base-system/curl/tests/data/test1370`
- Purpose/role: HTTP `-J -o explicit` with C-D and `-D file`.
- Key config/deps/risks/study: Verifies `-o` beats `-J`/C-D; headers captured separately; protects option precedence.

### `sources/base-system/curl/tests/data/test1371`
- Purpose/role: 1370 with `-D -`.
- Key config/deps/risks/study: Same precedence validation with stdout header dump.

### `sources/base-system/curl/tests/data/test1372`
- Purpose/role: HTTP `-i -o explicit -D file` without C-D.
- Key config/deps/risks/study: Ensures `-i` prepends headers to output file while `-D` also gets headers; tests duplicated header sinks by design.

### `sources/base-system/curl/tests/data/test1373`
- Purpose/role: 1372 with `-D -`.
- Key config/deps/risks/study: Validates included headers in body-file plus standalone header stream to stdout.

### `sources/base-system/curl/tests/data/test1374`
- Purpose/role: 1372 with C-D present.
- Key config/deps/risks/study: Confirms C-D is preserved in included headers but does not rename output due explicit `-o`.

### `sources/base-system/curl/tests/data/test1375`
- Purpose/role: 1374 with `-D -`.
- Key config/deps/risks/study: Same interaction with stdout header dump; prevents C-D filename side effects.

### `sources/base-system/curl/tests/data/test1376`
- Purpose/role: HTTP `-i -o explicit` without `-D`.
- Key config/deps/risks/study: Baseline for include-headers into chosen output file only.

### `sources/base-system/curl/tests/data/test1377`
- Purpose/role: 1376 with C-D present.
- Key config/deps/risks/study: Ensures explicit output + include mode ignores C-D renaming completely.

### `sources/base-system/curl/tests/data/test1378`
- Purpose/role: FTP download with explicit `-o` path, no `-D`.
- Key config/deps/risks/study: Confirms payload goes to `download%TESTNUMBER` and default remote-name file is absent.

### `sources/base-system/curl/tests/data/test1379`
- Purpose/role: 1378 plus `-D file`.
- Key config/deps/risks/study: Verifies FTP control replies captured in `heads`, payload in explicit file.

### `sources/base-system/curl/tests/data/test138`
- Purpose/role: FTP download when `SIZE` command unsupported/fails.
- Key config/deps/risks/study: Ensures fallback to `RETR` still works; guards against hard dependency on `SIZE`.

### `sources/base-system/curl/tests/data/test1380`
- Purpose/role: 1378 plus `-D -`.
- Key config/deps/risks/study: Confirms stdout gets control transcript and explicit output file unchanged.

### `sources/base-system/curl/tests/data/test1381`
- Purpose/role: FTP explicit `-o` plus `-J -D file` without C-D.
- Key config/deps/risks/study: Ensures `-J` inert, explicit filename persists, and no remote basename file created.

### `sources/base-system/curl/tests/data/test1382`
- Purpose/role: 1381 with `-D -`.
- Key config/deps/risks/study: Validates same with stdout header dump.

### `sources/base-system/curl/tests/data/test1383`
- Purpose/role: FTP explicit `-o -i -D file` without C-D.
- Key config/deps/risks/study: Exercises include mode for FTP while preserving explicit target and separate header transcript file.

### `sources/base-system/curl/tests/data/test1384`
- Purpose/role: 1383 with `-D -`.
- Key config/deps/risks/study: Confirms expected stdout control output and explicit payload file.

### `sources/base-system/curl/tests/data/test1385`
- Purpose/role: FTP explicit `-o -i` without `-D`.
- Key config/deps/risks/study: Baseline for include mode + explicit file with no extra artifacts.

### `sources/base-system/curl/tests/data/test1386`
- Purpose/role: FTP explicit `-o` with payload that contains pseudo HTTP C-D headers.
- Key config/deps/risks/study: Ensures opaque payload handling and no `name%TESTNUMBER` creation.

### `sources/base-system/curl/tests/data/test1387`
- Purpose/role: 1386 plus `-D file`.
- Key config/deps/risks/study: Verifies transcript capture and no filename rewrite despite C-D in content.

### `sources/base-system/curl/tests/data/test1388`
- Purpose/role: 1386 plus `-D -`.
- Key config/deps/risks/study: Same with stdout routing; protects parser boundaries.

### `sources/base-system/curl/tests/data/test1389`
- Purpose/role: 1387 plus `-J`.
- Key config/deps/risks/study: Confirms `-J` does not act on FTP content; note slight different strip regex covers PASV formatting variance.

### `sources/base-system/curl/tests/data/test139`
- Purpose/role: FTP `-z` conditional fetch where remote mtime is newer.
- Key config/deps/risks/study: Requires `MDTM` then transfer; verifies time-condition logic for FTP.

### `sources/base-system/curl/tests/data/test1390`
- Purpose/role: 1388 plus `-J`.
- Key config/deps/risks/study: Reaffirms `-J` inert with FTP and C-D-like payload, stdout transcript path.

### `sources/base-system/curl/tests/data/test1391`
- Purpose/role: FTP explicit `-o -i -D file` with pseudo HTTP headers.
- Key config/deps/risks/study: Ensures include mode does not trigger C-D filename semantics on FTP bytes.

### `sources/base-system/curl/tests/data/test1392`
- Purpose/role: 1391 with `-D -`.
- Key config/deps/risks/study: Same checks with stdout transcript.

### `sources/base-system/curl/tests/data/test1393`
- Purpose/role: FTP explicit `-o -i` with pseudo HTTP payload, no `-D`.
- Key config/deps/risks/study: Confirms only explicit file is produced; protects against accidental secondary filename output.

### `sources/base-system/curl/tests/data/test1394`
- Purpose/role: unit-test wrapper invoking `tool%TESTNUMBER` for `parse_cert_parameter()`.
- Key config/deps/risks/study: Uses `features unittest`; integration is harness-to-libtest binary wiring rather than protocol traffic.

### `sources/base-system/curl/tests/data/test1395`
- Purpose/role: unit test entry for `Curl_dedotdotify`.
- Key config/deps/risks/study: Minimal XML means logic lives in tool code; study alongside path normalization internals.

### `sources/base-system/curl/tests/data/test1396`
- Purpose/role: unit tests for `curl_easy_escape`/`curl_easy_unescape`.
- Key config/deps/risks/study: Validates URL encoding API behavior independent of network stack.

### `sources/base-system/curl/tests/data/test1397`
- Purpose/role: unit tests for `Curl_cert_hostcheck`.
- Key config/deps/risks/study: Critical for TLS hostname verification edge cases.

### `sources/base-system/curl/tests/data/test1398`
- Purpose/role: unit tests for `curl_msnprintf`.
- Key config/deps/risks/study: Protects formatting subsystem correctness and bounds handling.

### `sources/base-system/curl/tests/data/test1399`
- Purpose/role: unit tests for `Curl_pgrsTime`.
- Key config/deps/risks/study: Time/progress accounting correctness; useful when diagnosing timeout/progress regressions.

### `sources/base-system/curl/tests/data/test14`
- Purpose/role: HTTP HEAD (`--head -i`) with `Connection: close`.
- Key config/deps/risks/study: Confirms HEAD request method and close-handling in request/response parser.

### `sources/base-system/curl/tests/data/test140`
- Purpose/role: FTP `-z` where condition should skip transfer.
- Key config/deps/risks/study: Verifies only `MDTM` and `QUIT` happen; ensures no unnecessary data connection.

### `sources/base-system/curl/tests/data/test1400`
- Purpose/role: `--libcurl` generation for simple HTTP GET.
- Key config/deps/risks/study: Compares generated C with checked-in template (strip config-variant options); guards codegen stability.

### `sources/base-system/curl/tests/data/test1401`
- Purpose/role: `--libcurl` for GET with auth, headers, cookie, custom UA, proto restrictions.
- Key config/deps/risks/study: Validates both live request fields and generated C option mapping breadth.

### `sources/base-system/curl/tests/data/test1402`
- Purpose/role: `--libcurl` for form-urlencoded POST with multiple `-d`.
- Key config/deps/risks/study: Checks combined body construction (`foo=bar&baz=quux`) and codegen parity.

### `sources/base-system/curl/tests/data/test1403`
- Purpose/role: `--libcurl` for `-G` query conversion.
- Key config/deps/risks/study: Verifies URL query assembly and corresponding generated options.

### `sources/base-system/curl/tests/data/test1404`
- Purpose/role: `--libcurl` with complex `-F` multipart/mixed including type/encoder/custom part headers.
- Key config/deps/risks/study: High-risk MIME coverage; strips variable boundary then compares generated code template.

### `sources/base-system/curl/tests/data/test1405`
- Purpose/role: FTP `--libcurl` with quote/prequote/postquote semantics and EPSV fallback behavior.
- Key config/deps/risks/study: Protocol transcript validates quote command timing markers (`+`, `-`, `*`); codegen checked via template.

### `sources/base-system/curl/tests/data/test1406`
- Purpose/role: SMTP upload with `--libcurl` output.
- Key config/deps/risks/study: Ensures envelope (`MAIL FROM/RCPT`) and DATA upload correctness plus generated C fidelity.

### `sources/base-system/curl/tests/data/test1407`
- Purpose/role: POP3 LIST command with credentials and `--libcurl`.
- Key config/deps/risks/study: Validates CAPA/USER/PASS/LIST sequence and generated API mapping.

### `sources/base-system/curl/tests/data/test1408`
- Purpose/role: IPv6 HTTP cookie jar flow across two requests.
- Key config/deps/risks/study: Requires `cookies` + `IPv6` features; ensures second request sends first response cookie.

### `sources/base-system/curl/tests/data/test1409`
- Purpose/role: cmdline parse failure for invalid `-C wrong`.
- Key config/deps/risks/study: Expects exit `2`; catches resume-offset validation regressions.

### `sources/base-system/curl/tests/data/test141`
- Purpose/role: FTP `-I` metadata-only retrieval.
- Key config/deps/risks/study: Verifies `MDTM`, `SIZE`, `REST 0` and emitted pseudo-headers (`Last-Modified`, `Content-Length`, `Accept-ranges`).

### `sources/base-system/curl/tests/data/test1410`
- Purpose/role: cmdline validation of negative `--max-time`.
- Key config/deps/risks/study: Must fail with code `2`; protects numeric option parser.

### `sources/base-system/curl/tests/data/test1411`
- Purpose/role: HTTP PUT of zero-length file.
- Key config/deps/risks/study: Confirms `Content-Length: 0` and no unexpected `Expect: 100-continue`; important upload-header edge case.

### `sources/base-system/curl/tests/data/test1412`
- Purpose/role: HTTP `--anyauth` over two URLs, selects Digest.
- Key config/deps/risks/study: Validates 401 probe then authenticated retry per URL; protects auth state reuse across URL list.

### `sources/base-system/curl/tests/data/test1413`
- Purpose/role: Redirect handling with URL fragment in `Location`.
- Key config/deps/risks/study: Ensures fragment is client-side only and omitted from follow-up request path.

### `sources/base-system/curl/tests/data/test1414`
- Purpose/role: Active FTP (`-P -`) with no `SIZE` and no `EPRT` support.
- Key config/deps/risks/study: Confirms fallback to `PORT` and continued transfer; resilience to limited servers.

### `sources/base-system/curl/tests/data/test1415`
- Purpose/role: Cookie jar writing with expired-cookie pruning via HTTP proxy.
- Key config/deps/risks/study: Uses `TZ=GMT`; verifies only non-expired cookies persist; catches date parsing and expiration cleanup bugs.

### `sources/base-system/curl/tests/data/test1416`
- Purpose/role: malformed chunked body with overflowed chunk-size line.
- Key config/deps/risks/study: Expects `CURLE_RECV_ERROR (56)`; protects chunk parser robustness.

### `sources/base-system/curl/tests/data/test1417`
- Purpose/role: chunked response/trailer parsing when chunk lines are LF-only style in data section.
- Key config/deps/risks/study: Validates decoded body and trailer emission to `-D` file; checks tolerant parser behavior.

### `sources/base-system/curl/tests/data/test1418`
- Purpose/role: `--anyauth` + connection reuse scenario over two URLs with 401 challenges.
- Key config/deps/risks/study: Confirms proper re-auth handshake per request and clean disconnect marker; auth/cache interaction coverage.

### `sources/base-system/curl/tests/data/test1419`
- Purpose/role: `--anyauth` used without credentials; should behave as normal GET and reuse connection.
- Key config/deps/risks/study: Guards against unnecessary auth probes when no user/pass provided.

### `sources/base-system/curl/tests/data/test142`
- Purpose/role: FTP path traversal with 150 `CWD` levels.
- Key config/deps/risks/study: Stresses path handling and allocation limits; catches deep-path stack/heap issues.

### `sources/base-system/curl/tests/data/test1420`
- Purpose/role: IMAP FETCH with `--libcurl` output.
- Key config/deps/risks/study: Checks CAPABILITY/LOGIN/SELECT/FETCH/LOGOUT sequence and generated code parity.

### `sources/base-system/curl/tests/data/test1421`
- Purpose/role: Proxy connection reuse across different hostnames.
- Key config/deps/risks/study: Verifies two full proxy-form GETs on kept-alive proxy connection; detects host-keying mistakes.

### `sources/base-system/curl/tests/data/test1422`
- Purpose/role: HTTP `-J -O` with empty file and C-D containing path-like junk (`str//nge`).
- Key config/deps/risks/study: Requires `file` feature and pre-existing same-name file URL input; verifies safe filename handling and empty file creation.

### `sources/base-system/curl/tests/data/test1423`
- Purpose/role: HTTP `-o` empty file plus subsequent `file://` read of same path.
- Key config/deps/risks/study: Ensures explicit output for zero-byte responses and no `%TESTNUMBER` auto-name artifact.

### `sources/base-system/curl/tests/data/test1424`
- Purpose/role: HTTP `-z` unmet condition with preexisting output file.
- Key config/deps/risks/study: Sends `If-Modified-Since`; verifies local file remains unchanged when server date older.

### `sources/base-system/curl/tests/data/test1425`
- Purpose/role: Refuse binary body to terminal (debug `CURL_ISATTY=yes`).
- Key config/deps/risks/study: Expects header-only output then `CURLE_WRITE_ERROR (23)`; protects user safety behavior.

### `sources/base-system/curl/tests/data/test1426`
- Purpose/role: Allow binary output to terminal when explicitly `--output -`.
- Key config/deps/risks/study: Opposite of 1425; ensures override path works and binary byte preserved.

### `sources/base-system/curl/tests/data/test1427`
- Purpose/role: integer-overflow guard for huge `-m` timeout.
- Key config/deps/risks/study: Expects parse failure code `2`; tests numeric bounds defense.

### `sources/base-system/curl/tests/data/test1428`
- Purpose/role: HTTP through CONNECT tunnel with separate `--proxy-header` vs `--header`.
- Key config/deps/risks/study: Confirms proxy-only header appears in CONNECT and server header appears in tunneled GET.

### `sources/base-system/curl/tests/data/test1429`
- Purpose/role: HTTP status code `999` acceptance and `%{response_code}` write-out.
- Key config/deps/risks/study: Ensures parser accepts 3-digit nonstandard code and exposes it accurately.

### `sources/base-system/curl/tests/data/test143`
- Purpose/role: FTP URL `;type=a` handling.
- Key config/deps/risks/study: Verifies `TYPE A` and absolute path navigation from encoded `/`; protects URL parameter parsing.

### `sources/base-system/curl/tests/data/test1430`
- Purpose/role: negative HTTP status code parsing.
- Key config/deps/risks/study: Expects `CURLE_UNSUPPORTED_PROTOCOL (1)` due invalid status; parser hardening check.

### `sources/base-system/curl/tests/data/test1431`
- Purpose/role: single-digit HTTP status code parsing rejection.
- Key config/deps/risks/study: Expects error `1`; enforces 3-digit status requirement.

### `sources/base-system/curl/tests/data/test1432`
- Purpose/role: very long (100-digit) HTTP status code robustness.
- Key config/deps/risks/study: Must fail cleanly with `1`, not overflow/crash.

### `sources/base-system/curl/tests/data/test1433`
- Purpose/role: absurdly long HTTP version subnumber parsing.
- Key config/deps/risks/study: Also expects `1`; protects status-line parser bounds.

### `sources/base-system/curl/tests/data/test1434`
- Purpose/role: resume (`-C 100`) when existing local size equals full resource and server returns full `200`.
- Key config/deps/risks/study: Verifies request sends `Range: bytes=100-`; datacheck ensures old file content preserved and no corruption.

### `sources/base-system/curl/tests/data/test1435`
- Purpose/role: simple HTTP GET over Unix domain socket (`--unix-socket`).
- Key config/deps/risks/study: Confirms host header from URL while transport is socket path; coverage for non-TCP connect layer.

### `sources/base-system/curl/tests/data/test1436`
- Purpose/role: multiple HTTP requests over Unix socket with different hosts.
- Key config/deps/risks/study: Validates per-request Host header and multi-response output sequencing.

### `sources/base-system/curl/tests/data/test1437`
- Purpose/role: Digest auth parser with duplicated challenge parameters (`algorithm`, `nonce`).
- Key config/deps/risks/study: Expected auth uses last nonce (`2`); catches duplicate-key resolution regressions.

### `sources/base-system/curl/tests/data/test1438`
- Purpose/role: `--write-out %{scheme}` value check.
- Key config/deps/risks/study: Ensures scheme resolves to `http` and is appended after response body.

### `sources/base-system/curl/tests/data/test1439`
- Purpose/role: `--write-out %{http_version}` value check.
- Key config/deps/risks/study: Validates reported version `1.1`; supports diagnostics/output contract.

### `sources/base-system/curl/tests/data/test144`
- Purpose/role: FTP NLST over active mode with server `450` no files.
- Key config/deps/risks/study: Confirms command sequence and tolerable empty-list behavior.

### `sources/base-system/curl/tests/data/test1440`
- Purpose/role: `--write-out` parser with trailing `%{`.
- Key config/deps/risks/study: On file-not-found (`37`), literal `%{` must still print; tests formatter edge parsing.

### `sources/base-system/curl/tests/data/test1441`
- Purpose/role: `--write-out` trailing `%` literal behavior.
- Key config/deps/risks/study: Same error path with literal `%` output.

### `sources/base-system/curl/tests/data/test1442`
- Purpose/role: `--write-out` trailing backslash literal behavior.
- Key config/deps/risks/study: Ensures no formatter crash or truncation on terminal escape-like input.

### `sources/base-system/curl/tests/data/test1443`
- Purpose/role: HTTP `-O --remote-time` stores Last-Modified as file mtime.
- Key config/deps/risks/study: Postcheck asserts exact epoch `960898200`; catches timestamp conversion regressions.

### `sources/base-system/curl/tests/data/test1444`
- Purpose/role: FTP `--remote-time` using MDTM.
- Key config/deps/risks/study: Validates mtime application to downloaded file (`1234567890`).

### `sources/base-system/curl/tests/data/test1445`
- Purpose/role: `file://` with `--remote-time`.
- Key config/deps/risks/study: Uses helper `test613.pl` prepare/postprocess; checks local file timestamp propagation path.

### `sources/base-system/curl/tests/data/test1446`
- Purpose/role: SFTP `--remote-time`.
- Key config/deps/risks/study: Uses SSH keys/insecure mode and helper script to assert mtime (`978264000`); covers SFTP metadata handling.

### `sources/base-system/curl/tests/data/test1447`
- Purpose/role: invalid proxy URL parsing.
- Key config/deps/risks/study: Expects `CURLE_COULDNT_RESOLVE_PROXY (5)`; tests proxy parser and resolver path.

### `sources/base-system/curl/tests/data/test1448`
- Purpose/role: redirect follow to UTF-8 IDN hostname with `--resolve`.
- Key config/deps/risks/study: Requires `IDN` + UTF-8 locale; verifies punycode Host usage and redirected request correctness.

### `sources/base-system/curl/tests/data/test1449`
- Purpose/role: FTP range start with overflowed offset.
- Key config/deps/risks/study: Ensures early handling (no `REST/RETR`) and clean QUIT after login; protects integer parsing boundaries.

### `sources/base-system/curl/tests/data/test145`
- Purpose/role: FTP NLST returning `550`; expect transfer error.
- Key config/deps/risks/study: Expects error code `19` and proper command sequence; validates mapping of FTP reply to curl error.

### `sources/base-system/curl/tests/data/test1450`
- Purpose/role: basic DICT protocol smoke.
- Key config/deps/risks/study: Minimal verify means pass/fail is mostly harness-level; useful as protocol availability gate.

### `sources/base-system/curl/tests/data/test1451`
- Purpose/role: basic SMB request smoke.
- Key config/deps/risks/study: Checks stdout content only; confirms SMB auth/path plumbing.

### `sources/base-system/curl/tests/data/test1452`
- Purpose/role: TELNET upload from stdin (`--upload-file -`).
- Key config/deps/risks/study: Ensures echo/negotiation path handles stdin payload exactly.

### `sources/base-system/curl/tests/data/test1453`
- Purpose/role: TFTP filename length limit enforcement.
- Key config/deps/risks/study: Expects `71` (illegal operation/filename too long path); protects buffer bounds.

### `sources/base-system/curl/tests/data/test1454`
- Purpose/role: `--connect-to` with IPv6 literal when build lacks IPv6.
- Key config/deps/risks/study: Expects `CURLE_NOT_BUILT_IN (4)`; feature gating behavior.

### `sources/base-system/curl/tests/data/test1455`
- Purpose/role: HAProxy PROXY protocol line emission on HTTP.
- Key config/deps/risks/study: Strips dynamic source port and verifies `PROXY TCP4 ...`; checks pre-request metadata framing.

### `sources/base-system/curl/tests/data/test1456`
- Purpose/role: HAProxy PROXY protocol over IPv6.
- Key config/deps/risks/study: Validates `PROXY TCP6` line and host headers; strips dynamic local port.

### `sources/base-system/curl/tests/data/test1457`
- Purpose/role: write-out stream switches `%{stderr}`/`%{stdout}`.
- Key config/deps/risks/study: Ensures split output lands in correct stream buffers.

### `sources/base-system/curl/tests/data/test1458`
- Purpose/role: wildcard `--resolve *:port:ip`.
- Key config/deps/risks/study: Verifies request Host remains original domain while DNS mapping is forced.

### `sources/base-system/curl/tests/data/test1459`
- Purpose/role: SFTP with corrupted `known_hosts`.
- Key config/deps/risks/study: Expects peer verification failure (`60`); security regression guard.

### `sources/base-system/curl/tests/data/test146`
- Purpose/role: persistent FTP connection reuse across different paths.
- Key config/deps/risks/study: Confirms second transfer reuses session and resets cwd (`CWD /`); connection-state correctness.

### `sources/base-system/curl/tests/data/test1460`
- Purpose/role: `-Ji -O` with existing destination file.
- Key config/deps/risks/study: Must fail with `23` and preserve existing file; safeguards no-overwrite behavior for C-D derived names.

### `sources/base-system/curl/tests/data/test1461`
- Purpose/role: canonical `--help` output snapshot.
- Key config/deps/risks/study: Requires `manual` feature and exact text match to reference file.

### `sources/base-system/curl/tests/data/test1462`
- Purpose/role: invalid help category handling.
- Key config/deps/risks/study: Expects exit `0` plus category list text; CLI UX contract test.

### `sources/base-system/curl/tests/data/test1463`
- Purpose/role: `--help file` category output.
- Key config/deps/risks/study: Compares with static expected doc excerpt.

### `sources/base-system/curl/tests/data/test1464`
- Purpose/role: case-insensitive help category (`fIlE`).
- Key config/deps/risks/study: Must equal `file` output; parser normalization check.

### `sources/base-system/curl/tests/data/test1465`
- Purpose/role: `--libcurl` with binary POST payload from file.
- Key config/deps/risks/study: Verifies raw bytes preserved on wire and codegen captures binary upload setup.

### `sources/base-system/curl/tests/data/test1466`
- Purpose/role: HTTP response with numeric reason phrase (`405 405`).
- Key config/deps/risks/study: Ensures parser accepts normal 3-digit status irrespective reason text shape.

### `sources/base-system/curl/tests/data/test1467`
- Purpose/role: HTTP via SOCKS5 proxy over Unix socket path.
- Key config/deps/risks/study: Non-Windows feature-gated; validates proxy transport abstraction.

### `sources/base-system/curl/tests/data/test1468`
- Purpose/role: SOCKS5h via Unix socket with hostname target.
- Key config/deps/risks/study: Checks SOCKS domain-name ATYP (`3`) and host not pre-resolved locally.

### `sources/base-system/curl/tests/data/test1469`
- Purpose/role: malformed FTP URL containing space for upload.
- Key config/deps/risks/study: Expects `CURLE_URL_MALFORMAT (3)`; URL sanitization test.

### `sources/base-system/curl/tests/data/test147`
- Purpose/role: `--ftp-create-dirs` where first `CWD` fails then `MKD` recovery path.
- Key config/deps/risks/study: Verifies retry pattern (`CWD`→`MKD`→`CWD`); guards directory-creation logic.

### `sources/base-system/curl/tests/data/test1470`
- Purpose/role: HTTPS over SOCKS5h Unix-socket proxy.
- Key config/deps/risks/study: Verifies host-at-proxy resolution path for TLS target plus correct Host header.

### `sources/base-system/curl/tests/data/test1471`
- Purpose/role: reject `.onion` resolution by default.
- Key config/deps/risks/study: Expects code `6` and explicit RFC7686 error text.

### `sources/base-system/curl/tests/data/test1472`
- Purpose/role: same as 1471 for trailing-dot `.onion.`.
- Key config/deps/risks/study: Ensures suffix normalization still blocks resolution.

### `sources/base-system/curl/tests/data/test1473`
- Purpose/role: HTTP response whose first header line starts with whitespace.
- Key config/deps/risks/study: Parser robustness against folded/invalid first header formatting.

### `sources/base-system/curl/tests/data/test1474`
- Purpose/role: `--proto -all` disables all protocols.
- Key config/deps/risks/study: Must fail init with code `2`; option parsing and protocol policy enforcement.

### `sources/base-system/curl/tests/data/test1475`
- Purpose/role: resume with `-f` on `416` and `Content-Range: */size`.
- Key config/deps/risks/study: Ensures existing file retained and request uses range; subtle fail/resume interaction guard.

### `sources/base-system/curl/tests/data/test1476`
- Purpose/role: PSL cookie rejection/acceptance with mixed-case domain.
- Key config/deps/risks/study: Through proxy, verifies bad super-cookie dropped and valid domain cookie persisted.

### `sources/base-system/curl/tests/data/test1477`
- Purpose/role: docs consistency check for error codes in headers vs `libcurl-errors.3`.
- Key config/deps/risks/study: Perl analyzer; integration role is documentation CI guard.

### `sources/base-system/curl/tests/data/test1478`
- Purpose/role: source/docs sync check: `tool_listhelp.c` vs `docs/cmdline-opts`.
- Key config/deps/risks/study: Uses `scripts/managen`; prevents CLI help drift.

### `sources/base-system/curl/tests/data/test1479`
- Purpose/role: HTTP/1.1 response followed by HTTP/0.9-style body on reused connection.
- Key config/deps/risks/study: Expects `weird_server_reply (8)`; protects pipeline/parser state transitions.

### `sources/base-system/curl/tests/data/test148`
- Purpose/role: `--ftp-create-dirs` when both `CWD` and `MKD` fail.
- Key config/deps/risks/study: Expects FTP access error `9`; validates failure propagation path.

### `sources/base-system/curl/tests/data/test1480`
- Purpose/role: lone `100 Continue` without final response.
- Key config/deps/risks/study: Must error `8`; parser must not treat interim response as complete.

### `sources/base-system/curl/tests/data/test1481`
- Purpose/role: `--libcurl` with TLS-related options (`--tls-max`, `--proxy-tlsv1`) on proxied HTTP.
- Key config/deps/risks/study: Validates generated C includes option mapping while network path stays plain proxy GET.

### `sources/base-system/curl/tests/data/test1482`
- Purpose/role: Transfer-Encoding header `chunked, chunked`.
- Key config/deps/risks/study: Ensures body decoding succeeds and trailers captured; duplicate token tolerance.

### `sources/base-system/curl/tests/data/test1483`
- Purpose/role: same semantic case but two separate `Transfer-Encoding: chunked` headers.
- Key config/deps/risks/study: Confirms duplicate TE headers handled equivalently.

### `sources/base-system/curl/tests/data/test1484`
- Purpose/role: HEAD response that incorrectly includes body bytes.
- Key config/deps/risks/study: Datacheck ensures body ignored; prevents HEAD payload leakage into output.

### `sources/base-system/curl/tests/data/test1485`
- Purpose/role: libtest for retrieving curlinfo on last header callback.
- Key config/deps/risks/study: Uses custom tool `lib%TESTNUMBER`; protocol check confirms request baseline.

### `sources/base-system/curl/tests/data/test1486`
- Purpose/role: docs/source sync: `write-out.md` vs `tool_writeout.c`.
- Key config/deps/risks/study: Perl checker returning `OK`; documentation contract coverage.

### `sources/base-system/curl/tests/data/test1487`
- Purpose/role: `-J -O` on HTTP `301` with C-D header.
- Key config/deps/risks/study: Confirms filename from C-D still used even with redirect status code.

### `sources/base-system/curl/tests/data/test1488`
- Purpose/role: symbols version metadata vs man pages consistency.
- Key config/deps/risks/study: Documentation integrity guard using Perl script.

### `sources/base-system/curl/tests/data/test1489`
- Purpose/role: `-D %` sends headers to stderr.
- Key config/deps/risks/study: In silent mode, verifies exact header dump stream routing to stderr.

### `sources/base-system/curl/tests/data/test149`
- Purpose/role: FTP multi-upload (`-T` twice) into different directories with one session.
- Key config/deps/risks/study: Confirms cwd changes and two `STOR` operations; state reuse and upload sequencing.

### `sources/base-system/curl/tests/data/test1490`
- Purpose/role: `file://` upload overwrite existing target.
- Key config/deps/risks/study: Ensures destination replaced with source contents; file protocol write semantics.

### `sources/base-system/curl/tests/data/test1491`
- Purpose/role: `file://` self-target with `--skip-existing`.
- Key config/deps/risks/study: Should skip transfer and emit note; protects against self-overwrite corruption.

### `sources/base-system/curl/tests/data/test1492`
- Purpose/role: `-J -O --show-headers` but misspelled `Content-Jisposition`.
- Key config/deps/risks/study: Verifies no C-D filename extraction; resulting file named from URL and contains headers+body due show-headers.

### `sources/base-system/curl/tests/data/test1493`
- Purpose/role: TE header `identity, chunked`.
- Key config/deps/risks/study: Should decode successfully and preserve trailer headers in `-D` output.

### `sources/base-system/curl/tests/data/test1494`
- Purpose/role: TE header `identity, identity` with Content-Length.
- Key config/deps/risks/study: Validates non-chunked identity chain accepted without error.

### `sources/base-system/curl/tests/data/test1495`
- Purpose/role: TE header `chunked, identity` invalid ordering.
- Key config/deps/risks/study: Expects `61` (bad transfer/content encoding); parser conformance check.

### `sources/base-system/curl/tests/data/test1496`
- Purpose/role: unsolicited `gzip, chunked` transfer-encoding.
- Key config/deps/risks/study: Expects `61`; guards decoding policy and TE validation.

### `sources/base-system/curl/tests/data/test1497`
- Purpose/role: retry behavior on HTTP `503` with `--retry 3`.
- Key config/deps/risks/study: Verifies second request attempted and succeeds, even with `-o /dev/null`.

### `sources/base-system/curl/tests/data/test1498`
- Purpose/role: HTTP PUT from stdin (`-T .`) using chunked upload.
- Key config/deps/risks/study: Confirms chunked framing and `Expect: 100-continue`; large stdin upload path coverage.

### `sources/base-system/curl/tests/data/test1499`
- Purpose/role: chunked response with trailer fetched twice in one invocation.
- Key config/deps/risks/study: Ensures repeated transfer stability on same endpoint and proper request sequencing.

### `sources/base-system/curl/tests/data/test15`
- Purpose/role: classic `--write-out` fields (`url_effective`, `http_code`, `size_download`).
- Key config/deps/risks/study: Checks values appended after response output; output-format contract baseline.

### `sources/base-system/curl/tests/data/test150`
- Purpose/role: HTTP NTLM auth with `--fail`.
- Key config/deps/risks/study: Verifies two-step NTLM handshake and successful final response while fail-on-error does not abort auth negotiation.

### `sources/base-system/curl/tests/data/test1500`
- Purpose/role: libtest for `curl_multi_wait`.
- Key config/deps/risks/study: Minimal XML; integration role is multi API event-wait behavior validation in tool code.

### `sources/base-system/curl/tests/data/test1501`
- Purpose/role: multi interface FTP LIST with delayed responses.
- Key config/deps/risks/study: Ensures no deadlock/timeout under delayed `LIST/TYPE`; expected success and command order.

### `sources/base-system/curl/tests/data/test1502`
- Purpose/role: multi interface with `CURLOPT_RESOLVE`; cleanup sequence variant UA.
- Key config/deps/risks/study: Confirms Host header uses synthetic hostname while connecting to forced IP.

### `sources/base-system/curl/tests/data/test1503`
- Purpose/role: same scenario as 1502, cleanup sequence variant PA.
- Key config/deps/risks/study: Regression set for different teardown ordering in shared code path.

### `sources/base-system/curl/tests/data/test1504`
- Purpose/role: same scenario as 1502, cleanup sequence variant UB.
- Key config/deps/risks/study: Another lifecycle-order regression guard.

### `sources/base-system/curl/tests/data/test1505`
- Purpose/role: same scenario as 1502, cleanup sequence variant PB.
- Key config/deps/risks/study: Completes matrix of cleanup orderings for resolve entries.

### `sources/base-system/curl/tests/data/test1506`
- Purpose/role: multi connection cache limit (`CURLMOPT_MAXCONNECTS`) with verbose logs.
- Key config/deps/risks/study: Validates per-host connection retention/closing messages; catches cache-eviction regressions.

### `sources/base-system/curl/tests/data/test1507`
- Purpose/role: SMTP multi interface abort-by-callback scenario.
- Key config/deps/risks/study: Confirms protocol reaches `DATA` then abort path behaves safely.

### `sources/base-system/curl/tests/data/test1508`
- Purpose/role: close unused multi handle.
- Key config/deps/risks/study: Smoke for constructor/destructor lifecycle correctness (`We are done` sentinel).

### `sources/base-system/curl/tests/data/test1509`
- Purpose/role: multi HTTP via proxytunnel.
- Key config/deps/risks/study: Verifies CONNECT then tunneled GET framing and disconnect handling.

### `sources/base-system/curl/tests/data/test151`
- Purpose/role: plain HTTP GET against `401` without auth options.
- Key config/deps/risks/study: Ensures no accidental auth dance and normal error-body behavior path.

### `sources/base-system/curl/tests/data/test1510`
- Purpose/role: verbose log check for `CURLOPT_MAXCONNECTS` (easy-handle side), marked flaky.
- Key config/deps/risks/study: Similar to 1506 but separate API/control path coverage.

### `sources/base-system/curl/tests/data/test1511`
- Purpose/role: repeated requests with `CURLOPT_TIMECONDITION`.
- Key config/deps/risks/study: Expects test-specific code `41`; exercises time-condition reset/retention across performs in libtest.

### `sources/base-system/curl/tests/data/test1512`
- Purpose/role: global DNS cache behavior across easy performs.
- Key config/deps/risks/study: Verifies transfer success and connection log filtering; focuses shared DNS state lifetime.

### `sources/base-system/curl/tests/data/test1513`
- Purpose/role: immediate failure from progress callback.
- Key config/deps/risks/study: Expects `CURLE_ABORTED_BY_CALLBACK (42)` and callback trace; callback abort contract.

### `sources/base-system/curl/tests/data/test1514`
- Purpose/role: POST with unknown size via read callback (HTTP/1.1).
- Key config/deps/risks/study: Ensures chunked upload is auto-selected with `Expect: 100-continue` and no `Content-Length`.

### `sources/base-system/curl/tests/data/test1515`
- Purpose/role: manual DNS resolve entries surviving DNS cache timeout (multi).
- Key config/deps/risks/study: Two sequential successful responses validate resolve-entry persistence rules.

### `sources/base-system/curl/tests/data/test1516`
- Purpose/role: manual resolve entries after dead-connection detection.
- Key config/deps/risks/study: Ensures stale socket cleanup does not purge user-provided resolve entries.

### `sources/base-system/curl/tests/data/test1517`
- Purpose/role: POST where server replies early before upload completion.
- Key config/deps/risks/study: Regression for send/recv interplay; expects success on non-Windows platforms.

### `sources/base-system/curl/tests/data/test1518`
- Purpose/role: extract malformed absolute `Location` with embedded space.
- Key config/deps/risks/study: Checks `CURLINFO_REDIRECT_URL` returns raw broken value and does not auto-follow.

### `sources/base-system/curl/tests/data/test1519`
- Purpose/role: malformed `Location` starting with broken scheme token (`h ttp://...`).
- Key config/deps/risks/study: Expected redirect URL becomes resolved relative path with escaped space; URL parser edge behavior.

### `sources/base-system/curl/tests/data/test152`
- Purpose/role: same 401 scenario as 151 but with `--fail`.
- Key config/deps/risks/study: Expects `22`; validates fail-on-HTTP-error semantics.

### `sources/base-system/curl/tests/data/test1520`
- Purpose/role: SMTP dot-stuffing correctness (`CRLF . CRLF` in body).
- Key config/deps/risks/study: Upload verify expects doubled dots; critical RFC compliance coverage.

### `sources/base-system/curl/tests/data/test1521`
- Purpose/role: exhaustive `curl_easy_setopt/getinfo` option test in libtest.
- Key config/deps/risks/study: Outputs `ok`; broad API compatibility sentinel.

### `sources/base-system/curl/tests/data/test1522`
- Purpose/role: `CURLINFO_SIZE_UPLOAD` behavior with constrained send buffer.
- Key config/deps/risks/study: Checks reported upload size and PASS marker; guards accounting logic.

### `sources/base-system/curl/tests/data/test1523`
- Purpose/role: `CURLINFO_LOW_SPEED_LIMIT` behavior under delayed server writes.
- Key config/deps/risks/study: Delay-driven timing test; no strict protocol assertions, mainly libtest behavior.

### `sources/base-system/curl/tests/data/test1524`
- Purpose/role: PUT with `-L` handling HTTP `303`.
- Key config/deps/risks/study: Verifies method switch from PUT to GET on redirect target.

### `sources/base-system/curl/tests/data/test1525`
- Purpose/role: `CURLOPT_PROXYHEADER` ignored under `CURLHEADER_UNIFIED`.
- Key config/deps/risks/study: CONNECT and tunneled PUT share same header set (`Http Agent`); headeropt semantics check.

### `sources/base-system/curl/tests/data/test1526`
- Purpose/role: `CURLOPT_PROXYHEADER` with separated proxy/server headers.
- Key config/deps/risks/study: CONNECT gets `Proxy Agent`; server request gets `Http Agent`; verifies split-header mode.

### `sources/base-system/curl/tests/data/test1527`
- Purpose/role: unified header mode with proxytunnel PUT and `Expect`.
- Key config/deps/risks/study: Confirms same headers appear in CONNECT and PUT; useful for header propagation rules.

### `sources/base-system/curl/tests/data/test1528`
- Purpose/role: proxy GET (not tunnel) with separately specified headers.
- Key config/deps/risks/study: Verifies absolute-form request and both `User-Agent` plus proxy-specific header field.

### `sources/base-system/curl/tests/data/test1529`
- Purpose/role: request-injection prevention in proxied URL handling.
- Key config/deps/risks/study: Expects `CURLE_URL_MALFORMAT (3)` before network activity.

### `sources/base-system/curl/tests/data/test153`
- Purpose/role: Digest auth with `stale=true` renegotiation across second URL.
- Key config/deps/risks/study: Validates re-challenge handling and nonce update workflow.

### `sources/base-system/curl/tests/data/test1530`
- Purpose/role: `CURLOPT_OPENSOCKETFUNCTION` returning bad socket.
- Key config/deps/risks/study: Must produce `CURLE_COULDNT_CONNECT (7)`; socket-callback error handling.

### `sources/base-system/curl/tests/data/test1531`
- Purpose/role: binary `CURLOPT_POSTFIELDS` set after `multi_add_handle`.
- Key config/deps/risks/study: Ensures posted bytes (including NUL) are sent correctly; lifecycle/data-pointer safety.

### `sources/base-system/curl/tests/data/test1532`
- Purpose/role: libtest for `CURLINFO_RESPONSE_CODE`.
- Key config/deps/risks/study: Simple HTTP 200 path ensures getinfo returns valid status without regressions.

### `sources/base-system/curl/tests/data/test1533`
- Purpose/role: `CURLOPT_KEEP_SENDING_ON_ERROR` with early 401 response during POST.
- Key config/deps/risks/study: Expects test-specific `41`; transcript shows repeated POST attempts/data-send behavior.

### `sources/base-system/curl/tests/data/test1534`
- Purpose/role: `CURLINFO_FILETIME` init/reset semantics.
- Key config/deps/risks/study: Uses fixed Last-Modified; confirms no stale value carryover in getinfo.

### `sources/base-system/curl/tests/data/test1535`
- Purpose/role: `CURLINFO_RESPONSE_CODE` and `CURLINFO_PROTOCOL` together.
- Key config/deps/risks/study: Basic getter correctness for HTTP/1.0 response path.

### `sources/base-system/curl/tests/data/test1536`
- Purpose/role: `CURLINFO_RESPONSE_CODE` plus `CURLINFO_SCHEME`.
- Key config/deps/risks/study: Confirms scheme reporting from transfer metadata.

### `sources/base-system/curl/tests/data/test1537`
- Purpose/role: URL escape/unescape API behavior including legacy/new calls.
- Key config/deps/risks/study: Verifies round-trip and length handling, including `-1` input edge behavior.

### `sources/base-system/curl/tests/data/test1538`
- Purpose/role: `curl_easy_strerror`, `curl_multi_strerror`, `curl_share_strerror`, URL error string table validation.
- Key config/deps/risks/study: Snapshot-style expected text; catches enum/message drift.

### `sources/base-system/curl/tests/data/test1539`
- Purpose/role: HTTP/1.0 POST with unknown read-callback size.
- Key config/deps/risks/study: Expects `25` (upload failed pre-start); HTTP/1.0 cannot chunk this path.

### `sources/base-system/curl/tests/data/test154`
- Purpose/role: HTTP PUT with `--anyauth` selecting Digest.
- Key config/deps/risks/study: Verifies 401 probe + authenticated resend with full payload.

### `sources/base-system/curl/tests/data/test1540`
- Purpose/role: chunked response with trailer while receive callback pauses (`CURLPAUSE_RECV`).
- Key config/deps/risks/study: Ensures paused/unpaused flow still emits full body and trailer.

### `sources/base-system/curl/tests/data/test1541`
- Purpose/role: timing metrics (`*_TIME_T`, speed) validity at header and done callbacks under chunked transfer.
- Key config/deps/risks/study: Confirms nonzero/consistent timing info lifecycle.

### `sources/base-system/curl/tests/data/test1542`
- Purpose/role: connection reuse bounded by `CURLOPT_MAXLIFETIME_CONN`.
- Key config/deps/risks/study: Verbose log asserts eventual shutdown and new connection creation after lifetime threshold.

### `sources/base-system/curl/tests/data/test1543`
- Purpose/role: `CURLOPT_CURLU` URL with spaces plus redirect handling.
- Key config/deps/risks/study: Verifies auto-escaping and final `CURLINFO_EFFECTIVE_URL` correctness after relative redirect.

### `sources/base-system/curl/tests/data/test1544`
- Purpose/role: source-analysis script validating OS/400 wrapper string-option translations.
- Key config/deps/risks/study: Build-system consistency test; no protocol activity.

### `sources/base-system/curl/tests/data/test1545`
- Purpose/role: form API regression (`curl_formadd`) with unreadable file reused twice.
- Key config/deps/risks/study: Feature-gated `form-api`; behavior asserted by libtest execution rather than XML checks.

### `sources/base-system/curl/tests/data/test1546`
- Purpose/role: transfer-encoding order validation (`chunked, gzip`) under `--tr-encoding`.
- Key config/deps/risks/study: Expects error `61`; ensures unsupported/invalid TE chain rejected.

### `sources/base-system/curl/tests/data/test1547`
- Purpose/role: `--ftp-pasv` overrides active-mode preference (`-P` set).
- Key config/deps/risks/study: Verifies `EPSV` is used, not PORT/EPRT; option precedence check.

### `sources/base-system/curl/tests/data/test1548`
- Purpose/role: TELNET reading stdin without upload file.
- Key config/deps/risks/study: Timeout expected (`28`); ensures stdin pumping behavior and timeout path.

### `sources/base-system/curl/tests/data/test1549`
- Purpose/role: expired cookies should not remain in `CURLINFO_COOKIELIST`.
- Key config/deps/risks/study: libtest stderr expects `0 cookies`; expiration filtering correctness.

### `sources/base-system/curl/tests/data/test155`
- Purpose/role: HTTP PUT with `--anyauth` selecting NTLM.
- Key config/deps/risks/study: Verifies type1/type2/type3 NTLM handshake and payload resend semantics.

### `sources/base-system/curl/tests/data/test1550`
- Purpose/role: multi-handle pipelining blocklist option setting smoke.
- Key config/deps/risks/study: No protocol asserts; focuses API acceptance/no-crash path.

### `sources/base-system/curl/tests/data/test1551`
- Purpose/role: rerun redirected transfer without resetting URL.
- Key config/deps/risks/study: Expects two full redirect sequences back-to-back; tests easy handle state reset between performs.

### `sources/base-system/curl/tests/data/test1552`
- Purpose/role: IMAP multi transfer error path without `curl_multi_remove_handle`.
- Key config/deps/risks/study: Regression harness for cleanup safety; minimal XML checks indicate crash/leak-focused test.

### `sources/base-system/curl/tests/data/test1553`
- Purpose/role: IMAP cleanup before any connection established (unresolvable host).
- Key config/deps/risks/study: Ensures teardown handles pre-connect failures safely.

### `sources/base-system/curl/tests/data/test1554`
- Purpose/role: shared connection cache with explicit mutex callbacks.
- Key config/deps/risks/study: Datacheck includes lock/unlock trace; validates thread-safe share API integration.

### `sources/base-system/curl/tests/data/test1555`
- Purpose/role: recursive API-call protection inside callbacks.
- Key config/deps/risks/study: Expects `curl_easy_recv/send` return `93`; verifies reentrancy guard and abort handling.

### `sources/base-system/curl/tests/data/test1556`
- Purpose/role: very long response header passed to header callback.
- Key config/deps/risks/study: Confirms callback receives large line (`Max = 100009`) without truncation/crash.

### `sources/base-system/curl/tests/data/test1557`
- Purpose/role: removing pending easy handle should not leave dangling connection entry.
- Key config/deps/risks/study: Hostname invalid path; success criterion is no crash and exit `0`.

### `sources/base-system/curl/tests/data/test1558`
- Purpose/role: `CURLINFO_PROTOCOL` value for `file://`.
- Key config/deps/risks/study: Expected printed protocol numeric `400`; metadata mapping check for file scheme.

### `sources/base-system/curl/tests/data/test1559`
- Purpose/role: excessive URL/data length setopt validation.
- Key config/deps/risks/study: Ensures huge inputs return controlled errors (`43`, URLU `3`) and memory stays bounded.

### `sources/base-system/curl/tests/data/test156`
- Purpose/role: PUT with `--anyauth` when server requires no auth.
- Key config/deps/risks/study: Confirms single unauthenticated PUT sent (no extra auth probe/retry).

### `sources/base-system/curl/tests/data/test1560`
- Purpose/role: URL API comprehensive unittest across many schemes/features.
- Key config/deps/risks/study: Requires UTF-8 locale and protocol feature set; success marker plus allocation budget check.

### `sources/base-system/curl/tests/data/test1561`
- Purpose/role: cookie security invariants: HTTP cannot override secure cookies; `__Secure-`/`__Host-` prefix rules.
- Key config/deps/risks/study: Mixed HTTPS then HTTP with same host; final jar content asserts accepted/rejected cookies precisely, guarding cookie policy enforcement.

