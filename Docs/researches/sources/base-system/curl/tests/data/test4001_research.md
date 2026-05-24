# Research: sources/base-system/curl/tests/data/test4001

Source group: `group-001385-b0905ac70229`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/curl/tests/data/test383`
- **Purpose/role:** Validates `--json` sends a POST body and auto-adds JSON headers.
- **Key config:** `--json '{ "drink": "coffee" }'`; verify `Content-Type: application/json`, `Accept: application/json`, exact body and length.
- **Dependencies/integration:** HTTP test server; exercises curl tool request construction.
- **Risks/study notes:** Regressions in auto-header defaults or JSON body sizing.

### `sources/base-system/curl/tests/data/test384`
- **Purpose/role:** Confirms `--json @-` reads JSON from stdin.
- **Key config:** stdin payload + custom `-H "Accept: foobar/*"`; verify custom `Accept` is preserved while `Content-Type` remains JSON.
- **Dependencies/integration:** HTTP + stdin plumbing.
- **Risks/study notes:** Header precedence bugs (`--json` vs manual `Accept`).

### `sources/base-system/curl/tests/data/test385`
- **Purpose/role:** Verifies multiple `--json` options concatenate payload fragments.
- **Key config:** two `--json` parts; manual `Content-Type: drinks/hot`; expected `Accept: application/json`.
- **Dependencies/integration:** HTTP request assembly path.
- **Risks/study notes:** Concatenation order/spacing regressions, incorrect content-length.

### `sources/base-system/curl/tests/data/test386`
- **Purpose/role:** Checks `--next` resets method/headers after a JSON POST.
- **Key config:** first transfer uses `--json`, second plain URL after `--next`; verify POST then GET with default `Accept: */*`.
- **Dependencies/integration:** Multi-transfer command parser state.
- **Risks/study notes:** Option leakage across `--next` boundaries.

### `sources/base-system/curl/tests/data/test387`
- **Purpose/role:** Enforces cap on transfer/content encoding chain length.
- **Key config:** Huge comma-separated `Transfer-Encoding: gzip,...`; `--tr-encoding`; expect error `61`.
- **Dependencies/integration:** `libz` feature; HTTP decoder safeguards.
- **Risks/study notes:** Security/DoS risk if chain-length guard breaks.

### `sources/base-system/curl/tests/data/test388`
- **Purpose/role:** Digest auth negotiation across multiple requests, including stale nonce and `qop` list parsing.
- **Key config:** `--digest -u testuser:testpass` over two URLs; server replies with repeated 401 and stale=true.
- **Dependencies/integration:** `crypto`, `digest`, `!SSPI`; auth state machine.
- **Risks/study notes:** Subtle parser issues with `qop="crazy, auth"` and stale re-auth flow.

### `sources/base-system/curl/tests/data/test389`
- **Purpose/role:** Treats `*.localhost` as local for name resolution behavior.
- **Key config:** URL host `curlmachine.localhost`; feature gate `local-http`.
- **Dependencies/integration:** Localhost-special-casing in resolver/network policy.
- **Risks/study notes:** Platform/DNS behavior drift around `.localhost`.

### `sources/base-system/curl/tests/data/test39`
- **Purpose/role:** Complex multipart form quoting/escaping and file metadata handling.
- **Key config:** Multiple `-F/--form-string` variants, escaped filenames, explicit part MIME types.
- **Dependencies/integration:** `Mime` feature and multipart encoder.
- **Risks/study notes:** High-risk parsing area: quoting, backslashes, semicolons, filename normalization.

### `sources/base-system/curl/tests/data/test390`
- **Purpose/role:** Smoke test for `--parallel` across HTTP, FILE, and FTP in one command.
- **Key config:** Three URLs + three `-o` targets; command has `option="no-output"`.
- **Dependencies/integration:** Parallel transfer scheduler and per-transfer output mapping.
- **Risks/study notes:** Cross-protocol concurrency bugs and output handle mix-ups.

### `sources/base-system/curl/tests/data/test391`
- **Purpose/role:** `--path-as-is` should keep `..` segments on initial request even with redirects.
- **Key config:** URL path `/../../...`, `--path-as-is -L`; redirect target resolved normally.
- **Dependencies/integration:** URL path canonicalization + redirect logic.
- **Risks/study notes:** Security-sensitive path normalization regressions.

### `sources/base-system/curl/tests/data/test392`
- **Purpose/role:** Secure cookies on `localhost` over HTTP are accepted/sent in local context.
- **Key config:** server sets `secure` cookie; second request sends cookie back.
- **Dependencies/integration:** `cookies`, `local-http`.
- **Risks/study notes:** Policy edge case (secure-on-localhost) could break compatibility/security expectations.

### `sources/base-system/curl/tests/data/test393`
- **Purpose/role:** `--max-filesize` handling when `Content-Length` is out-of-range huge.
- **Key config:** gigantic `Content-Length`; `--max-filesize 2000000`; expect `63`.
- **Dependencies/integration:** size parser and max-size guard.
- **Risks/study notes:** Integer overflow and pre-transfer rejection correctness.

### `sources/base-system/curl/tests/data/test394`
- **Purpose/role:** Rejects invalid non-numeric `Content-Length`.
- **Key config:** `Content-Length: crap`; expect error `8`.
- **Dependencies/integration:** HTTP header parser robustness.
- **Risks/study notes:** Must fail safely on malformed server metadata.

### `sources/base-system/curl/tests/data/test395`
- **Purpose/role:** Behavior with out-of-range huge `Content-Length` without `--max-filesize`.
- **Key config:** absurd `Content-Length`, no explicit expected error.
- **Dependencies/integration:** tolerant parsing path.
- **Risks/study notes:** Documents non-failing path vs test393; useful for boundary semantics.

### `sources/base-system/curl/tests/data/test396`
- **Purpose/role:** `--compressed` with zstd decoding of realistic payload.
- **Key config:** `Content-Encoding: zstd`; verify request has `Accept-Encoding`.
- **Dependencies/integration:** `zstd` feature; decompression pipeline.
- **Risks/study notes:** Decoder integration and header negotiation correctness.

### `sources/base-system/curl/tests/data/test397`
- **Purpose/role:** zstd decode where decompressed output exceeds default write chunk size.
- **Key config:** compressed 47-byte body expands > `CURL_MAX_WRITE_SIZE`.
- **Dependencies/integration:** decompressor-to-write callback buffering.
- **Risks/study notes:** Chunking boundary regressions and truncation risks.

### `sources/base-system/curl/tests/data/test398`
- **Purpose/role:** Reject HTTP response header line missing colon.
- **Key config:** malformed `Server test-server/fake`; expect error `8`.
- **Dependencies/integration:** strict HTTP header syntax validation.
- **Risks/study notes:** Parser hardening against malformed responses.

### `sources/base-system/curl/tests/data/test399`
- **Purpose/role:** URL parser limit test for extremely long hostname.
- **Key config:** config file with hostname length 65536; expect `CURLE_URL_MALFORMAT` (`3`).
- **Dependencies/integration:** URL tokenizer/limits.
- **Risks/study notes:** Prevent memory abuse / parsing overflow.

### `sources/base-system/curl/tests/data/test4`
- **Purpose/role:** Custom/replaced header behavior including suppression syntax (`Header:` / `Header;`).
- **Key config:** many `-H` forms; verify only intended headers survive.
- **Dependencies/integration:** header list parser and per-transfer reuse.
- **Risks/study notes:** Trimming/termination semantics are easy to regress.

### `sources/base-system/curl/tests/data/test40`
- **Purpose/role:** Redirect URL normalization with spaces in query and trailing whitespace.
- **Key config:** `-L`; server `Location` includes spaces after `?`.
- **Dependencies/integration:** redirect resolver + URL encoding.
- **Risks/study notes:** Incorrect `%20`/`+` handling can break redirect compatibility.

### `sources/base-system/curl/tests/data/test400`
- **Purpose/role:** FTPS control-channel TLS with clear data channel (`PROT C`) directory listing.
- **Key config:** `--ftp-ssl-control --insecure`; verify `PBSZ 0`, `PROT C`, `LIST`.
- **Dependencies/integration:** `SSL`, FTPS command flow.
- **Risks/study notes:** Control/data protection-level negotiation correctness.

### `sources/base-system/curl/tests/data/test4000`
- **Purpose/role:** ECH GREASE mode basic HTTPS request path.
- **Key config:** `--ech grease -k`; feature `ECH`.
- **Dependencies/integration:** TLS ECH client setup.
- **Risks/study notes:** Ensures non-failing GREASE behavior with normal HTTP semantics.

### `sources/base-system/curl/tests/data/test4001`
- **Purpose/role:** Real ECH attempt expected to fail with backend-dependent error.
- **Key config:** `--ech ecl:...`; conditional expected error `101` or `35`.
- **Dependencies/integration:** ECH + TLS backend differences (`wolfssl`, `rustls` conditions).
- **Risks/study notes:** Backend variance is explicitly encoded; important for CI portability.

### `sources/base-system/curl/tests/data/test401`
- **Purpose/role:** FTPS file upload in passive mode.
- **Key config:** `-T` upload file with `--ftp-ssl-control`; verify `STOR`.
- **Dependencies/integration:** FTPS upload pipeline.
- **Risks/study notes:** Data channel setup and payload integrity.

### `sources/base-system/curl/tests/data/test402`
- **Purpose/role:** SSL-required FTP against non-SSL server should fail.
- **Key config:** `--ftp-ssl-reqd` to plain FTP; expect `64`.
- **Dependencies/integration:** FTP AUTH TLS/SSL negotiation fallback behavior.
- **Risks/study notes:** Must not silently downgrade security.

### `sources/base-system/curl/tests/data/test403`
- **Purpose/role:** FTPS with CCC option when server does not support CCC.
- **Key config:** `--ftp-ssl-ccc`; protocol still proceeds to listing.
- **Dependencies/integration:** CCC command handling.
- **Risks/study notes:** Graceful handling of optional control-channel clear command.

### `sources/base-system/curl/tests/data/test404`
- **Purpose/role:** Invalid CA cert file handling for FTPS.
- **Key config:** `--cacert` file with junk content; expect `77` or `60`.
- **Dependencies/integration:** TLS trust store loading.
- **Risks/study notes:** Backend-specific error code mapping.

### `sources/base-system/curl/tests/data/test405`
- **Purpose/role:** FTPS URL sent to plain FTP port should fail.
- **Key config:** timeout `-m 5`, `ftps://...:%FTPPORT`; expect `35` or `28`.
- **Dependencies/integration:** TLS handshake failure path.
- **Risks/study notes:** Distinguishes handshake failure vs timeout by backend.

### `sources/base-system/curl/tests/data/test406`
- **Purpose/role:** FTPS active mode (`PORT`/`EPRT`) with explicit client IP.
- **Key config:** `-P %CLIENTIP`; strip allows either PORT/EPRT syntax.
- **Dependencies/integration:** Active data connection setup in FTPS control mode.
- **Risks/study notes:** NAT/IP formatting and platform variance.

### `sources/base-system/curl/tests/data/test407`
- **Purpose/role:** Reuse FTPS CWD state for repeated files in same directory.
- **Key config:** same URL twice; verify no second `CWD`.
- **Dependencies/integration:** FTP path-state caching across transfers.
- **Risks/study notes:** Prevent unnecessary commands and state churn.

### `sources/base-system/curl/tests/data/test408`
- **Purpose/role:** FTPS active mode upload with multi-level `CWD`.
- **Key config:** URL path contains directories; `-P -` forces active mode.
- **Dependencies/integration:** CWD sequencing + upload in FTPS.
- **Risks/study notes:** Directory traversal command order correctness.

### `sources/base-system/curl/tests/data/test409`
- **Purpose/role:** FTPS passive upload baseline.
- **Key config:** `EPSV`, `TYPE I`, `STOR`.
- **Dependencies/integration:** Standard FTPS upload flow.
- **Risks/study notes:** Control flow parity with test401.

### `sources/base-system/curl/tests/data/test41`
- **Purpose/role:** Fails on multipart form file part pointing to missing local file.
- **Key config:** `-F moo=@boo`; expect `26`.
- **Dependencies/integration:** `Mime` input-file resolution.
- **Risks/study notes:** Correct early failure before network activity.

### `sources/base-system/curl/tests/data/test410`
- **Purpose/role:** HTTPS request with very large request header (~49KB).
- **Key config:** header file with repeated content via `-H @file`.
- **Dependencies/integration:** SSL path + header buffering limits.
- **Risks/study notes:** Large-header robustness and memory handling.

### `sources/base-system/curl/tests/data/test411`
- **Purpose/role:** `-K` with missing config file reports user-facing error.
- **Key config:** `-K %LOGDIR/missing`; expect `26` and diagnostic text.
- **Dependencies/integration:** CLI config-file loader.
- **Risks/study notes:** Error messaging and exit code stability.

### `sources/base-system/curl/tests/data/test412`
- **Purpose/role:** Alt-Svc host matching when URL host has trailing dot.
- **Key config:** preloaded alt-svc file without trailing dot; URL uses `whohoo.`.
- **Dependencies/integration:** `alt-svc`, `Debug`; host canonicalization.
- **Risks/study notes:** Trailing-dot normalization in alt-svc lookup.

### `sources/base-system/curl/tests/data/test413`
- **Purpose/role:** Alt-Svc host matching when file host has trailing dot but URL does not.
- **Key config:** reverse case of test412.
- **Dependencies/integration:** Alt-Svc cache parser + hostname canonicalization.
- **Risks/study notes:** Symmetry check for trailing-dot equivalence.

### `sources/base-system/curl/tests/data/test414`
- **Purpose/role:** Secure-cookie behavior across HTTPS→HTTP→HTTPS redirects with same-name cookies.
- **Key config:** `--resolve` host mapping, `-L`, mixed cookie attributes (`secure`, `domain`, `path`).
- **Dependencies/integration:** cookie jar/store selection during redirect chain.
- **Risks/study notes:** Cookie fixation/override safety and path/domain precedence.

### `sources/base-system/curl/tests/data/test415`
- **Purpose/role:** Reject malformed `Content-Length` containing control code/negative value.
- **Key config:** `%CR-6` in header; expect error `8`.
- **Dependencies/integration:** header parsing sanitization.
- **Risks/study notes:** robust malformed input handling.

### `sources/base-system/curl/tests/data/test416`
- **Purpose/role:** FTP retrieval with `--ignore-content-length` for growing file scenarios.
- **Key config:** server advertises small size then larger data; client ignores length.
- **Dependencies/integration:** FTP SIZE vs data-stream handling.
- **Risks/study notes:** Avoid premature EOF based on stale SIZE metadata.

### `sources/base-system/curl/tests/data/test417`
- **Purpose/role:** `%{certs}` write-out variable emits peer cert chain text.
- **Key config:** `-w '%{certs}'` over HTTPS; feature excludes wolfssl/mbedtls.
- **Dependencies/integration:** SSL cert extraction + write-out engine.
- **Risks/study notes:** Backend support differences for cert dumping.

### `sources/base-system/curl/tests/data/test418`
- **Purpose/role:** Reject too many encodings via multiple `Transfer-Encoding` headers.
- **Key config:** repeated `Transfer-Encoding: gzip` lines; `--tr-encoding`; expect `61`.
- **Dependencies/integration:** TE parser normalization and encoding-depth guard.
- **Risks/study notes:** Header-folding/aggregation security edge.

### `sources/base-system/curl/tests/data/test419`
- **Purpose/role:** Failure when `--dump-header` target cannot be created.
- **Key config:** `-D loggg/save-here/fails`; expect error `23`.
- **Dependencies/integration:** local filesystem output path handling.
- **Risks/study notes:** Proper propagation of file I/O failures.

### `sources/base-system/curl/tests/data/test42`
- **Purpose/role:** Redirect path encoding for spaces inside path segment.
- **Key config:** `Location: ../m o o.html/...`; expect `%20` encoding.
- **Dependencies/integration:** redirect URL parser.
- **Risks/study notes:** path-space encoding correctness.

### `sources/base-system/curl/tests/data/test420`
- **Purpose/role:** Deleting/expiring cookies loaded from jar via `Set-Cookie` expirations.
- **Key config:** mixed valid/invalid expires lines; verify resulting saved jar has only survivor cookie.
- **Dependencies/integration:** `cookies` parser, expiry evaluator, jar writer.
- **Risks/study notes:** Date parsing robustness and correct deletion semantics.

### `sources/base-system/curl/tests/data/test421`
- **Purpose/role:** `%{header_json}` output for repeated/empty headers.
- **Key config:** repeated `vary`, repeated `referrer-policy`, empty value header; write to stderr.
- **Dependencies/integration:** header capture + JSON serializer.
- **Risks/study notes:** ordering, duplication, and empty-string representation.

### `sources/base-system/curl/tests/data/test422`
- **Purpose/role:** CLI validation for illegal `--next` placement (missing URL before it).
- **Key config:** `-O -I --next URL`; expect `2` + diagnostics.
- **Dependencies/integration:** command-line parser state machine.
- **Risks/study notes:** prevents ambiguous transfer grouping.

### `sources/base-system/curl/tests/data/test423`
- **Purpose/role:** `-w` URL decomposition variables `%{url.*}` behavior across valid/invalid URLs.
- **Key config:** multiple URL forms incl malformed string and custom scheme.
- **Dependencies/integration:** URL parser + write-out variable resolver.
- **Risks/study notes:** null-field behavior and per-transfer output stability.

### `sources/base-system/curl/tests/data/test424`
- **Purpose/role:** `%{urle.*}` (effective URL parts) after redirects through proxy.
- **Key config:** `-x ... -L` and redirect to `anotherhost.example:2023`.
- **Dependencies/integration:** redirect tracking + write-out effective URL fields.
- **Risks/study notes:** distinction between input URL and effective URL fields.

### `sources/base-system/curl/tests/data/test425`
- **Purpose/role:** HTTP PUT request-target formatting with trailing slash plus query.
- **Key config:** `-T file http://host/%TESTNUMBER/?fullpath`.
- **Dependencies/integration:** URL path/query serialization for uploads.
- **Risks/study notes:** accidental slash/query normalization regressions.

### `sources/base-system/curl/tests/data/test426`
- **Purpose/role:** Detect invalid option combination: `--data` with `--continue-at`.
- **Key config:** `-d foobar -C 3`; expect `2`.
- **Dependencies/integration:** option compatibility validator.
- **Risks/study notes:** mutual-exclusion rules enforcement.

### `sources/base-system/curl/tests/data/test427`
- **Purpose/role:** Cookie header-size capping near 8190 bytes during redirect follow.
- **Key config:** server sets three huge cookies; follow redirect; only subset sent back.
- **Dependencies/integration:** cookie selection/prioritization under size budget.
- **Risks/study notes:** deterministic trimming and header length constraints.

### `sources/base-system/curl/tests/data/test428`
- **Purpose/role:** Environment variable expansion in config with `--variable` + `--expand-data`.
- **Key config:** includes defaults, blank vars, escaped literal braces, invalid var names.
- **Dependencies/integration:** variable subsystem parser and expansion transforms.
- **Risks/study notes:** escaping and missing-variable fallback semantics.

### `sources/base-system/curl/tests/data/test429`
- **Purpose/role:** Variable name length guard (too-long env var reference).
- **Key config:** 129-char variable name in `{{...}}` stays literal.
- **Dependencies/integration:** variable token validation.
- **Risks/study notes:** protects parser from pathological identifiers.

### `sources/base-system/curl/tests/data/test43`
- **Purpose/role:** Follow relative redirect when using HTTP proxy (absolute-form requests).
- **Key config:** `-L -x host:port`; verify second request URL resolved correctly.
- **Dependencies/integration:** proxy request-target rewriting + redirect resolver.
- **Risks/study notes:** proxy-mode relative path resolution.

### `sources/base-system/curl/tests/data/test430`
- **Purpose/role:** Regression test (issue 5120): multiple `-K` files each starting with `--next` and `data`.
- **Key config:** three config files; each defines URL/header/data.
- **Dependencies/integration:** config-file merge order and transfer segmentation.
- **Risks/study notes:** state bleed between config files.

### `sources/base-system/curl/tests/data/test431`
- **Purpose/role:** Mix of `-K` files and cmdline `--next` transfer section.
- **Key config:** two config files + one cmdline POST transfer.
- **Dependencies/integration:** unified parser across config+CLI sources.
- **Risks/study notes:** boundary conditions across source origins.

### `sources/base-system/curl/tests/data/test432`
- **Purpose/role:** Nested `config =` include inside config with `--next` sections.
- **Key config:** one main config contains nested include for third transfer.
- **Dependencies/integration:** recursive config loading and section handling.
- **Risks/study notes:** recursion and ordering correctness.

### `sources/base-system/curl/tests/data/test433`
- **Purpose/role:** curlrc discovery via `XDG_CONFIG_HOME`.
- **Key config:** `option="no-q"` (allow reading rc), env controls paths; expects note on stderr.
- **Dependencies/integration:** startup config search order.
- **Risks/study notes:** platform path logic and user home variable precedence.

### `sources/base-system/curl/tests/data/test434`
- **Purpose/role:** `-K` parsing for single-line config file without trailing newline.
- **Key config:** `url = ...` file with `nonewline="yes"`.
- **Dependencies/integration:** config lexer end-of-file handling.
- **Risks/study notes:** EOF tokenization edge.

### `sources/base-system/curl/tests/data/test435`
- **Purpose/role:** `-w` local/remote IP+port values after connection reuse.
- **Key config:** two same-URL requests in one invocation.
- **Dependencies/integration:** connection cache reuse and info APIs.
- **Risks/study notes:** telemetry consistency across reused sockets.

### `sources/base-system/curl/tests/data/test436`
- **Purpose/role:** curlrc discovery via `CURL_HOME/.config/curlrc`.
- **Key config:** clears `USERPROFILE/XDG_CONFIG_HOME`; sets `CURL_HOME`.
- **Dependencies/integration:** alternate config search path.
- **Risks/study notes:** env precedence rules and compatibility across OSes.

### `sources/base-system/curl/tests/data/test437`
- **Purpose/role:** Alt-Svc parsing/writing with numeric IPv6 alt-authority.
- **Key config:** `Alt-Svc: h1="[ffff::1]:8181"` and persisted cache file.
- **Dependencies/integration:** alt-svc parser, IPv6 host formatting.
- **Risks/study notes:** bracket handling and file serialization.

### `sources/base-system/curl/tests/data/test438`
- **Purpose/role:** Alt-Svc translation from IPv4 origin to IPv6 alternative endpoint.
- **Key config:** seeded alt-svc cache; same URL requested twice.
- **Dependencies/integration:** alt-svc cache lookup and routing.
- **Risks/study notes:** cross-family address routing correctness.

### `sources/base-system/curl/tests/data/test439`
- **Purpose/role:** AWS SigV4 canonicalization with odd query structure.
- **Key config:** query has empty params, malformed-like tokens, special chars; fixed deterministic signature.
- **Dependencies/integration:** `aws` feature, canonical request/signing logic.
- **Risks/study notes:** signature mismatch risk from query normalization changes.

### `sources/base-system/curl/tests/data/test44`
- **Purpose/role:** Multipart formpost with explicit `Expect:` suppression.
- **Key config:** `-F ... -H "Expect:"`.
- **Dependencies/integration:** `Mime` + header override behavior.
- **Risks/study notes:** must prevent automatic `Expect: 100-continue`.

### `sources/base-system/curl/tests/data/test440`
- **Purpose/role:** HSTS upgrade with trailing-dot hostname in URL; proxy CONNECT path verification.
- **Key config:** HSTS preload without dot; URL has dot; `-w %{url_effective}`.
- **Dependencies/integration:** `HSTS`, `proxy`, URL canonicalization.
- **Risks/study notes:** trailing-dot equivalence must survive HSTS lookup and display.

### `sources/base-system/curl/tests/data/test441`
- **Purpose/role:** Opposite HSTS trailing-dot mapping case (dot in file, none in URL).
- **Key config:** preload includes dotted host; URL undotted.
- **Dependencies/integration:** HSTS hostname normalization.
- **Risks/study notes:** same equivalence rule validated both directions.

### `sources/base-system/curl/tests/data/test442`
- **Purpose/role:** Cap huge number of matching cookies sent in one request.
- **Key config:** jar contains 151 cookies; verify very long but capped Cookie header.
- **Dependencies/integration:** cookie selection and header-size governance.
- **Risks/study notes:** memory/perf pressure and deterministic eviction order.

### `sources/base-system/curl/tests/data/test443`
- **Purpose/role:** Enforce ~8K request Cookie header limit with large cookie values.
- **Key config:** 20 huge cookies; only latest subset included.
- **Dependencies/integration:** cookie header assembly limit.
- **Risks/study notes:** avoid oversized request headers rejected by servers/proxies.

### `sources/base-system/curl/tests/data/test444`
- **Purpose/role:** Handling many `Set-Cookie` headers in one response and persisted jar content.
- **Key config:** 80 `Set-Cookie` entries; verify stored subset/order.
- **Dependencies/integration:** cookie parser and jar writer under high cardinality.
- **Risks/study notes:** insertion order and limits can change observable output.

### `sources/base-system/curl/tests/data/test445`
- **Purpose/role:** Refuse unsupported/unsafe protocol tunneling through HTTP proxy.
- **Key config:** `-p` and many protocol URLs with proxy; expected CONNECT failure `7`.
- **Dependencies/integration:** proxy tunneling policy by scheme.
- **Risks/study notes:** protocol allowlist/denylist regressions are security-sensitive.

### `sources/base-system/curl/tests/data/test446`
- **Purpose/role:** HSTS file update with two URLs in one run, including trailing-dot host.
- **Key config:** proxy mode + `CURL_HSTS_HTTP=yes`; verifies output HSTS cache file timestamps.
- **Dependencies/integration:** HSTS persistence writer and per-host updates.
- **Risks/study notes:** canonical host storage and expiry calculation.

### `sources/base-system/curl/tests/data/test447`
- **Purpose/role:** Debug-only simulated growing file upload (`CURL_UPLOAD_SIZE`).
- **Key config:** env sets upload size 498 from a 500-byte source.
- **Dependencies/integration:** upload read callback behavior under dynamic/forced size.
- **Risks/study notes:** content-length mismatch and partial-read behavior.

### `sources/base-system/curl/tests/data/test448`
- **Purpose/role:** Variable expansion with unbalanced braces and oversized var token.
- **Key config:** malformed `{{broken` and long token preserved literally.
- **Dependencies/integration:** variable parser error-tolerant behavior.
- **Risks/study notes:** malformed templates should not crash or over-expand.

### `sources/base-system/curl/tests/data/test449`
- **Purpose/role:** Shows no expansion occurs without `--expand-*` options.
- **Key config:** plain `-d` in config with `{{...}}` placeholders stays literal.
- **Dependencies/integration:** separation of raw options vs expansion-enabled options.
- **Risks/study notes:** avoids accidental interpolation surprises.

### `sources/base-system/curl/tests/data/test45`
- **Purpose/role:** Redirect follow from scheme-less initial URL with query containing `http://`.
- **Key config:** initial URL omitted scheme; `-L`.
- **Dependencies/integration:** URL default-scheme handling + relative redirect logic.
- **Risks/study notes:** parser ambiguity around embedded `http://` in query.

### `sources/base-system/curl/tests/data/test450`
- **Purpose/role:** Variable from file with chained transforms `trim:url`.
- **Key config:** `--variable what@file` + `--expand-data "{{what:trim:url}}"`.
- **Dependencies/integration:** variable transform pipeline.
- **Risks/study notes:** whitespace trimming and URL-encoding correctness.

### `sources/base-system/curl/tests/data/test451`
- **Purpose/role:** Variable transforms with binary input (including NUL), JSON and URL encoding.
- **Key config:** `{{what:trim:json}}` + `{{what:trim:url}}`; repeated variable assignment behavior.
- **Dependencies/integration:** binary-safe variable storage + encoders.
- **Risks/study notes:** escaping of control bytes and last-value-wins semantics.

### `sources/base-system/curl/tests/data/test452`
- **Purpose/role:** Illegal variable function in expansion should fail.
- **Key config:** `{{what:trim:super}}`; expect `2`.
- **Dependencies/integration:** expansion function validator.
- **Risks/study notes:** strict grammar enforcement.

### `sources/base-system/curl/tests/data/test453`
- **Purpose/role:** Raw variable output containing NUL should error.
- **Key config:** `--expand-data "{{what}}"` where `what` has NUL bytes; expect `2`.
- **Dependencies/integration:** safety checks for non-text expansion output.
- **Risks/study notes:** prevents malformed POST data path crashes.

### `sources/base-system/curl/tests/data/test454`
- **Purpose/role:** Illegal function separator syntax detection.
- **Key config:** `{{what:trim,url}}`; expect `2`.
- **Dependencies/integration:** template parser syntax validation.
- **Risks/study notes:** clear failure on malformed chain delimiters.

### `sources/base-system/curl/tests/data/test455`
- **Purpose/role:** Base64 encode/decode transform functions in variable expansion.
- **Key config:** `{{moby:b64}}` and `{{what:64dec}}` inside URL.
- **Dependencies/integration:** transform functions + URL expansion.
- **Risks/study notes:** decode/encode correctness and path escaping.

### `sources/base-system/curl/tests/data/test456`
- **Purpose/role:** Variable output starting with NUL should fail.
- **Key config:** file begins `%00hello`; `--expand-data "{{what}}"`; error `2`.
- **Dependencies/integration:** variable expansion safety.
- **Risks/study notes:** early NUL handling edge.

### `sources/base-system/curl/tests/data/test457`
- **Purpose/role:** Enforce `--max-filesize` on chunked responses.
- **Key config:** chunked body total exceeds `143`; expect `63`.
- **Dependencies/integration:** chunked decoder + incremental size accounting.
- **Risks/study notes:** avoid bypass via absence of `Content-Length`.

### `sources/base-system/curl/tests/data/test458`
- **Purpose/role:** Variable expansion in output filename via `--expand-output`.
- **Key config:** env-derived variable used in output path.
- **Dependencies/integration:** expansion in filesystem targets.
- **Risks/study notes:** path construction correctness and file output side effects.

### `sources/base-system/curl/tests/data/test459`
- **Purpose/role:** Warn on unquoted whitespace in config argument.
- **Key config:** `data = arg with space`; sends only first token and warning.
- **Dependencies/integration:** config parser tokenization and warning channel.
- **Risks/study notes:** backward compatibility vs stricter parsing.

### `sources/base-system/curl/tests/data/test46`
- **Purpose/role:** Cookie parsing/storage with unusual domain (`domain..tld`) and mixed jar inputs.
- **Key config:** `--resolve`, `-b`/`-c`, huge cookie value, session and persistent cookies.
- **Dependencies/integration:** cookie domain rules, jar merge, expiry handling.
- **Risks/study notes:** malformed domain acceptance and large cookie value persistence.

### `sources/base-system/curl/tests/data/test460`
- **Purpose/role:** `--expand-url` without argument should fail.
- **Key config:** command only `--expand-url`; expect `2`.
- **Dependencies/integration:** option argument validation.
- **Risks/study notes:** parser must reject missing required value.

### `sources/base-system/curl/tests/data/test461`
- **Purpose/role:** Disable implicit Host header with lowercase `-H host:`.
- **Key config:** verify request omits `Host`.
- **Dependencies/integration:** case-insensitive special-header override logic.
- **Risks/study notes:** host-header suppression semantics.

### `sources/base-system/curl/tests/data/test462`
- **Purpose/role:** Missing env vars in config variable definitions cause failure.
- **Key config:** `variable %MISSING` and expansion; expect `2`.
- **Dependencies/integration:** env lookup and required-variable enforcement.
- **Risks/study notes:** avoids silent empty substitutions for required vars.

### `sources/base-system/curl/tests/data/test463`
- **Purpose/role:** `-d @file` sanitizes CR/LF/NUL from file data.
- **Key config:** file contains CR and NUL; sent body is normalized stripped form.
- **Dependencies/integration:** form-urlencoded input-file ingestion.
- **Risks/study notes:** binary/text boundary behavior for `-d`.

### `sources/base-system/curl/tests/data/test467`
- **Purpose/role:** Robustness against invalid short option byte.
- **Key config:** command includes backspace byte after valid `-v`; expect `2`.
- **Dependencies/integration:** CLI option decoder and control-char handling.
- **Risks/study notes:** parser hardening against non-printable input.

### `sources/base-system/curl/tests/data/test468`
- **Purpose/role:** Command-line `-w ""` should override config `-w`.
- **Key config:** config sets write-out string; cmdline clears it.
- **Dependencies/integration:** option precedence resolution.
- **Risks/study notes:** prevents duplicate/unexpected write-out output.

### `sources/base-system/curl/tests/data/test469`
- **Purpose/role:** Warn when argument starts with Unicode quote character.
- **Key config:** header arg begins U+201C bytes; expects warning text.
- **Dependencies/integration:** command-line UX diagnostics.
- **Risks/study notes:** helps users detect smart-quote copy/paste errors.

### `sources/base-system/curl/tests/data/test47`
- **Purpose/role:** HTTP/1.0 request mode via `-0`.
- **Key config:** verify request line `HTTP/1.0`.
- **Dependencies/integration:** protocol version selection.
- **Risks/study notes:** compatibility mode for legacy servers.

### `sources/base-system/curl/tests/data/test470`
- **Purpose/role:** Same Unicode quote warning path but read from config file.
- **Key config:** `-K input` containing smart-quoted header.
- **Dependencies/integration:** config parser warning emission.
- **Risks/study notes:** consistent UX across CLI and config sources.

### `sources/base-system/curl/tests/data/test471`
- **Purpose/role:** Reject protocol switch from HTTP/1.x to HTTP/2 mid-connection unexpectedly.
- **Key config:** URL glob requests same connection; second response starts `HTTP/2`.
- **Dependencies/integration:** response protocol-version state checks.
- **Risks/study notes:** protocol desync defense.

### `sources/base-system/curl/tests/data/test472`
- **Purpose/role:** AWS SigV4 with UTF-8 query value canonicalization.
- **Key config:** query contains Japanese character; expected percent-encoded path and signature.
- **Dependencies/integration:** Unicode URL normalization + SigV4.
- **Risks/study notes:** encoding differences can invalidate signatures.

### `sources/base-system/curl/tests/data/test473`
- **Purpose/role:** `--etag-save` should capture ETag from 301 response (chunked + trailer).
- **Key config:** 301 with `ETag: W/"asdf"` and chunked body.
- **Dependencies/integration:** header capture across non-200 responses.
- **Risks/study notes:** ETag persistence shouldn’t depend on final status class.

### `sources/base-system/curl/tests/data/test474`
- **Purpose/role:** `%{urle.scheme}` after HTTP→HTTPS redirect.
- **Key config:** `-L --insecure` and write-out includes redirect count/effective URL/scheme.
- **Dependencies/integration:** effective-URL metadata tracking.
- **Risks/study notes:** scheme reporting correctness after redirect chains.

### `sources/base-system/curl/tests/data/test475`
- **Purpose/role:** FTP ASCII upload line-ending conversion from local format.
- **Key config:** `;type=a` URL and large repeated text.
- **Dependencies/integration:** FTP TYPE A data transformation.
- **Risks/study notes:** platform newline normalization correctness.

### `sources/base-system/curl/tests/data/test476`
- **Purpose/role:** FTP ASCII upload when source already CRLF.
- **Key config:** file pre-CRLF content still normalized as expected upload.
- **Dependencies/integration:** TYPE A conversion idempotence-ish behavior.
- **Risks/study notes:** avoid double-conversion artifacts.

### `sources/base-system/curl/tests/data/test477`
- **Purpose/role:** `--max-filesize` with redirect where first response has larger body.
- **Key config:** initial 301 with body > limit, then small target body.
- **Dependencies/integration:** redirect handling + filesize checks.
- **Risks/study notes:** ensures redirect body handling doesn’t incorrectly fail transfer.

### `sources/base-system/curl/tests/data/test478`
- **Purpose/role:** `.netrc` parsing with multiple matching machine entries.
- **Key config:** conflicting passwords/logins; URL user `debbie@github.com`; proxied request.
- **Dependencies/integration:** netrc precedence and quoting (`"second\r"`).
- **Risks/study notes:** credential selection determinism.

### `sources/base-system/curl/tests/data/test479`
- **Purpose/role:** netrc credentials across redirect to new host with `default` login-only entry.
- **Key config:** `-L` via proxy; expect auth for source host and `bob:` for target host.
- **Dependencies/integration:** redirect auth host-scoping + netrc default handling.
- **Risks/study notes:** avoid leaking source creds to redirected host.

### `sources/base-system/curl/tests/data/test48`
- **Purpose/role:** Interaction of `-d` + `-G` + `-I` yielding HEAD with query params.
- **Key config:** two URLs in one command; connection monitor expects disconnect.
- **Dependencies/integration:** method/query composition logic.
- **Risks/study notes:** method precedence among mixed flags.

### `sources/base-system/curl/tests/data/test480`
- **Purpose/role:** Reject netrc credentials containing CRLF injection for POP3.
- **Key config:** password includes `\r\ncommand`; expect error `26`.
- **Dependencies/integration:** netrc sanitizer and protocol command safety.
- **Risks/study notes:** command-injection defense.

### `sources/base-system/curl/tests/data/test481`
- **Purpose/role:** Reject `--no-clobber` with `--continue-at`.
- **Key config:** existing output file + `-C 1 --no-clobber`; expect `2`.
- **Dependencies/integration:** option conflict checks.
- **Risks/study notes:** prevents ambiguous resume/create semantics.

### `sources/base-system/curl/tests/data/test482`
- **Purpose/role:** Reject `--remove-on-error` with `--continue-at`.
- **Key config:** `-C 1 --remove-on-error`; expect `2`.
- **Dependencies/integration:** option conflict validator.
- **Risks/study notes:** incompatible lifecycle semantics guardrail.

### `sources/base-system/curl/tests/data/test483`
- **Purpose/role:** Cookie expiry parser with odd long-date formats.
- **Key config:** multiple malformed/extended `expires=` variants; verify which persist with future date.
- **Dependencies/integration:** cookie date parser.
- **Risks/study notes:** tolerant parsing boundaries and rejection thresholds.

### `sources/base-system/curl/tests/data/test484`
- **Purpose/role:** `--etag-compare/save` should fail when more than one URL is used.
- **Key config:** URL + `--url` second target; expect `2` with explicit message.
- **Dependencies/integration:** single-URL constraint enforcement.
- **Risks/study notes:** prevents ambiguous ETag file semantics.

### `sources/base-system/curl/tests/data/test485`
- **Purpose/role:** Same multi-URL ETag restriction when URLs appear before options.
- **Key config:** two URLs then `--etag-save`; expect `2`.
- **Dependencies/integration:** argument-order independent validation.
- **Risks/study notes:** parser must catch after full argument scan.

### `sources/base-system/curl/tests/data/test486`
- **Purpose/role:** Redirect + netrc `default` with no login/password should not send auth.
- **Key config:** source host has creds, default blank.
- **Dependencies/integration:** netrc fallback behavior.
- **Risks/study notes:** avoid generating bogus `Authorization` header.

### `sources/base-system/curl/tests/data/test487`
- **Purpose/role:** `64dec` transform failure placeholder behavior.
- **Key config:** invalid base64 in variable expands to `[64dec-fail]` path marker.
- **Dependencies/integration:** transform error substitution policy.
- **Risks/study notes:** non-fatal transform failures should be explicit.

### `sources/base-system/curl/tests/data/test488`
- **Purpose/role:** `--url @-` reads multiple URLs from stdin.
- **Key config:** two lines stdin; `--output-dir`.
- **Dependencies/integration:** URL source reader and multi-transfer creation.
- **Risks/study notes:** newline parsing and per-line URL handling.

### `sources/base-system/curl/tests/data/test489`
- **Purpose/role:** `--url @file` reads multiple URLs from file.
- **Key config:** file with two URLs.
- **Dependencies/integration:** file-backed URL list processing.
- **Risks/study notes:** parity with stdin form (test488).

### `sources/base-system/curl/tests/data/test49`
- **Purpose/role:** Basic `../` redirect path normalization.
- **Key config:** `-L` from nested path.
- **Dependencies/integration:** relative redirect resolver.
- **Risks/study notes:** canonical path merge correctness.

### `sources/base-system/curl/tests/data/test490`
- **Purpose/role:** Globbed upload source list to same URL, two PUTs expected.
- **Key config:** `-T '{file,file}'`.
- **Dependencies/integration:** glob expansion + repeated transfer execution.
- **Risks/study notes:** upload file iteration correctness.

### `sources/base-system/curl/tests/data/test491`
- **Purpose/role:** Globbed PUT where second upload file missing causes partial success then error.
- **Key config:** first file exists, second missing; expect one PUT then error `26`.
- **Dependencies/integration:** per-item failure handling in glob sequence.
- **Risks/study notes:** avoid rollback of completed transfers.

### `sources/base-system/curl/tests/data/test492`
- **Purpose/role:** Cartesian product of globbed URLs and globbed upload files.
- **Key config:** `{one,two}` URL path and `{first,second}` upload files.
- **Dependencies/integration:** glob combinator semantics.
- **Risks/study notes:** ordering and filename mapping to URL suffixes.

### `sources/base-system/curl/tests/data/test493`
- **Purpose/role:** `%{url_effective}` reflects HSTS-upgraded HTTPS URL.
- **Key config:** preload `.hsts.example` and request HTTP over proxy.
- **Dependencies/integration:** HSTS upgrade + write-out info.
- **Risks/study notes:** user-visible URL should match actual upgraded scheme.

### `sources/base-system/curl/tests/data/test494`
- **Purpose/role:** netrc parser should skip `macdef` macro block.
- **Key config:** netrc begins with macro then machine credentials.
- **Dependencies/integration:** netrc lexer compatibility with ftp-style macros.
- **Risks/study notes:** ensure macro text doesn’t corrupt credential parsing.

### `sources/base-system/curl/tests/data/test495`
- **Purpose/role:** URL-embedded credentials with `--netrc-optional` should still be used.
- **Key config:** encoded username `foo%40bar`.
- **Dependencies/integration:** URL auth decode and Basic header generation.
- **Risks/study notes:** credential decoding correctness.

### `sources/base-system/curl/tests/data/test496`
- **Purpose/role:** Parallel upload with missing file errors out.
- **Key config:** `-Z -Tz`; expect `26`.
- **Dependencies/integration:** parallel mode + upload source validation.
- **Risks/study notes:** fast-fail path in parallel setup.

### `sources/base-system/curl/tests/data/test497`
- **Purpose/role:** Reject excessively large aggregated response headers.
- **Key config:** thousands of repeated headers; expect error `56`.
- **Dependencies/integration:** header buffer limit enforcement.
- **Risks/study notes:** memory exhaustion/DoS guard.

### `sources/base-system/curl/tests/data/test498`
- **Purpose/role:** Reject too-large cumulative headers across repeated redirects.
- **Key config:** huge headers on 301 loop with `--max-redirs 400`; expect `56`.
- **Dependencies/integration:** per-redirect accumulation limits.
- **Risks/study notes:** redirect-based memory blowup defense.

### `sources/base-system/curl/tests/data/test499`
- **Purpose/role:** HEAD request handling when server incorrectly sends body.
- **Key config:** `-I`; datacheck expects headers only.
- **Dependencies/integration:** HEAD response consumption semantics.
- **Risks/study notes:** body should not contaminate header-only behavior.

### `sources/base-system/curl/tests/data/test5`
- **Purpose/role:** Basic HTTP over proxy request-target formatting.
- **Key config:** proxied URL with fragment; verify absolute URI without fragment.
- **Dependencies/integration:** proxy mode request line construction.
- **Risks/study notes:** fragment stripping and proxy header defaults.

### `sources/base-system/curl/tests/data/test50`
- **Purpose/role:** Redirect resolution with `../../`.
- **Key config:** `-L` from nested path.
- **Dependencies/integration:** relative URL merge algorithm.
- **Risks/study notes:** directory backtracking logic.

### `sources/base-system/curl/tests/data/test500`
- **Purpose/role:** Custom libtest tool (`lib500`) simple HTTP GET and output file side effect.
- **Key config:** tool writes `%LOGDIR/ip...`.
- **Dependencies/integration:** libtest harness integration, not curl CLI path.
- **Risks/study notes:** verifies sample client linkage/behavior.

### `sources/base-system/curl/tests/data/test501`
- **Purpose/role:** libtest without URL should fail with URL malformat.
- **Key config:** no command URL; expects `3`.
- **Dependencies/integration:** libcurl easy setup validation.
- **Risks/study notes:** mandatory option enforcement in API usage.

### `sources/base-system/curl/tests/data/test502`
- **Purpose/role:** libtest file:// fetch baseline.
- **Key config:** creates local file and fetches through file protocol.
- **Dependencies/integration:** file protocol backend.
- **Risks/study notes:** local file transport path sanity.

### `sources/base-system/curl/tests/data/test503`
- **Purpose/role:** lib multi with proxytunnel and auth in both proxy/user scopes.
- **Key config:** CONNECT with Proxy-Authorization plus target Authorization.
- **Dependencies/integration:** proxy tunnel auth vs end-server auth separation.
- **Risks/study notes:** credential encoding and header scope correctness.

### `sources/base-system/curl/tests/data/test504`
- **Purpose/role:** lib multi failure path: proxy/non-listening endpoint.
- **Key config:** URL and proxy both to no-listen port; expect libtest error `41`.
- **Dependencies/integration:** connection failure handling in multi interface.
- **Risks/study notes:** correct propagation of connect errors.

### `sources/base-system/curl/tests/data/test505`
- **Purpose/role:** FTP upload then rename (`RNFR`/`RNTO`) in libtest.
- **Key config:** upload file and post-transfer rename sequence.
- **Dependencies/integration:** FTP post-quote style operation.
- **Risks/study notes:** command sequencing after successful STOR.

### `sources/base-system/curl/tests/data/test506`
- **Purpose/role:** Shared cookie + DNS cache behavior across multiple easy handles.
- **Key config:** verbose lock/unlock traces and cookie overwrite scenarios.
- **Dependencies/integration:** share API (`CURLSHOPT_*`) and cookie engine.
- **Risks/study notes:** thread-safety style lock discipline and cookie replacement semantics.

### `sources/base-system/curl/tests/data/test507`
- **Purpose/role:** lib multi non-existing host failure.
- **Key config:** `http://non-existing-host...`; expect `6`.
- **Dependencies/integration:** resolver failure path.
- **Risks/study notes:** DNS errors should be deterministic.

### `sources/base-system/curl/tests/data/test508`
- **Purpose/role:** lib HTTP POST via read callback.
- **Key config:** expected posted sentence with fixed content-length.
- **Dependencies/integration:** read callback upload path.
- **Risks/study notes:** callback content length and data lifetime.

### `sources/base-system/curl/tests/data/test509`
- **Purpose/role:** Memory callback initialization in libtest.
- **Key config:** expects stdout marker “Callbacks were invoked!”.
- **Dependencies/integration:** custom allocator hooks.
- **Risks/study notes:** confirms callback plumbing is active.

### `sources/base-system/curl/tests/data/test51`
- **Purpose/role:** Redirect with excessive `../` should clamp to root correctly.
- **Key config:** many parent traversals.
- **Dependencies/integration:** path normalization underflow handling.
- **Risks/study notes:** prevents malformed absolute path construction.

### `sources/base-system/curl/tests/data/test510`
- **Purpose/role:** lib POST callback using chunked transfer encoding.
- **Key config:** chunk sizes and payload segments verified.
- **Dependencies/integration:** chunked request-body sender.
- **Risks/study notes:** correct chunk framing and final zero chunk.

### `sources/base-system/curl/tests/data/test511`
- **Purpose/role:** FTP FILETIME+NOBODY behavior when file missing.
- **Key config:** server returns 550 for MDTM/SIZE; expect `78`.
- **Dependencies/integration:** metadata retrieval before transfer.
- **Risks/study notes:** not-found mapping and command order.

### `sources/base-system/curl/tests/data/test512`
- **Purpose/role:** `curl_easy_duphandle()` basic functional check via libtest.
- **Key config:** simple GET.
- **Dependencies/integration:** easy handle duplication semantics.
- **Risks/study notes:** duplicated option/state correctness.

### `sources/base-system/curl/tests/data/test513`
- **Purpose/role:** POST read callback abort path (`CURL_READFUNC_ABORT`).
- **Key config:** expect error `42`.
- **Dependencies/integration:** callback abort propagation.
- **Risks/study notes:** graceful teardown on callback-driven abort.

### `sources/base-system/curl/tests/data/test514`
- **Purpose/role:** Option override sequence POST->HEAD in libtest.
- **Key config:** final request must be HEAD despite earlier POST setup.
- **Dependencies/integration:** API option precedence.
- **Risks/study notes:** method state transitions.

### `sources/base-system/curl/tests/data/test515`
- **Purpose/role:** POSTFIELDS NULL with size zero yields empty POST body.
- **Key config:** `Content-Length: 0`, form-urlencoded content-type.
- **Dependencies/integration:** POST body setup edge-case.
- **Risks/study notes:** null-pointer handling with explicit zero length.

### `sources/base-system/curl/tests/data/test516`
- **Purpose/role:** HTTPPOST/form API set to NULL should still perform zero-length POST.
- **Key config:** feature `form-api`.
- **Dependencies/integration:** deprecated form API null handling.
- **Risks/study notes:** no crash on null form data.

### `sources/base-system/curl/tests/data/test517`
- **Purpose/role:** `curl_getdate()` unit-style coverage placeholder.
- **Key config:** no protocol exchange; comments explain removed overflow case.
- **Dependencies/integration:** date parser utility.
- **Risks/study notes:** cross-platform `time_t` variance documented.

### `sources/base-system/curl/tests/data/test518`
- **Purpose/role:** GET with many open file descriptors (>FD_SETSIZE).
- **Key config:** `getrlimit` feature with precheck script.
- **Dependencies/integration:** socket/select path resilience.
- **Risks/study notes:** high-FD environment robustness.

### `sources/base-system/curl/tests/data/test519`
- **Purpose/role:** Same URL twice with different user credentials in libtest.
- **Key config:** verifies two Authorization headers differ.
- **Dependencies/integration:** per-transfer auth state in reused handle.
- **Risks/study notes:** auth cache/state contamination.

### `sources/base-system/curl/tests/data/test52`
- **Purpose/role:** Redirect with `./` prefix should stay in same directory.
- **Key config:** `Location: ./%TESTNUMBER0002`.
- **Dependencies/integration:** relative path normalization.
- **Risks/study notes:** dot-segment processing.

### `sources/base-system/curl/tests/data/test520`
- **Purpose/role:** FTP RETR with FILETIME metadata retrieval success.
- **Key config:** server returns MDTM timestamp.
- **Dependencies/integration:** FTP MDTM usage before download.
- **Risks/study notes:** metadata + transfer command ordering.

### `sources/base-system/curl/tests/data/test521`
- **Purpose/role:** FTP directory listing using `CURLOPT_PORT` in libtest.
- **Key config:** URL without explicit port; separate port argument.
- **Dependencies/integration:** port override option in FTP stack.
- **Risks/study notes:** correct host/port combination.

### `sources/base-system/curl/tests/data/test522`
- **Purpose/role:** HTTP GET with `CURLOPT_PORT` override and auth.
- **Key config:** URL host no port + external port param.
- **Dependencies/integration:** port override in HTTP connection + Host header formatting.
- **Risks/study notes:** Host header must include overridden port.

### `sources/base-system/curl/tests/data/test523`
- **Purpose/role:** Proxy + `CURLOPT_PORT` interaction for HTTP absolute-form request.
- **Key config:** URL starts at `:999`, expected proxy request shows adjusted `:19999`.
- **Dependencies/integration:** proxy target URL reconstruction with overridden port.
- **Risks/study notes:** unusual but critical port-mapping behavior.

### `sources/base-system/curl/tests/data/test524`
- **Purpose/role:** FTP upload URL ending with `/` should be rejected as malformed target.
- **Key config:** upload operation without filename; expect `3`.
- **Dependencies/integration:** FTP upload URL validation.
- **Risks/study notes:** prevents ambiguous remote filename behavior.

### `sources/base-system/curl/tests/data/test525`
- **Purpose/role:** FTP active-mode upload via lib multi.
- **Key config:** expects PORT/EPRT + STOR and upload body.
- **Dependencies/integration:** multi interface + active data connection.
- **Risks/study notes:** coordination between control/data sockets.

### `sources/base-system/curl/tests/data/test526`
- **Purpose/role:** Repeated FTP RETR on same connection with multiple handles.
- **Key config:** four RETR operations with one login/CWD.
- **Dependencies/integration:** connection reuse in multi interface.
- **Risks/study notes:** handle isolation vs shared connection state.

### `sources/base-system/curl/tests/data/test527`
- **Purpose/role:** Variant of test526 using fixed `lib526` tool id.
- **Key config:** same protocol expectations.
- **Dependencies/integration:** regression pin for specific libtest implementation.
- **Risks/study notes:** ensures behavior stable across tool variants.

### `sources/base-system/curl/tests/data/test528`
- **Purpose/role:** HTTP equivalent of repeated multi-handle same-resource fetches.
- **Key config:** four GETs to same path.
- **Dependencies/integration:** HTTP connection reuse under multi API.
- **Risks/study notes:** keepalive reuse and request sequencing.

### `sources/base-system/curl/tests/data/test529`
- **Purpose/role:** FTP active upload multi variant focused on cleanup ordering.
- **Key config:** uses `lib525`; same transfer expectations as test525.
- **Dependencies/integration:** multi cleanup lifecycle.
- **Risks/study notes:** resource cleanup race/order regressions.

### `sources/base-system/curl/tests/data/test53`
- **Purpose/role:** Ignore session/junk cookies from input jar with `-j`.
- **Key config:** input jar has malformed/expired session entries; only valid persistent cookie sent.
- **Dependencies/integration:** cookie jar parser + session filtering.
- **Risks/study notes:** robustness against malformed jar lines.

### `sources/base-system/curl/tests/data/test530`
- **Purpose/role:** `multi_socket` callbacks returning error during transfer.
- **Key config:** large HTTP body; no explicit verify content.
- **Dependencies/integration:** socket-action API error propagation.
- **Risks/study notes:** event-loop callback failures must terminate cleanly.

### `sources/base-system/curl/tests/data/test531`
- **Purpose/role:** FTP upload gets `425` on STOR in multi path.
- **Key config:** server command forces STOR failure.
- **Dependencies/integration:** FTP error handling post data-channel setup.
- **Risks/study notes:** partial upload/failure cleanup behavior.

### `sources/base-system/curl/tests/data/test532`
- **Purpose/role:** Repeated FTP RETR with handle resets between transfers.
- **Key config:** same command sequence repeated four times.
- **Dependencies/integration:** `curl_easy_reset`-style reuse patterns.
- **Risks/study notes:** stale option/state after resets.

### `sources/base-system/curl/tests/data/test533`
- **Purpose/role:** Non-existing FTP file fetched twice in multi run.
- **Key config:** server returns SIZE/RETR errors.
- **Dependencies/integration:** repeated failure handling without reconnect storms.
- **Risks/study notes:** error isolation per transfer.

### `sources/base-system/curl/tests/data/test534`
- **Purpose/role:** Mixed outcomes in multi FTP: one non-existing host + one non-existing file.
- **Key config:** first URL DNS fail, second URL FTP-level fail.
- **Dependencies/integration:** multi scheduler handling heterogeneous errors.
- **Risks/study notes:** ensure one failure doesn’t block other transfer execution path.

### `sources/base-system/curl/tests/data/test535`
- **Purpose/role:** Multi HTTP two URLs with FAILONERROR behavior.
- **Key config:** first 404 then second 200 content.
- **Dependencies/integration:** fail-on-error policy with multiple handles.
- **Risks/study notes:** one failing transfer shouldn’t suppress successful peer unexpectedly.

### `sources/base-system/curl/tests/data/test536`
- **Purpose/role:** Validates `CURLINFO_USED_PROXY`.
- **Key config:** one request through proxy, one direct with resolve override.
- **Dependencies/integration:** proxy decision logic + info reporting.
- **Risks/study notes:** diagnostic correctness for routing.

### `sources/base-system/curl/tests/data/test537`
- **Purpose/role:** GET with extremely high FD count open (larger than test518).
- **Key config:** `getrlimit` precheck.
- **Dependencies/integration:** poll/select backend resilience under stress.
- **Risks/study notes:** scaling/resource exhaustion path.

### `sources/base-system/curl/tests/data/test538`
- **Purpose/role:** FTP multi failed login (`PASS` reply 314).
- **Key config:** tool `lib504`; expects test error `41`.
- **Dependencies/integration:** auth failure handling in multi.
- **Risks/study notes:** non-standard reply codes mapping.

### `sources/base-system/curl/tests/data/test539`
- **Purpose/role:** Two FTP fetches using different `CURLOPT_FTP_FILEMETHOD`.
- **Key config:** protocol shows one transfer via CWD+name, another via full path.
- **Dependencies/integration:** FTP path method option behavior.
- **Risks/study notes:** method switching across consecutive transfers.

### `sources/base-system/curl/tests/data/test54`
- **Purpose/role:** Redirect with blank `Location:` should not be followed.
- **Key config:** `-L` with empty location value.
- **Dependencies/integration:** redirect parser validation.
- **Risks/study notes:** avoid undefined follow behavior on empty target.

### `sources/base-system/curl/tests/data/test540`
- **Purpose/role:** Proxy Digest auth with multi API and connection reuse.
- **Key config:** repeated 407 challenge and authenticated retries.
- **Dependencies/integration:** `digest`, `proxy`, `crypto`; proxy-auth cache.
- **Risks/study notes:** re-auth across reused connections.

### `sources/base-system/curl/tests/data/test541`
- **Purpose/role:** FTP upload same file twice without rewind support.
- **Key config:** second STOR occurs with empty upload payload.
- **Dependencies/integration:** upload source rewind semantics.
- **Risks/study notes:** callback/file handle rewind requirements.

### `sources/base-system/curl/tests/data/test542`
- **Purpose/role:** FTP with NOBODY yes and HEADER no.
- **Key config:** verifies only metadata headers from FTP converter path; no RETR.
- **Dependencies/integration:** FTP-to-HTTP-style header behavior in libcurl.
- **Risks/study notes:** ensures no unnecessary data transfer in NOBODY mode.

### `sources/base-system/curl/tests/data/test543`
- **Purpose/role:** `curl_easy_escape` utility behavior snapshot.
- **Key config:** fixed encoded output samples.
- **Dependencies/integration:** URL escape helper API.
- **Risks/study notes:** regression detection for escaping rules.

### `sources/base-system/curl/tests/data/test544`
- **Purpose/role:** HTTP POST using `CURLOPT_COPYPOSTFIELDS`.
- **Key config:** sends 4-byte body `This`.
- **Dependencies/integration:** copied postfield memory ownership semantics.
- **Risks/study notes:** ensures copy path not pointer-lifetime dependent.

### `sources/base-system/curl/tests/data/test545`
- **Purpose/role:** Binary POST with embedded NUL and explicit size.
- **Key config:** 46-byte body with `%00`.
- **Dependencies/integration:** binary-safe POSTFIELDS handling.
- **Risks/study notes:** C-string truncation bugs detection.

### `sources/base-system/curl/tests/data/test546`
- **Purpose/role:** FTP multi: first RETR fails (550), second succeeds.
- **Key config:** server `COUNT` directives enforce fail-once behavior.
- **Dependencies/integration:** retry/next-transfer resilience.
- **Risks/study notes:** sequence-sensitive error recovery.

### `sources/base-system/curl/tests/data/test547`
- **Purpose/role:** Proxy NTLM auth with POST read callback (easy interface style).
- **Key config:** 407->NTLM challenge->final auth; body replay after auth.
- **Dependencies/integration:** `NTLM`, `proxy`, non-SSPI path.
- **Risks/study notes:** request body replay across auth handshake.

### `sources/base-system/curl/tests/data/test548`
- **Purpose/role:** Same as test547 but POST data from `CURLOPT_POSTFIELDS`.
- **Key config:** identical auth flow, static post buffer path.
- **Dependencies/integration:** NTLM + POSTFIELDS replay semantics.
- **Risks/study notes:** parity between callback and static-buffer upload paths.

### `sources/base-system/curl/tests/data/test549`
- **Purpose/role:** FTP over HTTP proxy with `CURLOPT_PROXY_TRANSFER_MODE`.
- **Key config:** proxy request uses `ftp://...;type=i` absolute URL.
- **Dependencies/integration:** FTP-over-HTTP proxy translation.
- **Risks/study notes:** transfer mode mapping into proxied URL.

### `sources/base-system/curl/tests/data/test55`
- **Purpose/role:** Redirect follow when location is relative filename from root path.
- **Key config:** `Location: %TESTNUMBER0002`.
- **Dependencies/integration:** same-directory redirect resolution.
- **Risks/study notes:** baseline relative-location behavior.

### `sources/base-system/curl/tests/data/test550`
- **Purpose/role:** FTP over HTTP proxy with proxy-transfer mode in ASCII.
- **Key config:** expected proxied URL `;type=a`.
- **Dependencies/integration:** ASCII mode propagation to proxy request URL.
- **Risks/study notes:** transfer type mismatch bugs.

### `sources/base-system/curl/tests/data/test551`
- **Purpose/role:** Proxy Digest auth with POST callback and very long nonce.
- **Key config:** 400-char nonce challenge, authenticated second POST.
- **Dependencies/integration:** digest parser/hash with large nonce.
- **Risks/study notes:** buffer-size and hashing stability with oversized nonce.

### `sources/base-system/curl/tests/data/test552`
- **Purpose/role:** Proxy Digest auth with 70KB POST requiring rewind callback.
- **Key config:** verifies `CURLIOCMD_RESTARTREAD` usage; two full large POSTs.
- **Dependencies/integration:** IOCTL rewind callback + digest auth replay.
- **Risks/study notes:** large-body replay correctness and memory pressure.

### `sources/base-system/curl/tests/data/test553`
- **Purpose/role:** Huge request headers plus callback-based POST body.
- **Key config:** eight 5000-byte headers + 40960-byte body.
- **Dependencies/integration:** outbound header/body buffering limits.
- **Risks/study notes:** large request construction robustness.

### `sources/base-system/curl/tests/data/test554`
- **Purpose/role:** multipart formpost in lib API with callback file part; run twice with different names.
- **Key config:** boundary stripped in verify; two POST bodies compared.
- **Dependencies/integration:** form-api multipart builder + callback inputs.
- **Risks/study notes:** boundary generation, filename quoting, repeated transfer consistency.

### `sources/base-system/curl/tests/data/test555`
- **Purpose/role:** Multi-interface duplicate of NTLM proxy POST callback flow (test547).
- **Key config:** same three POST phases and auth headers.
- **Dependencies/integration:** NTLM auth path under multi API.
- **Risks/study notes:** ensures easy vs multi behavioral parity.

### `sources/base-system/curl/tests/data/test556`
- **Purpose/role:** Low-level send/recv HTTP behavior with custom Host override in libtest.
- **Key config:** request uses `Host: ninja`.
- **Dependencies/integration:** raw request customization.
- **Risks/study notes:** direct header control path sanity.

### `sources/base-system/curl/tests/data/test557`
- **Purpose/role:** `curl_mprintf()` unit coverage summary.
- **Key config:** stdout lists numeric/string/float/hex test groups.
- **Dependencies/integration:** internal printf implementation.
- **Risks/study notes:** format correctness across integer widths.

### `sources/base-system/curl/tests/data/test558`
- **Purpose/role:** Memory tracking instrumentation smoke test.
- **Key config:** verifies memdump contains alloc/free/realloc entries.
- **Dependencies/integration:** `TrackMemory` build + hooks.
- **Risks/study notes:** instrumentation drift can hide leaks in CI.

### `sources/base-system/curl/tests/data/test559`
- **Purpose/role:** tiny `CURLOPT_BUFFERSIZE` robustness.
- **Key config:** small receive buffer with large headers/body.
- **Dependencies/integration:** receive loop chunking behavior.
- **Risks/study notes:** small-buffer corner cases and performance path.

### `sources/base-system/curl/tests/data/test56`
- **Purpose/role:** Huge User-Agent from config stdin with chunked POST.
- **Key config:** `-K -`, `Transfer-Encoding: chunked`, 99,999-char UA.
- **Dependencies/integration:** config-from-stdin + chunked upload + large header.
- **Risks/study notes:** stress test for parser and header memory.

### `sources/base-system/curl/tests/data/test560`
- **Purpose/role:** Basic HTTPS GET using lib multi interface.
- **Key config:** SSL feature and standard GET verify.
- **Dependencies/integration:** multi + TLS handshake path.
- **Risks/study notes:** baseline for secure transfer in multi mode.

### `sources/base-system/curl/tests/data/test561`
- **Purpose/role:** FTP proxy transfer mode with explicit URL `type=i` and ASCII mode parameter.
- **Key config:** expects proxied request remains `type=i`.
- **Dependencies/integration:** precedence between URL type and transfer-mode option.
- **Risks/study notes:** resolves conflicting transfer type inputs.

### `sources/base-system/curl/tests/data/test562`
- **Purpose/role:** FTP type=A URL with `CURLOPT_PORT` override.
- **Key config:** URL has port 23456 but runtime port argument uses `%FTPPORT`.
- **Dependencies/integration:** URL vs option port precedence and TYPE A.
- **Risks/study notes:** correct endpoint/transfer-type selection.

### `sources/base-system/curl/tests/data/test563`
- **Purpose/role:** Same as test562 but with proxy enabled.
- **Key config:** `ftp_proxy` env; expected proxied GET uses overridden FTP port.
- **Dependencies/integration:** FTP-over-proxy with port override.
- **Risks/study notes:** compounded precedence rules (URL, CURLOPT_PORT, proxy).

### `sources/base-system/curl/tests/data/test564`
- **Purpose/role:** FTP RETR via SOCKS4 proxy in multi interface.
- **Key config:** server set includes `socks4`; verifies normal FTP command sequence.
- **Dependencies/integration:** SOCKS proxy transport in multi flow.
- **Risks/study notes:** proxy traversal correctness for FTP data/control channels.

### `sources/base-system/curl/tests/data/test565`
- **Purpose/role:** Chunked POST callback with Digest auth and 100-continue interaction.
- **Key config:** first unauthenticated POST sends empty chunked body, second authenticated sends chunks.
- **Dependencies/integration:** digest auth retry + chunked upload state.
- **Risks/study notes:** replay semantics around 401 after interim `100 Continue`.

### `sources/base-system/curl/tests/data/test566`
- **Purpose/role:** `CURLINFO_CONTENT_LENGTH_DOWNLOAD` when transfer size is zero.
- **Key config:** output file expected `CL 0`.
- **Dependencies/integration:** info API for content length.
- **Risks/study notes:** distinguish unknown length vs zero length.

### `sources/base-system/curl/tests/data/test567`
- **Purpose/role:** RTSP OPTIONS baseline in libtest.
- **Key config:** request includes `CSeq`, custom `User-Agent`, test header.
- **Dependencies/integration:** RTSP method dispatch.
- **Risks/study notes:** protocol formatting correctness.

### `sources/base-system/curl/tests/data/test568`
- **Purpose/role:** RTSP ANNOUNCE and DESCRIBE flows (PUT/POST-style announce usage).
- **Key config:** multiple RTSP methods and SDP body handling.
- **Dependencies/integration:** RTSP request body and sequencing logic.
- **Risks/study notes:** CSeq progression and content-type/body management.

### `sources/base-system/curl/tests/data/test569`
- **Purpose/role:** RTSP Session header parsing edge cases.
- **Key config:** unusual session IDs, extra spaces, parameters, single-char ID.
- **Dependencies/integration:** RTSP session-state extractor.
- **Risks/study notes:** robust token extraction before `;` params.

### `sources/base-system/curl/tests/data/test57`
- **Purpose/role:** `%{content_type}` write-out should trim trailing spaces in header value.
- **Key config:** content-type ends with repeated spaces.
- **Dependencies/integration:** response header value normalization for write-out.
- **Risks/study notes:** user-visible metadata cleanliness.

### `sources/base-system/curl/tests/data/test570`
- **Purpose/role:** RTSP mismatch checks for CSeq and Session.
- **Key config:** server intentionally returns mismatching CSeq/session values.
- **Dependencies/integration:** RTSP response validation vs request state.
- **Risks/study notes:** protocol desync detection robustness.

### `sources/base-system/curl/tests/data/test571`
- **Purpose/role:** RTSP interleaved RTP robustness with malformed/evil payload framing.
- **Key config:** mixed RTP packets around RTSP responses, deliberate size/payload corruption markers.
- **Dependencies/integration:** RTSP/RTP demuxer.
- **Risks/study notes:** parser hardening against framing corruption and `$` payload confusion.

### `sources/base-system/curl/tests/data/test572`
- **Purpose/role:** RTSP `GET_PARAMETER` variants: with body, heartbeat (empty), and query list.
- **Key config:** setup session then three GET_PARAMETER calls plus OPTIONS.
- **Dependencies/integration:** RTSP method handling + session continuity.
- **Risks/study notes:** correct content-length/content-type behavior for parameter payloads.

