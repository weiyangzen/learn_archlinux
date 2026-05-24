# Research: sources/base-system/curl/tests/data/test591

Source group: `group-001386-47b9db77e13e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `test573`
- **Purpose:** HTTP/multi regression for connect-time tracking (`flaky` tagged).
- **Key symbols/config:** `lib%TESTNUMBER`, simple GET, `Connection: close`, fixed `Content-Length: 6`.
- **Deps/integration/risk/study:** Exercises multi timing path in libtest harness; flakiness suggests scheduler/timer sensitivity.

### `test574`
- **Purpose:** FTP wildcard download twice in one run; validates LIST parser + repeated perform.
- **Key symbols/config:** `wildcardmatch`, `ftplistparser`, URL `UNIX/*.txt`, expects no `SIZE`, repeated `LIST`/`RETR` sequence.
- **Deps/integration/risk/study:** Depends on simulated FTP LIST format; catches state leakage between performs and fnmatch behavior.

### `test575`
- **Purpose:** FTP wildcard with duplicated handle and multi interface.
- **Key symbols/config:** `dup_handle`, `multi`, wildcard `*`, protocol shows two runs plus duplicated handle run.
- **Deps/integration/risk/study:** Memory/handle-lifecycle stress (`Allocations: 1500`); good target for leak/regression audits.

### `test576`
- **Purpose:** FTP wildcard parser correctness and callback-driven skipping/inspection.
- **Key symbols/config:** `CURLOPT_FNMATCH_FUNCTION`, detailed stdout of permissions/types/symlinks.
- **Deps/integration/risk/study:** Heavy reliance on Unix LIST parser edge cases (`S/s/t` bits, symlinks, dot entries); parser regressions are high-risk.

### `test577`
- **Purpose:** RTSP parser rejects malformed version token.
- **Key symbols/config:** server responds `RTSP/1.1234567`; expects `CURLE_WEIRD_SERVER_REPLY (8)`.
- **Deps/integration/risk/study:** Protects RTSP status-line validation path.

### `test578`
- **Purpose:** Small HTTP POST with progress callback under initial-post-size threshold.
- **Key symbols/config:** log file expects `PASSED, UL data matched data size`.
- **Deps/integration/risk/study:** Verifies progress accounting for buffered/small uploads.

### `test579`
- **Purpose:** Chunked POST + Digest auth with 100-continue and progress callbacks.
- **Key symbols/config:** 100→401→200 flow, feature gates `crypto`/`digest`, progress log checks two upload phases.
- **Deps/integration/risk/study:** Auth retry + upload replay correctness; sensitive to callback order.

### `test58`
- **Purpose:** HTTP PUT from file with bracket characters in filename.
- **Key symbols/config:** `-T %LOGDIR/%TESTNUMBERte[]st.txt -g`; expects encoded path `%5B%5D`.
- **Deps/integration/risk/study:** URL globbing disable + path escaping interaction.

### `test580`
- **Purpose:** Multi HTTP handling of duplicate `Location` headers.
- **Key symbols/config:** two `Location:` lines in 302; expects error `8`.
- **Deps/integration/risk/study:** Redirect parser hard-fail behavior for ambiguous headers.

### `test581`
- **Purpose:** Multi HTTP handling of duplicate `Content-Type` headers in 200.
- **Key symbols/config:** two `Content-Type:` values; no error expected.
- **Deps/integration/risk/study:** Confirms tolerated duplicates for non-redirect semantic headers.

### `test582`
- **Purpose:** SFTP upload via multi interface.
- **Key symbols/config:** public/private key auth, upload file content verification.
- **Deps/integration/risk/study:** SSH backend + multi state machine integration.

### `test583`
- **Purpose:** SFTP multi with early handle removal race.
- **Key symbols/config:** uses `localhost` to force quick resolver return; expects success.
- **Deps/integration/risk/study:** Targets remove-handle timing bug in `curl_multi_perform`.

### `test584`
- **Purpose:** MIME POST set then cleared (`CURLOPT_MIMEPOST=NULL`).
- **Key symbols/config:** first request multipart body, second request `Content-Length: 0`.
- **Deps/integration/risk/study:** Option-reset semantics and stale MIME pointer safety.

### `test585`
- **Purpose:** Socket open/close callbacks in HTTP multi flow.
- **Key symbols/config:** `CURLOPT_OPENSOCKETFUNCTION`, `CURLOPT_CLOSESOCKETFUNCTION`, counters in datacheck.
- **Deps/integration/risk/study:** Callback lifecycle correctness around connection setup/teardown.

### `test586`
- **Purpose:** FTP transfer with socket callbacks (active/passive interactions).
- **Key symbols/config:** open/close counters show two sockets (control + data), `SIZE`/`RETR`.
- **Deps/integration/risk/study:** Ensures callback pairing under FTP dual-connection model.

### `test587`
- **Purpose:** Multipart form read-callback abort behavior.
- **Key symbols/config:** feature `form-api`; expects `CURLE_ABORTED_BY_CALLBACK (42)`.
- **Deps/integration/risk/study:** Abort propagation and cleanup robustness (flaky tagged).

### `test588`
- **Purpose:** FTP upload fallback from EPRT refusal to PORT in multi path.
- **Key symbols/config:** servercmd `REPLY EPRT 500`; protocol expects `EPRT` then `PORT` then `STOR`.
- **Deps/integration/risk/study:** Active FTP fallback logic and command sequencing.

### `test589`
- **Purpose:** HTTP MIME POST explicitly NULL from start.
- **Key symbols/config:** expects plain POST with `Content-Length: 0`.
- **Deps/integration/risk/study:** Confirms no phantom multipart headers/body.

### `test59`
- **Purpose:** URL parsing when query appears without explicit path.
- **Key symbols/config:** `"http://host:port?mooo/%TESTNUMBER"` should send `GET /?mooo/...`.
- **Deps/integration/risk/study:** Path/query splitter correctness.

### `test590`
- **Purpose:** Proxy auth negotiation when proxy offers Negotiate + NTLM; client should use NTLM.
- **Key symbols/config:** three GETs with NTLM type1/type3 tokens.
- **Deps/integration/risk/study:** Proxy auth scheme selection and handshake replay.

### `test591`
- **Purpose:** FTP multi upload with no data connection + 425 after EPRT refusal.
- **Key symbols/config:** `NODATACONN425`, expects `CURLE_FTP_ACCEPT_FAILED (10)`.
- **Deps/integration/risk/study:** Timeout/accept-failure handling in active mode.

### `test592`
- **Purpose:** Same as 591 but `NODATACONN421`.
- **Key symbols/config:** expects error `10`.
- **Deps/integration/risk/study:** Behavior when server closes session-class with 421.

### `test593`
- **Purpose:** No data conn with 150-like progression edge case.
- **Key symbols/config:** `NODATACONN150`, expected error `12`.
- **Deps/integration/risk/study:** Distinguishes timeout vs weird reply vs accept failures.

### `test594`
- **Purpose:** No data conn and no positive preliminary reply.
- **Key symbols/config:** `NODATACONN`, expected timeout `28`.
- **Deps/integration/risk/study:** Multi timeout plumbing (`curl_multi_timeout`) validation.

### `test595`
- **Purpose:** Passive FTP variant of open/close callback verification.
- **Key symbols/config:** expected two opens/two closes around `EPSV` data conn.
- **Deps/integration/risk/study:** Callback order stability.

### `test596`
- **Purpose:** Active FTP variant of close callback behavior.
- **Key symbols/config:** uses `activeftp`, strips dynamic `EPRT` address.
- **Deps/integration/risk/study:** Active data socket closure timing differences.

### `test597`
- **Purpose:** FTP `CONNECT_ONLY` option.
- **Key symbols/config:** protocol stops after login/PWD.
- **Deps/integration/risk/study:** Ensures no transfer commands in connect-only mode.

### `test598`
- **Purpose:** `curl_easy_reset` clears referer/cookie/user-agent customizations.
- **Key symbols/config:** first GET has custom UA+Referer+Cookie; second GET minimal.
- **Deps/integration/risk/study:** Reset semantics for string options and cookie engine state.

### `test599`
- **Purpose:** Redirect to larger chunked response; progress callback should not reuse old size.
- **Key symbols/config:** 302 then chunked 200; log expects `CL -1`.
- **Deps/integration/risk/study:** Content-length accounting across redirects/chunked transitions.

### `test6`
- **Purpose:** Basic cookie send from multiple `-b` inputs.
- **Key symbols/config:** merged `Cookie:` header formatting with semicolon spacing.
- **Deps/integration/risk/study:** CLI cookie parser/concatenation behavior.

### `test60`
- **Purpose:** PUT stdin with conflicting `Content-Length` header triggers chunked transfer.
- **Key symbols/config:** explicit `-H "Content-Length: 1"` + `Transfer-Encoding: chunked`.
- **Deps/integration/risk/study:** Header conflict handling and body framing correctness.

### `test600`
- **Purpose:** Basic SFTP file retrieval.
- **Key symbols/config:** key-based auth, `--insecure`.
- **Deps/integration/risk/study:** Baseline SSH transfer sanity check.

### `test601`
- **Purpose:** Basic SCP file retrieval.
- **Key symbols/config:** key-based auth, `--insecure`.
- **Deps/integration/risk/study:** Baseline SCP transport sanity.

### `test602`
- **Purpose:** SFTP upload (`put`).
- **Key symbols/config:** `-T` upload and `<upload>` verify.
- **Deps/integration/risk/study:** Upload pipeline and remote write success.

### `test603`
- **Purpose:** SCP upload.
- **Key symbols/config:** `-T` to SCP URL.
- **Deps/integration/risk/study:** SCP write-path behavior.

### `test604`
- **Purpose:** SFTP nonexistent file retrieval failure.
- **Key symbols/config:** expects `78`.
- **Deps/integration/risk/study:** Remote file-not-found error mapping.

### `test605`
- **Purpose:** SCP nonexistent file retrieval failure.
- **Key symbols/config:** expects `78`.
- **Deps/integration/risk/study:** SCP missing-path mapping consistency.

### `test606`
- **Purpose:** SFTP invalid user login.
- **Key symbols/config:** expects `67`.
- **Deps/integration/risk/study:** Auth failure classification.

### `test607`
- **Purpose:** SCP invalid user login.
- **Key symbols/config:** expects `67`.
- **Deps/integration/risk/study:** Cross-protocol auth error parity.

### `test608`
- **Purpose:** SFTP post-quote rename success path.
- **Key symbols/config:** `-Q "-rename ..."` plus postcheck script to restore file.
- **Deps/integration/risk/study:** Quote command execution ordering and test cleanup integrity.

### `test609`
- **Purpose:** SFTP post-quote mkdir failure.
- **Key symbols/config:** `-Q "-mkdir <file path>"`, expects `21`.
- **Deps/integration/risk/study:** Quote failure propagation to overall transfer.

### `test61`
- **Purpose:** Cookie acceptance/filtering with custom Host and httponly/domain rules.
- **Key symbols/config:** multiple `Set-Cookie` variants; jar should keep only valid scoped cookies.
- **Deps/integration/risk/study:** Cookie domain/path/security validation (supercookie rejection).

### `test610`
- **Purpose:** SFTP post-quote rmdir.
- **Key symbols/config:** precheck creates dir; quote `-rmdir`; postcheck ensures gone.
- **Deps/integration/risk/study:** Remote directory command semantics.

### `test611`
- **Purpose:** SFTP post-quote rename directory.
- **Key symbols/config:** precheck mkdir; rename dir; postcheck rmdir renamed path.
- **Deps/integration/risk/study:** Directory rename support and cleanup.

### `test612`
- **Purpose:** SFTP upload then post-quote remove uploaded file.
- **Key symbols/config:** `-T` + `-Q "-rm ..."`, postcheck `gone`.
- **Deps/integration/risk/study:** Post-quote execution after transfer completion.

### `test613`
- **Purpose:** SFTP directory listing retrieval.
- **Key symbols/config:** pre/post Perl script normalizes output; datacheck uses masked permission/time fields.
- **Deps/integration/risk/study:** Server-dependent listing format handling.

### `test614`
- **Purpose:** SFTP pre-quote chmod before directory retrieval.
- **Key symbols/config:** `-Q "chmod 444 ..."` then list/validate.
- **Deps/integration/risk/study:** Pre-transfer quote timing and permission change effects.

### `test615`
- **Purpose:** SFTP upload to read-only target should fail.
- **Key symbols/config:** prepared dir has read-only file; expects error `9`.
- **Deps/integration/risk/study:** Remote write-denied mapping.

### `test616`
- **Purpose:** SFTP retrieval of zero-length file.
- **Key symbols/config:** server `<data sendzero="yes">`.
- **Deps/integration/risk/study:** EOF/empty-file handling.

### `test617`
- **Purpose:** SCP retrieval of zero-length file.
- **Key symbols/config:** `sendzero`.
- **Deps/integration/risk/study:** SCP empty-file correctness.

### `test618`
- **Purpose:** Sequential retrieval of two SFTP URLs in one invocation.
- **Key symbols/config:** two URLs in command; stdout concatenation expected.
- **Deps/integration/risk/study:** Multi-URL CLI iteration state isolation.

### `test619`
- **Purpose:** Sequential retrieval of two SCP URLs.
- **Key symbols/config:** same pattern as 618 for SCP.
- **Deps/integration/risk/study:** Cross-URL state cleanup.

### `test62`
- **Purpose:** Sending cookies from jar with custom Host over multiple requests.
- **Key symbols/config:** jar contains mixed valid/invalid cookies; only matching domain/path sent.
- **Deps/integration/risk/study:** Host override + cookie matching logic.

### `test620`
- **Purpose:** Missing SFTP file followed by valid file in same command.
- **Key symbols/config:** first URL fails, second succeeds; stdout should include good file.
- **Deps/integration/risk/study:** Continue-on-next-URL behavior after per-URL failure.

### `test621`
- **Purpose:** Same as 620 for SCP.
- **Key symbols/config:** missing then valid SCP URL.
- **Deps/integration/risk/study:** Error isolation across URL list.

### `test622`
- **Purpose:** SFTP upload into nonexistent directory fails.
- **Key symbols/config:** expects `78`.
- **Deps/integration/risk/study:** Remote path creation absent unless explicitly requested.

### `test623`
- **Purpose:** SCP upload failure to nonexistent directory/file.
- **Key symbols/config:** expects `25`.
- **Deps/integration/risk/study:** SCP-specific failure code mapping differs from SFTP.

### `test624`
- **Purpose:** SFTP upload with `--ftp-create-dirs`.
- **Key symbols/config:** auto-creates remote dir; postcheck moves file and removes dir.
- **Deps/integration/risk/study:** Directory auto-creation semantics on SSH protocols.

### `test625`
- **Purpose:** `--ftp-create-dirs` across two uploads in one run.
- **Key symbols/config:** two target dirs `.a` and `.b`.
- **Deps/integration/risk/study:** Repeated create-dirs behavior without stale state.

### `test626`
- **Purpose:** Invalid SFTP quote command should fail.
- **Key symbols/config:** `-Q "invalid-command foo bar"`, error `21`.
- **Deps/integration/risk/study:** Quote parser validation and command dispatch errors.

### `test627`
- **Purpose:** SFTP `NOBODY` (`-I`) with quote remove command.
- **Key symbols/config:** quote `rm` sent without body transfer.
- **Deps/integration/risk/study:** Command-only session path; note postcheck path text appears inconsistent (`test%TESTNUMBER.txt`).

### `test628`
- **Purpose:** SFTP invalid password-auth login.
- **Key symbols/config:** no key, `-u not-a-valid-user:`; expects `67`.
- **Deps/integration/risk/study:** Password auth failure mapping.

### `test629`
- **Purpose:** SCP invalid password-auth login.
- **Key symbols/config:** expects `67`.
- **Deps/integration/risk/study:** Auth error consistency.

### `test63`
- **Purpose:** Proxy auth credentials read from `http_proxy` env.
- **Key symbols/config:** `http_proxy=http://fake:user@host:port`; expects `Proxy-Authorization: Basic`.
- **Deps/integration/risk/study:** Env var parser and proxy auth injection.

### `test630`
- **Purpose:** SFTP host key pin mismatch.
- **Key symbols/config:** `--hostpubmd5` wrong hash; expects `60`.
- **Deps/integration/risk/study:** Host key verification failure handling.

### `test631`
- **Purpose:** SCP host key pin mismatch.
- **Key symbols/config:** wrong `--hostpubmd5`; error `60`.
- **Deps/integration/risk/study:** SCP pinning path parity.

### `test632`
- **Purpose:** Reject syntactically invalid host key hash input.
- **Key symbols/config:** `--hostpubmd5 00`; expects argument error `2`.
- **Deps/integration/risk/study:** Client-side validation before network connect.

### `test633`
- **Purpose:** SFTP ranged retrieval (`5-9`).
- **Key symbols/config:** `-r 5-9`.
- **Deps/integration/risk/study:** Byte-range mapping to SSH file offsets.

### `test634`
- **Purpose:** SFTP range past EOF (`5-99`).
- **Key symbols/config:** no explicit error; should truncate to available bytes.
- **Deps/integration/risk/study:** EOF clipping behavior.

### `test635`
- **Purpose:** SFTP suffix range (`-9`).
- **Key symbols/config:** relative-from-end range.
- **Deps/integration/risk/study:** Negative offset interpretation.

### `test636`
- **Purpose:** SFTP open-ended range (`5-`).
- **Key symbols/config:** range to EOF.
- **Deps/integration/risk/study:** Start-offset only handling.

### `test637`
- **Purpose:** Invalid SFTP range should fail.
- **Key symbols/config:** `-r 99-` on shorter file; expects `33`.
- **Deps/integration/risk/study:** Range unsatisfiable detection.

### `test638`
- **Purpose:** SFTP post-quote with `-*` accept-fail prefix, command succeeds.
- **Key symbols/config:** `-Q "-*rename ..."` and postcheck cleanup.
- **Deps/integration/risk/study:** `*` failure-tolerant quote semantics.

### `test639`
- **Purpose:** Same accept-fail quote, but rename source missing.
- **Key symbols/config:** still expected overall success; postcheck removes original dir.
- **Deps/integration/risk/study:** Confirms tolerated quote failure does not fail transfer.

### `test64`
- **Purpose:** HTTP Digest auth with tricky quoted URL path ending in `"`.
- **Key symbols/config:** URL includes trailing quote; digest `uri` escaped as `/%TESTNUMBER\"`.
- **Deps/integration/risk/study:** Digest canonical URI quoting edge case.

### `test640`
- **Purpose:** SFTP `--head`/NOBODY retrieval behavior.
- **Key symbols/config:** `--head` against file URL.
- **Deps/integration/risk/study:** Metadata-only request handling over SFTP.

### `test641`
- **Purpose:** SCP `--head` behavior.
- **Key symbols/config:** `--head` with SCP URL.
- **Deps/integration/risk/study:** NOBODY semantics for SCP backend.

### `test642`
- **Purpose:** SFTP retrieval with SSH compression enabled.
- **Key symbols/config:** `--compressed-ssh`.
- **Deps/integration/risk/study:** Compression negotiation path.

### `test643`
- **Purpose:** MIME multipart POST with callback-provided file part; two variants.
- **Key symbols/config:** two requests, boundary normalization via `strippart`, content-lengths differ.
- **Deps/integration/risk/study:** Multipart builder correctness for callback/read-part naming with spaces.

### `test644`
- **Purpose:** `--xattr` metadata writing across redirect.
- **Key symbols/config:** `CURL_FAKE_XATTR=1`, `-L`, expects origin URL + final MIME in stdout simulation.
- **Deps/integration/risk/study:** Redirect provenance + extended-attribute metadata logic.

### `test645`
- **Purpose:** Chunked MIME POST with callback/file parts (two variants).
- **Key symbols/config:** `Transfer-Encoding: chunked`, many chunk-size boundaries expected.
- **Deps/integration/risk/study:** Chunk encoder + MIME state machine interaction.

### `test646`
- **Purpose:** SMTP multipart email via MIME API (nested multipart + attachment + headers from file).
- **Key symbols/config:** `-F` MIME grammar, header file folding/comments handling, SMTP dialogue `EHLO/MAIL/RCPT/DATA`.
- **Deps/integration/risk/study:** MIME composition fidelity, header folding normalization, attachment metadata.

### `test647`
- **Purpose:** IMAP APPEND of multipart message via MIME API.
- **Key symbols/config:** IMAP commands `CAPABILITY/LOGIN/APPEND/LOGOUT`, literal size check `{940}`.
- **Deps/integration/risk/study:** MIME-to-IMAP upload framing and byte-count sensitivity.

### `test648`
- **Purpose:** SMTP multipart with transfer encoders (`quoted-printable`, `base64`).
- **Key symbols/config:** inline quoted-printable wrapping and base64 attachment output.
- **Deps/integration/risk/study:** Encoder correctness and line wrapping.

### `test649`
- **Purpose:** SMTP MIME with `7bit` encoder should error on 8-bit data.
- **Key symbols/config:** second part contains non-ASCII byte; expects `26`.
- **Deps/integration/risk/study:** Encoding policy enforcement and early send abort.

### `test65`
- **Purpose:** Digest auth with wrong password (second 401).
- **Key symbols/config:** two-request flow, digest response value expected.
- **Deps/integration/risk/study:** Auth retry then fail behavior.

### `test650`
- **Purpose:** Form API multipart POST followed by redirect re-POST.
- **Key symbols/config:** 301 then second POST reproduces same chunked multipart body incl. stdin/file fields.
- **Deps/integration/risk/study:** Replayability of complex form streams across redirects.

### `test651`
- **Purpose:** `curl_formadd` huge `COPYCONTENTS` payload.
- **Key symbols/config:** massive repeated text; fixed large `Content-Length: 17151`.
- **Deps/integration/risk/study:** Large in-memory form field allocation/copy behavior.

### `test652`
- **Purpose:** SMTP MIME with very large base64-encoded content.
- **Key symbols/config:** huge upload body in attachment.
- **Deps/integration/risk/study:** Streaming encoder performance/memory and line-wrap correctness.

### `test653`
- **Purpose:** Reuse easy handle after MIME part value length changes.
- **Key symbols/config:** first `short value`, second longer value; content-length must update (162→179).
- **Deps/integration/risk/study:** Cached length invalidation on mutable MIME data.

### `test654`
- **Purpose:** Duplicate easy handle containing MIME data.
- **Key symbols/config:** first POST empty, second chunked multipart from duped handle.
- **Deps/integration/risk/study:** Deep-copy semantics for MIME structures and callbacks.

### `test655`
- **Purpose:** Resolver-start callback scenario with one failing host then working host.
- **Key symbols/config:** command includes `http://failthis/...` and good URL; expects overall success.
- **Deps/integration/risk/study:** Per-transfer resolver callback behavior and failure isolation.

### `test656`
- **Purpose:** SFTP with nonexistent private key file.
- **Key symbols/config:** `--key DOES_NOT_EXIST`; expects `67`.
- **Deps/integration/risk/study:** Local credential file errors mapped as login failure.

### `test658`
- **Purpose:** Use `CURLOPT_CURLU` for URL transfer.
- **Key symbols/config:** lib test wrapper; normal GET expected.
- **Deps/integration/risk/study:** New URL API integration parity with string URL option.

### `test659`
- **Purpose:** `CURLOPT_CURLU` with missing path over proxy.
- **Key symbols/config:** expected proxy request line `GET http://www.example.com/`.
- **Deps/integration/risk/study:** Default path normalization when URL object path absent.

### `test66`
- **Purpose:** HTTP/0.9-style body-only response handling when `--http0.9` is set.
- **Key symbols/config:** server sends no headers.
- **Deps/integration/risk/study:** Legacy protocol mode gating.

### `test660`
- **Purpose:** IMAP `CONNECT_ONLY` option.
- **Key symbols/config:** only `A001 CAPABILITY` expected.
- **Deps/integration/risk/study:** No-command transfer semantics.

### `test661`
- **Purpose:** Avoid redundant FTP `CWD` commands across operations.
- **Key symbols/config:** multiple sessions/paths validate path cache behavior.
- **Deps/integration/risk/study:** CWD optimization correctness and invalidation edge cases.

### `test662`
- **Purpose:** Redirect URL with whitespace over HTTP proxy.
- **Key symbols/config:** absolute `Location` with spaces; followlocation should encode spaces as `%20`.
- **Deps/integration/risk/study:** URL normalization in redirect resolver.

### `test663`
- **Purpose:** Fuzz regression (oss-fuzz #17954) with `..` + whitespace + query in redirect URL.
- **Key symbols/config:** expects normalized path/query (`?+yes+no`) over proxy.
- **Deps/integration/risk/study:** Security-relevant URL canonicalization and parser hardening.

### `test664`
- **Purpose:** SFTP with correct host key pin.
- **Key symbols/config:** `--hostpubmd5 %SSHSRVMD5`; expect success.
- **Deps/integration/risk/study:** Positive control for host key verification.

### `test665`
- **Purpose:** SCP with correct host key pin.
- **Key symbols/config:** same as 664 for SCP.
- **Deps/integration/risk/study:** Positive control parity.

### `test666`
- **Purpose:** HTTP MIME POST with huge binary-encoded part.
- **Key symbols/config:** `Content-Transfer-Encoding: binary`, very large body, fixed `Content-Length`.
- **Deps/integration/risk/study:** Large payload streaming and boundary integrity.

### `test667`
- **Purpose:** Chunked MIME POST using single-byte read callback + base64 encoder.
- **Key symbols/config:** tiny chunk granularity in protocol trace.
- **Deps/integration/risk/study:** Encoder buffering with minimal read sizes.

### `test668`
- **Purpose:** MIME POST early end-of-data detection.
- **Key symbols/config:** chunked multipart with callback/file fields; checks framing when callbacks end early.
- **Deps/integration/risk/study:** Premature EOF handling without malformed multipart output.

### `test669`
- **Purpose:** Custom `Content-Type` header with parameter while doing `-F`.
- **Key symbols/config:** preserves `charset=utf-8` and appends boundary.
- **Deps/integration/risk/study:** Header override merge logic for multipart builder.

### `test67`
- **Purpose:** HTTP NTLM auth handshake success.
- **Key symbols/config:** type1 then type3 NTLM Authorization headers.
- **Deps/integration/risk/study:** Core NTLM negotiation flow.

### `test670`
- **Purpose:** MIME read callback pause handling in multi interface.
- **Key symbols/config:** expected complete multipart with field `AB`.
- **Deps/integration/risk/study:** Pause/resume correctness under event-driven multi.

### `test671`
- **Purpose:** Same as 670 in easy interface.
- **Key symbols/config:** uses `lib670`.
- **Deps/integration/risk/study:** Pause semantics parity easy vs multi.

### `test672`
- **Purpose:** Form API read callback pause in multi.
- **Key symbols/config:** form-api feature, multipart output equivalent to 670.
- **Deps/integration/risk/study:** Legacy form stack pause behavior.

### `test673`
- **Purpose:** Form API read callback pause in easy.
- **Key symbols/config:** uses `lib670`.
- **Deps/integration/risk/study:** Easy-mode parity for form pause/resume.

### `test674`
- **Purpose:** Duplicate handle after setting `CURLOPT_CURLU`.
- **Key symbols/config:** two identical GETs expected.
- **Deps/integration/risk/study:** URL object copy semantics in `curl_easy_duphandle`.

### `test675`
- **Purpose:** HTTP connection reuse with different embedded credentials.
- **Key symbols/config:** two URLs user1/user2; each must send matching Basic auth.
- **Deps/integration/risk/study:** Credential isolation on reused connections.

### `test676`
- **Purpose:** Setting `CURLOPT_COOKIEFILE` then clearing with NULL.
- **Key symbols/config:** first request sends cookie from file; second omits.
- **Deps/integration/risk/study:** Cookie engine attach/detach semantics.

### `test677`
- **Purpose:** IMAP CONNECT_ONLY with custom command (`IDLE`) then exit.
- **Key symbols/config:** expects CAPABILITY then `A1 IDLE`.
- **Deps/integration/risk/study:** Low-level socket command path after connect-only.

### `test678`
- **Purpose:** HTTPS trust via `CURLOPT_CAINFO_BLOB`.
- **Key symbols/config:** localhost cert check, custom UA marker.
- **Deps/integration/risk/study:** In-memory CA blob validation + hostname verification.

### `test679`
- **Purpose:** netrc quoted password parsing with escapes/control chars.
- **Key symbols/config:** password string includes spaces and escapes; Basic auth exact byte mapping checked.
- **Deps/integration/risk/study:** netrc lexer robustness and escaping rules.

### `test68`
- **Purpose:** NTLM auth with wrong password (server returns second 401).
- **Key symbols/config:** still sends type1+type3 messages.
- **Deps/integration/risk/study:** Failure path after full NTLM handshake.

### `test680`
- **Purpose:** netrc parse error on missing end quote.
- **Key symbols/config:** malformed password quote; expects `26`.
- **Deps/integration/risk/study:** Input validation and diagnostic path.

### `test681`
- **Purpose:** `--remote-name-all` overridden by `--no-remote-name`.
- **Key symbols/config:** output should go to stdout (`-foo-`), not file.
- **Deps/integration/risk/study:** Option precedence in CLI parser.

### `test682`
- **Purpose:** netrc with multiple logins selects first matching user.
- **Key symbols/config:** URL user `user1`; expect passwd1.
- **Deps/integration/risk/study:** netrc machine/login selection order.

### `test683`
- **Purpose:** netrc with multiple logins selects second when URL user is `user2`.
- **Key symbols/config:** expect passwd2.
- **Deps/integration/risk/study:** User-specific lookup correctness.

### `test684`
- **Purpose:** netrc entry without login.
- **Key symbols/config:** generates auth `:password`.
- **Deps/integration/risk/study:** Default-empty username handling.

### `test685`
- **Purpose:** netrc no-login entry but URL supplies user.
- **Key symbols/config:** choose matching machine entry with no login, combine URL user + netrc password.
- **Deps/integration/risk/study:** Credential merge precedence.

### `test686`
- **Purpose:** Missing URL after `--next` should return CLI error.
- **Key symbols/config:** invalid scheme + `--next`; expect `2`.
- **Deps/integration/risk/study:** Command parser completeness checks.

### `test687`
- **Purpose:** basic `--xattr` with explicit `-o`.
- **Key symbols/config:** fake xattr env outputs creator/mime/origin URL.
- **Deps/integration/risk/study:** xattr metadata wiring on direct output path.

### `test688`
- **Purpose:** basic `--xattr` with `-O --output-dir`.
- **Key symbols/config:** same metadata expectation as 687.
- **Deps/integration/risk/study:** xattr behavior for remote-name output mode.

### `test689`
- **Purpose:** RTSP fuzz crash regression (#12701).
- **Key symbols/config:** malformed RTSP reply and blank version line; expects `CURLE_RTSP_CSEQ_ERROR (85)`.
- **Deps/integration/risk/study:** Parser hardening against malformed server input.

### `test69`
- **Purpose:** `--anyauth` chooses NTLM among offered schemes (Basic, custom, NTLM).
- **Key symbols/config:** initial probe GET then NTLM type1/type3.
- **Deps/integration/risk/study:** Auth negotiation ranking.

### `test690`
- **Purpose:** `-O` when URL path is `/` (trailing slash).
- **Key symbols/config:** output filename defaults to `curl_response`.
- **Deps/integration/risk/study:** Remote-name fallback naming logic.

### `test691`
- **Purpose:** `-O` with path ending slash.
- **Key symbols/config:** output filename should be last path segment (`here`).
- **Deps/integration/risk/study:** Path-based filename extraction.

### `test692`
- **Purpose:** `-JO` with no path and no filename header.
- **Key symbols/config:** still falls back to `curl_response`.
- **Deps/integration/risk/study:** Content-Disposition absence fallback path.

### `test693`
- **Purpose:** `--etag-save` writes ETag while using `--create-dirs`.
- **Key symbols/config:** chunked response with trailer; expected etag file `W/"asdf"`.
- **Deps/integration/risk/study:** Header extraction independent of chunk/trailer complexity.

### `test694`
- **Purpose:** NTLM auth across two HTTP requests; verify auth-used info and no redundant handshake on second URL.
- **Key symbols/config:** first URL does full 401/NTLM dance, second GET plain.
- **Deps/integration/risk/study:** Per-handle auth state reuse boundaries.

### `test695`
- **Purpose:** Reuse MIME part as child part in nested multipart.
- **Key symbols/config:** first simple part, second multipart/mixed containing reused part.
- **Deps/integration/risk/study:** MIME tree ownership and cloning safety.

### `test696`
- **Purpose:** CONNECT_ONLY socket then second `curl_easy_perform`.
- **Key symbols/config:** raw HTTP request/response appears twice in stdout/protocol.
- **Deps/integration/risk/study:** Reusing connected socket and custom IO callbacks.

### `test697`
- **Purpose:** `--netrc` with missing file.
- **Key symbols/config:** expects CLI error `2`.
- **Deps/integration/risk/study:** Local file dependency failure handling.

### `test698`
- **Purpose:** FTP `ACCT` support and connection reuse.
- **Key symbols/config:** server requests account after PASS (`332`), client sends `ACCT one count`.
- **Deps/integration/risk/study:** Login state machine with optional account command.

### `test699`
- **Purpose:** `--config` single-letter option parsing with option clearing interactions.
- **Key symbols/config:** config line `-Lfuhej:you`; verifies Basic auth user/pass applied.
- **Deps/integration/risk/study:** Packed short-option parsing in config files.

### `test7`
- **Purpose:** Cookie parser with header dump (`-D`) output.
- **Key symbols/config:** server sets multiple cookies; verify header dump exactness.
- **Deps/integration/risk/study:** Ensures dump path preserves response headers while cookie parser runs.

### `test70`
- **Purpose:** `--anyauth` between Digest and NTLM; should choose Digest.
- **Key symbols/config:** 401 offers both; second request uses Digest auth header.
- **Deps/integration/risk/study:** Auth preference ordering logic.

### `test700`
- **Purpose:** HTTP over SOCKS4 proxy.
- **Key symbols/config:** `--socks4 host:port`.
- **Deps/integration/risk/study:** Basic SOCKS4 connect + HTTP request path.

### `test701`
- **Purpose:** HTTP over SOCKS5 proxy.
- **Key symbols/config:** `--socks5`.
- **Deps/integration/risk/study:** SOCKS5 negotiation baseline.

### `test702`
- **Purpose:** SOCKS4 backend reports target connect failure.
- **Key symbols/config:** proxy response code `91`; expected curl error `97` (`CURLE_PROXY`).
- **Deps/integration/risk/study:** Proxy-layer error mapping.

### `test703`
- **Purpose:** SOCKS5 backend target connect failure.
- **Key symbols/config:** proxy response code `1`; expected `97`.
- **Deps/integration/risk/study:** SOCKS5 error translation consistency.

### `test704`
- **Purpose:** Non-listening SOCKS4 proxy endpoint.
- **Key symbols/config:** expects `7` (`couldn't connect`).
- **Deps/integration/risk/study:** Network-connect failure before proxy handshake.

### `test705`
- **Purpose:** Non-listening SOCKS5 proxy endpoint.
- **Key symbols/config:** expects `7`.
- **Deps/integration/risk/study:** Same failure path for SOCKS5.

### `test706`
- **Purpose:** FTP PASV LIST through SOCKS4.
- **Key symbols/config:** expects `EPSV` + `LIST`.
- **Deps/integration/risk/study:** FTP control/data via proxy path.

### `test707`
- **Purpose:** FTP PASV LIST through SOCKS5.
- **Key symbols/config:** same command flow as 706.
- **Deps/integration/risk/study:** SOCKS5 + FTP interoperability.

### `test708`
- **Purpose:** SOCKS4 proxy via `all_proxy` env.
- **Key symbols/config:** `all_proxy=socks4://...`.
- **Deps/integration/risk/study:** Env proxy precedence.

### `test709`
- **Purpose:** SOCKS5 proxy via `http_proxy` env for HTTP URL.
- **Key symbols/config:** `http_proxy=socks5://...`.
- **Deps/integration/risk/study:** Scheme dispatch from env var value.

### `test71`
- **Purpose:** `-F` form upload directives in config stdin (`-K -`).
- **Key symbols/config:** multiple form fields + file; empty user-agent override.
- **Deps/integration/risk/study:** Config-file parser for multipart options.

### `test710`
- **Purpose:** SOCKS5 proxy via `--proxy` URL.
- **Key symbols/config:** `--proxy socks5://...`.
- **Deps/integration/risk/study:** CLI proxy URL parsing path.

### `test711`
- **Purpose:** FTP fetch with `all_proxy` set to SOCKS5.
- **Key symbols/config:** expects standard FTP `SIZE/RETR`.
- **Deps/integration/risk/study:** Non-HTTP protocol proxy env support.

### `test712`
- **Purpose:** FTP fetch with explicit `--proxy socks5://`.
- **Key symbols/config:** same FTP flow.
- **Deps/integration/risk/study:** Explicit proxy option for FTP.

### `test713`
- **Purpose:** FTP via SOCKS5 plus `--connect-to`.
- **Key symbols/config:** URL host differs from actual backend target.
- **Deps/integration/risk/study:** Connect remapping coexisting with proxy routing.

### `test714`
- **Purpose:** FTP via HTTP CONNECT tunnel + `--connect-to`.
- **Key symbols/config:** proxytunnel to remapped host; datacheck shows tunnel establishment.
- **Deps/integration/risk/study:** Layered routing (URL host vs connect target vs proxy tunnel).

### `test715`
- **Purpose:** FTP with `--preproxy` SOCKS5 then HTTP proxy tunnel and `--connect-to`.
- **Key symbols/config:** chained proxies (`preproxy` + `proxy`).
- **Deps/integration/risk/study:** Multi-hop proxy orchestration complexity.

### `test716`
- **Purpose:** SOCKS5 username too long should fail locally/proxy auth.
- **Key symbols/config:** 256-char username; expected `97`.
- **Deps/integration/risk/study:** Credential length bounds enforcement.

### `test717`
- **Purpose:** SOCKS5 username/password auth success.
- **Key symbols/config:** servercmd expects method 2, user/pass, backendport forwarding.
- **Deps/integration/risk/study:** Authenticated SOCKS5 handshake correctness.

### `test718`
- **Purpose:** HTTP CONNECT via proxy with 407 Digest challenge then close (no auth provided).
- **Key symbols/config:** proxytunnel request only; expects `7`.
- **Deps/integration/risk/study:** CONNECT failure handling on auth-required close.

### `test719`
- **Purpose:** SOCKS5h with IPv6 numeric destination.
- **Key symbols/config:** SOCKS `atyp 4` expected address bytes.
- **Deps/integration/risk/study:** Remote DNS/addr serialization for IPv6 literals.

### `test72`
- **Purpose:** `--anyauth` with Basic + Digest should choose Digest.
- **Key symbols/config:** second request Digest header only.
- **Deps/integration/risk/study:** Auth ranking preference (Digest over Basic).

### `test720`
- **Purpose:** SOCKS5h with IPv4 numeric destination.
- **Key symbols/config:** SOCKS `atyp 1 => 12.34.56.78`.
- **Deps/integration/risk/study:** Address typing for numeric IPv4 over remote-resolve mode.

### `test721`
- **Purpose:** SOCKS5h with hostname destination.
- **Key symbols/config:** SOCKS `atyp 3` host string expected.
- **Deps/integration/risk/study:** Domain-name forwarding vs local resolve.

### `test722`
- **Purpose:** IPFS URL translation via explicit gateway.
- **Key symbols/config:** `--ipfs-gateway` + `ipfs://CID` maps to `/ipfs/CID`.
- **Deps/integration/risk/study:** New protocol adapter path construction.

### `test723`
- **Purpose:** Malformed `--ipfs-gateway` argument handling.
- **Key symbols/config:** invalid host `nonexisting,local`; expects `43`.
- **Deps/integration/risk/study:** Gateway URL parser validation.

### `test724`
- **Purpose:** IPFS gateway autodetect from `$HOME/.ipfs/gateway`.
- **Key symbols/config:** sets `HOME` to test dir and reads gateway file.
- **Deps/integration/risk/study:** Environment-based discovery precedence.

### `test725`
- **Purpose:** Malformed gateway URL from gateway file.
- **Key symbols/config:** expects `3` (URL malformat).
- **Deps/integration/risk/study:** File-sourced gateway validation path differs from arg path.

### `test726`
- **Purpose:** IPFS with no gateway configured anywhere.
- **Key symbols/config:** `HOME` set to dir without `.ipfs`; expects `37`.
- **Deps/integration/risk/study:** Missing-config error path.

### `test727`
- **Purpose:** IPNS URL translation via explicit gateway.
- **Key symbols/config:** `ipns://...` maps to `/ipns/...`.
- **Deps/integration/risk/study:** IPNS routing parity with IPFS.

### `test728`
- **Purpose:** SOCKS5h redirect to overlong hostname (>255) should fail with clear proxy error.
- **Key symbols/config:** expects `97` and explicit stderr message.
- **Deps/integration/risk/study:** Length checks in SOCKS remote-resolve path; security robustness.

### `test729`
- **Purpose:** SOCKS4(a) with excessively long proxy username.
- **Key symbols/config:** ~1015 char user; expects `97`.
- **Deps/integration/risk/study:** SOCKS4 handshake field length bounds.

### `test73`
- **Purpose:** Cookiejar accepts domain with two dots (`.NOT_DISCLOSED.se`) using custom Host.
- **Key symbols/config:** verifies saved Netscape cookie line.
- **Deps/integration/risk/study:** Domain policy edge rules in cookie engine.

### `test730`
- **Purpose:** IPFS gateway arg that includes path prefix.
- **Key symbols/config:** gateway `/foo/bar` prepended to `/ipfs/CID`.
- **Deps/integration/risk/study:** Path-join normalization.

### `test731`
- **Purpose:** IPFS gateway file containing path prefix.
- **Key symbols/config:** gateway file URL `http://host/%TESTNUMBER`.
- **Deps/integration/risk/study:** File-loaded gateway path handling.

### `test732`
- **Purpose:** IPFS URL with extra path segments.
- **Key symbols/config:** `ipfs://CID/a/b` becomes `/ipfs/CID/a/b`.
- **Deps/integration/risk/study:** Path preservation after CID segment.

### `test733`
- **Purpose:** IPFS URL with path + query.
- **Key symbols/config:** query preserved in translated HTTP GET.
- **Deps/integration/risk/study:** Query encoding passthrough.

### `test734`
- **Purpose:** IPFS URL with gateway path plus URL path/query.
- **Key symbols/config:** combined prefix `/some/path/ipfs/...`.
- **Deps/integration/risk/study:** Multi-segment path/query composition.

### `test735`
- **Purpose:** IPNS with gateway path + URL path/query.
- **Key symbols/config:** `/some/path/ipns/fancy.tld/...`.
- **Deps/integration/risk/study:** IPNS composition parity with IPFS.

### `test736`
- **Purpose:** IPFS gateway autodetect via `IPFS_PATH` (no trailing slash).
- **Key symbols/config:** reads `%LOGDIR/.ipfs/gateway`.
- **Deps/integration/risk/study:** Alternate env var discovery path.

### `test737`
- **Purpose:** Same as 736 with trailing slash in `IPFS_PATH`.
- **Key symbols/config:** `IPFS_PATH=%LOGDIR/.ipfs/`.
- **Deps/integration/risk/study:** Path normalization robustness.

### `test738`
- **Purpose:** `IPFS_PATH` set but no gateway file.
- **Key symbols/config:** expects `37`.
- **Deps/integration/risk/study:** Missing gateway detection in alternate path.

### `test739`
- **Purpose:** Reject malformed gateway URL when it contains query.
- **Key symbols/config:** gateway `.../some/path?biz=baz`; expects `3`.
- **Deps/integration/risk/study:** Gateway URL grammar restrictions.

### `test74`
- **Purpose:** URL globbing with `{}` list and numbered output files.
- **Key symbols/config:** two URLs from glob, output template `#1`.
- **Deps/integration/risk/study:** Globbing expansion + output filename substitution.

### `test740`
- **Purpose:** Multiline gateway file should use first line URL.
- **Key symbols/config:** first line valid URL, extra lines ignored.
- **Deps/integration/risk/study:** File parsing rule: first-line semantics.

### `test741`
- **Purpose:** Multiline gateway file with invalid first line should fail.
- **Key symbols/config:** first line `foo`; expects `3`.
- **Deps/integration/risk/study:** Strict first-line validation.

### `test742`
- **Purpose:** SOCKS5h limits with max-length credentials and max hostname.
- **Key symbols/config:** 255-char user/pass and 254-char hostname; expected success.
- **Deps/integration/risk/study:** Boundary-condition acceptance (off-by-one risk area).

### `test743`
- **Purpose:** `--config` parsing for 127-byte line.
- **Key symbols/config:** config sets `-A` and `data=...`; expected POST body length 118.
- **Deps/integration/risk/study:** Line buffer boundary handling.

### `test744`
- **Purpose:** `--netrc-file` parsing with 127-byte line through proxy tunnel.
- **Key symbols/config:** proxy CONNECT + Basic auth from long password line.
- **Deps/integration/risk/study:** netrc line-length boundary and auth extraction.

### `test745`
- **Purpose:** Source-analysis consistency check script (`typecheck-gcc` vs `curl.h` symbols).
- **Key symbols/config:** runs `%SRCDIR/test745.pl`; expects stdout `OK`.
- **Deps/integration/risk/study:** Build-time API/symbol inventory coherence guard.

### `test746`
- **Purpose:** CLI validation for too-large numeric `-m` value.
- **Key symbols/config:** expects error `2` and specific stderr guidance.
- **Deps/integration/risk/study:** Numeric parsing overflow protection.

### `test747`
- **Purpose:** Enforce maximum HTTP response header count.
- **Key symbols/config:** server emits 5001 tiny headers; expects `100` (“Too many response headers, 5000 is max”).
- **Deps/integration/risk/study:** DoS hardening boundary and allocation cap behavior.

### `test748`
- **Purpose:** `--config` file with help option and no URL should return usage error.
- **Key symbols/config:** config contains `-h all`; expected error `2`.
- **Deps/integration/risk/study:** Config-driven command completeness checks.

### `test749`
- **Purpose:** HTTP CONNECT tunnel failure on proxy `400` response.
- **Key symbols/config:** `--proxytunnel -sS`; stderr “CONNECT tunnel failed, response 400”.
- **Deps/integration/risk/study:** CONNECT error propagation and message quality.

### `test75`
- **Purpose:** URL globbing invalid range detection.
- **Key symbols/config:** URL contains `[2-1]`; expects error `3` with caret diagnostic.
- **Deps/integration/risk/study:** Parser error location reporting.

### `test750`
- **Purpose:** CONNECT proxy returns HTML instead of HTTP status line.
- **Key symbols/config:** expects error `43` “Invalid response header”.
- **Deps/integration/risk/study:** Robust proxy response parser (non-HTTP garbage).

### `test751`
- **Purpose:** Multi API stress: add many easy handles.
- **Key symbols/config:** 1000 handles, memory/alloc limits.
- **Deps/integration/risk/study:** Scalability/leak regression target.

### `test752`
- **Purpose:** `--retry` should not retry when `-f` turns 404 into failure.
- **Key symbols/config:** single GET expected, error `22`.
- **Deps/integration/risk/study:** Retry policy excludes HTTP fail-on-error cases.

### `test753`
- **Purpose:** Easy cleanup without `multi_remove_handle` after FTP early-stop condition.
- **Key symbols/config:** env `CURL_FTP_PWD_STOP=1`; reconnect behavior visible in protocol.
- **Deps/integration/risk/study:** Cleanup robustness when state machine interrupted.

### `test754`
- **Purpose:** FTP quote command timing/prefix semantics (`pre`, `post`, `fail-accept`).
- **Key symbols/config:** `-Q`, `+Q`, `-Q`, `*FAIL`, `+*FAIL HARD`.
- **Deps/integration/risk/study:** Fine-grained quote execution phases and fail-tolerance flags.

### `test755`
- **Purpose:** netrc discovery via `NETRC` environment variable.
- **Key symbols/config:** `--netrc`, proxy mode, auth from file path in env.
- **Deps/integration/risk/study:** Env override for netrc location.

### `test756`
- **Purpose:** Mixed output routing with `--out-null` and `-o -` across multiple URLs.
- **Key symbols/config:** first response discarded, second sent to stdout.
- **Deps/integration/risk/study:** Per-URL output option scoping.

### `test757`
- **Purpose:** Reuse MIME parts as child part using `data_cb`.
- **Key symbols/config:** similar to 695 but callback-based content (`fun-times`).
- **Deps/integration/risk/study:** Callback-backed part reuse ownership rules.

### `test758`
- **Purpose:** HTTPS multi_socket transfer where callbacks return error.
- **Key symbols/config:** multi_socket + OpenSSL feature, large payload.
- **Deps/integration/risk/study:** Event callback error-path robustness under TLS.

### `test759`
- **Purpose:** Globbing parser robustness for malformed brace patterns.
- **Key symbols/config:** inputs like `"{,"`; expects error `3` unmatched brace.
- **Deps/integration/risk/study:** CLI glob parser validation.

### `test76`
- **Purpose:** Parse comma-separated `WWW-Authenticate` header and still choose NTLM with `--anyauth`.
- **Key symbols/config:** single header `Basic, Wild-and-crazy, NTLM`, then NTLM type1/type3 flow.
- **Deps/integration/risk/study:** Header tokenization correctness for auth scheme discovery.



