# Research: sources/base-system/curl/tests/data/test922

Source group: `group-001387-1bbe6f077c96`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/curl/tests/data/test760`
Purpose: CLI parser edge-case (`--next` separator via `-:`) with more options than valid URLs; Key config: malformed scheme `Qttp://...`; Dependencies: curl URL parser/error mapping; Integration: guards command-line/url state machine; Risk/notes: ensures unsupported protocol returns `CURLE_UNSUPPORTED_PROTOCOL (1)`.

### `sources/base-system/curl/tests/data/test761`
Purpose: URL globbing limits; Key config: `%repeat[201 x {a}b]%`; Dependencies: glob parser and position reporting; Integration: defends against excessive `{}` expansions; Risk/notes: validates deterministic `CURLE_URL_MALFORMAT (3)` with position text.

### `sources/base-system/curl/tests/data/test762`
Purpose: `--remote-time` preserves very old HTTP `Last-Modified`; Key config: 1940 timestamp and `-O --output-dir`; Dependencies: HTTP header parser + filesystem `stat`; Integration: checks download metadata write path; Risk/notes: time_t/epoch boundary regression coverage.

### `sources/base-system/curl/tests/data/test763`
Purpose: IDN handling of Unicode hostname collapsing to blank; Key config: zero-width chars via `%hex`; Dependencies: IDN feature (excluding AppleIDN); Integration: URL normalization validation; Risk/notes: rejects invisible-hostname input as malformat (`3`).

### `sources/base-system/curl/tests/data/test764`
Purpose: `-w %header{...:all:sep}` over redirects; Key config: repeated `This:` headers across 301→200; Dependencies: headers-api feature + redirect engine; Integration: write-out header aggregation semantics; Risk/notes: ordering/concatenation must include both hops.

### `sources/base-system/curl/tests/data/test765`
Purpose: same as 764, escape handling in separator containing `}`; Key config: `-{\}-`; Dependencies: write-out format parser escaping; Integration: prevents delimiter parsing bugs; Risk/notes: verifies literal `{}` emission.

### `sources/base-system/curl/tests/data/test766`
Purpose: FTP active mode abort via `CURLOPT_SOCKOPTFUNCTION`; Key config: libtest tool `lib%TESTNUMBER`, EPRT stripping; Dependencies: FTP state machine + callback error propagation; Integration: callback-abort path; Risk/notes: timing-dependent test for `CURLE_ABORTED_BY_CALLBACK (42)`.

### `sources/base-system/curl/tests/data/test767`
Purpose: duplicate `Content-Length` (same value) accepted; Key config: two `Content-Length: 6`; Dependencies: HTTP header coalescing; Integration: RFC-compliant duplicate handling; Risk/notes: memory limits tracked to catch parser bloat.

### `sources/base-system/curl/tests/data/test768`
Purpose: invalid `Content-Length` token rejection; Key config: `6badness` plus second header; Dependencies: numeric parser strictness; Integration: request fails early; Risk/notes: smuggling/ambiguity hardening (`8`).

### `sources/base-system/curl/tests/data/test769`
Purpose: trailing spaces after `Content-Length` number accepted; Key config: repeated spaces; Dependencies: tolerant numeric parse; Integration: interoperability behavior; Risk/notes: avoid over-strict breakage.

### `sources/base-system/curl/tests/data/test77`
Purpose: `-z` date string formatting for `If-Modified-Since`; Key config: `dec 12 12:00:00 1999 GMT`; Dependencies: date parser + HTTP header builder; Integration: conditional GET semantics; Risk/notes: locale/date parsing stability.

### `sources/base-system/curl/tests/data/test770`
Purpose: comma-separated multi-value `Content-Length` handling when equivalent; Key config: `6,06,6` and `6,    6`; Dependencies: list parser normalization; Integration: anti-smuggling compatibility checks; Risk/notes: ensures equivalent list accepted.

### `sources/base-system/curl/tests/data/test771`
Purpose: conflicting duplicate `Content-Length` rejection; Key config: `44` vs `6`; Dependencies: HTTP consistency checks; Integration: transfer abort on ambiguity; Risk/notes: security-critical (`8`).

### `sources/base-system/curl/tests/data/test772`
Purpose: conflicting duplicate `Location` headers fail; Key config: `Location: this` + `that`; Dependencies: redirect header validator; Integration: protects redirect target ambiguity; Risk/notes: returns `8`.

### `sources/base-system/curl/tests/data/test773`
Purpose: duplicate identical `Location` accepted; Key config: same value twice; Dependencies: header dedupe equality logic; Integration: avoid false positives; Risk/notes: must distinguish equal vs conflicting duplicates.

### `sources/base-system/curl/tests/data/test774`
Purpose: recursive `--config` include loop detection; Key config: config file includes itself; Dependencies: config reader recursion guard; Integration: CLI safety; Risk/notes: prevents infinite recursion (`2`).

### `sources/base-system/curl/tests/data/test775`
Purpose: NTLM with oversized username; Key config: username + 1100 `A`s; Dependencies: NTLM message builder bounds checks; Integration: auth robustness; Risk/notes: expected fail `100` (auth function error) without crash.

### `sources/base-system/curl/tests/data/test776`
Purpose: NTLMv2 challenge with absurdly long blob; Key config: huge `%repeat` in `WWW-Authenticate`; Dependencies: base64 decode + NTLM parser limits; Integration: hostile server resilience; Risk/notes: flaky/timing-tagged, expect error `100`.

### `sources/base-system/curl/tests/data/test777`
Purpose: `--ssl-sessions` parser tolerance for malformed cache lines; Key config: valid and invalid base64 entries; Dependencies: session-cache file parser; Integration: startup cache loading robustness; Risk/notes: bad lines must not break transfer.

### `sources/base-system/curl/tests/data/test778`
Purpose: `--oauth2-bearer` not forwarded to redirected different host via proxy; Key config: proxy auth + bearer + `--location`; Dependencies: redirect auth policy; Integration: credential-leak prevention; Risk/notes: proxy creds kept, origin bearer stripped on hop change.

### `sources/base-system/curl/tests/data/test779`
Purpose: HTTP redirect to IMAP with OAuth2 bearer; Key config: `--proto-redir imap`; Dependencies: redirect protocol gating + IMAP SASL XOAUTH2; Integration: cross-protocol redirect/auth behavior; Risk/notes: ends login denied (`67`) without leaking unsafe state.

### `sources/base-system/curl/tests/data/test78`
Purpose: second `-z` date variant; Key config: different timestamp; Dependencies: date parsing normalization; Integration: header generation consistency; Risk/notes: verifies exact RFC1123 output.

### `sources/base-system/curl/tests/data/test780`
Purpose: HSTS cache update with malformed STS spacing around `max-age`; Key config: proxy CONNECT + `CURL_HSTS_HTTP=yes` + deterministic `CURL_TIME`; Dependencies: HSTS parser/storage; Integration: persisted cache rewrite; Risk/notes: expired entries pruned and host expiry updated.

### `sources/base-system/curl/tests/data/test781`
Purpose: HSTS update when parent includeSubDomains entry exists; Key config: `.hsts.example` plus specific host; Dependencies: HSTS domain matching hierarchy; Integration: ensures child update doesn’t clobber parent; Risk/notes: both entries preserved correctly.

### `sources/base-system/curl/tests/data/test782`
Purpose: HSTS update with two includeSubDomains scopes; Key config: `.hsts.example` and `.this.hsts.example`; Dependencies: HSTS precedence logic; Integration: exact-scope record update; Risk/notes: only matching scope expiry changes.

### `sources/base-system/curl/tests/data/test783`
Purpose: HSTS update that removes includeSubDomains from child; Key config: STS `max-age=1000;` (no includeSubDomains); Dependencies: HSTS flag mutation; Integration: transition from dotted to exact host entry; Risk/notes: validates flag removal behavior.

### `sources/base-system/curl/tests/data/test784`
Purpose: `--variable` byte-range import from file; Key config: `name[5-15]@file` and `--expand-data`; Dependencies: variable subsystem and slicing; Integration: POST payload templating; Risk/notes: inclusive indices produce expected length/content.

### `sources/base-system/curl/tests/data/test785`
Purpose: `--variable` open-ended range from file; Key config: `[5-]`; Dependencies: range parser EOF handling; Integration: dynamic payload extraction; Risk/notes: large tail slices stable.

### `sources/base-system/curl/tests/data/test786`
Purpose: `--variable` range from stdin source (`@-`); Key config: same slice as 784; Dependencies: stdin buffering + range logic; Integration: stream-backed variable assignment; Risk/notes: parity with file-backed behavior.

### `sources/base-system/curl/tests/data/test787`
Purpose: invalid variable range detection; Key config: `[15-14]`; Dependencies: range validation path; Integration: early CLI option error; Risk/notes: must fail before network (`2`).

### `sources/base-system/curl/tests/data/test788`
Purpose: single-byte variable slice; Key config: `[15-15]`; Dependencies: boundary math; Integration: minimal payload correctness; Risk/notes: off-by-one guard.

### `sources/base-system/curl/tests/data/test789`
Purpose: out-of-file variable range; Key config: `[75-85]` beyond input; Dependencies: EOF handling semantics; Integration: expansion to empty string; Risk/notes: avoid read past end.

### `sources/base-system/curl/tests/data/test79`
Purpose: FTP URL through HTTP proxy request formatting; Key config: `ftp://... -x http-proxy`; Dependencies: proxy request builder; Integration: mixed-protocol over HTTP proxy; Risk/notes: verifies absolute URI in `GET`.

### `sources/base-system/curl/tests/data/test790`
Purpose: variable range on inline assignment (`=`); Key config: `name[5-9]=012345...`; Dependencies: parser for assigned strings; Integration: non-file variable source behavior; Risk/notes: consistent inclusive slicing.

### `sources/base-system/curl/tests/data/test791`
Purpose: inline assignment with partly out-of-range slice; Key config: `[10-30]`; Dependencies: clamp-at-end behavior; Integration: graceful truncation; Risk/notes: no hard failure for overrun.

### `sources/base-system/curl/tests/data/test792`
Purpose: `.netrc` tokenization with embedded NUL; Key config: password%00 + trailing text; Dependencies: netrc parser sanitization; Integration: credential loading robustness; Risk/notes: truncation should not corrupt protocol flow.

### `sources/base-system/curl/tests/data/test793`
Purpose: `.netrc` embedded NUL inside quoted token; Key config: `"password"%00`; Dependencies: quoted-token parser; Integration: defensive parsing; Risk/notes: verifies NUL-safe logic in quoted path.

### `sources/base-system/curl/tests/data/test794`
Purpose: precedence of `--follow` over `--location`; Key config: custom method + data + redirect 302; Dependencies: redirect method rewrite rules; Integration: new follow semantics; Risk/notes: warning emission and 302 rewrite to GET.

### `sources/base-system/curl/tests/data/test795`
Purpose: credentialed HTTP redirect to IMAP without propagating user creds; Key config: `-u user:secret --proto-redir imap`; Dependencies: redirect credential policy + IMAP auth; Integration: cross-protocol auth isolation; Risk/notes: IMAP authz user differs (empty user in PLAIN IR).

### `sources/base-system/curl/tests/data/test796`
Purpose: `--follow` only, 302 with custom method should become GET; Dependencies: redirect policy state machine; Integration: regression pair with 794; Risk/notes: method downgrade correctness.

### `sources/base-system/curl/tests/data/test797`
Purpose: `--follow` with 308 preserves custom method/body; Dependencies: status-code-specific redirect logic; Integration: permanent redirect semantics; Risk/notes: avoid unintended method rewrite.

### `sources/base-system/curl/tests/data/test798`
Purpose: folded `Set-Cookie` parsing; Key config: multi-line attributes (`httponly`, `secure`); Dependencies: cookie parser with obsolete header folding; Integration: cookiejar serialization; Risk/notes: security attributes and domain/path normalization.

### `sources/base-system/curl/tests/data/test799`
Purpose: IMAP `--login-options AUTH=+LOGIN`; Dependencies: auth mechanism selection; Integration: forces clear-text LOGIN path; Risk/notes: mechanism override correctness.

### `sources/base-system/curl/tests/data/test8`
Purpose: load cookies from raw header file (`-b file`); Key config: many malformed/edge cookies and control chars; Dependencies: cookie engine filtering rules; Integration: outbound Cookie header construction; Risk/notes: domain/path/control-byte sanitization coverage.

### `sources/base-system/curl/tests/data/test80`
Purpose: HTTP CONNECT via proxy HTTP/1.0 with separate proxy/site basic auth; Dependencies: proxytunnel + dual auth headers; Integration: split auth planes correctness; Risk/notes: no `User-Agent` due `-A ""` expectation.

### `sources/base-system/curl/tests/data/test800`
Purpose: IMAP credential quoting/escaping in LOGIN; Key config: username/password containing quotes/braces; Dependencies: IMAP command escaping; Integration: safe command construction; Risk/notes: injection-hardening.

### `sources/base-system/curl/tests/data/test801`
Purpose: IMAP URL params `MAILINDEX` + `SECTION`; Dependencies: URL option parsing to FETCH command; Integration: message part retrieval mapping; Risk/notes: syntax mapping correctness.

### `sources/base-system/curl/tests/data/test802`
Purpose: IMAP `UIDVALIDITY` success path; Dependencies: SELECT response parser; Integration: conditional mailbox consistency check; Risk/notes: proceed only on matching UIDVALIDITY.

### `sources/base-system/curl/tests/data/test803`
Purpose: IMAP `UIDVALIDITY` mismatch fail; Dependencies: UIDVALIDITY compare logic; Integration: stale mailbox protection; Risk/notes: returns `CURLE_REMOTE_FILE_NOT_FOUND (78)`.

### `sources/base-system/curl/tests/data/test804`
Purpose: IMAP avoids redundant SELECT on same mailbox in multi-URL command; Dependencies: connection/mailbox reuse; Integration: command efficiency/state reuse; Risk/notes: incorrect reuse could target wrong mailbox.

### `sources/base-system/curl/tests/data/test805`
Purpose: IMAP APPEND upload flow; Dependencies: literal size calculation and upload framing; Integration: write path for IMAP; Risk/notes: CRLF normalization and byte count exactness.

### `sources/base-system/curl/tests/data/test806`
Purpose: IMAP LIST behavior; Dependencies: mailbox listing command mapping; Integration: default mailbox discovery; Risk/notes: wildcard/path quoting correctness.

### `sources/base-system/curl/tests/data/test807`
Purpose: IMAP custom request LSUB; Dependencies: `-X` passthrough command mode; Integration: custom command channel; Risk/notes: preserve exact request text.

### `sources/base-system/curl/tests/data/test808`
Purpose: IMAP custom EXAMINE; Dependencies: `-X` plus connection/login prelude; Integration: readonly mailbox introspection path; Risk/notes: command-mode compatibility.

### `sources/base-system/curl/tests/data/test809`
Purpose: IMAP custom STATUS; Dependencies: custom request parser and routing; Integration: mailbox metadata query support; Risk/notes: argument order/passthrough fidelity.

### `sources/base-system/curl/tests/data/test81`
Purpose: proxy NTLM handshake end-to-end; Dependencies: NTLM auth engine + proxy mode; Integration: multi-round `Proxy-Authorization`; Risk/notes: challenge-response state continuity.

### `sources/base-system/curl/tests/data/test810`
Purpose: IMAP URL query to SEARCH criteria (`?NEW`); Dependencies: URL query parser; Integration: maps query into `SEARCH`; Risk/notes: URL→IMAP command translation.

### `sources/base-system/curl/tests/data/test811`
Purpose: IMAP custom CREATE mailbox; Integration: administrative IMAP command path; Risk/notes: write-command passthrough.

### `sources/base-system/curl/tests/data/test812`
Purpose: IMAP custom DELETE mailbox; Integration: destructive admin command flow; Risk/notes: command construction with mailbox argument.

### `sources/base-system/curl/tests/data/test813`
Purpose: IMAP custom RENAME mailbox; Integration: two-argument admin command path; Risk/notes: spacing/quoting.

### `sources/base-system/curl/tests/data/test814`
Purpose: IMAP CHECK after SELECT in mailbox context; Dependencies: context-sensitive `-X`; Integration: ensures selected mailbox before mailbox-only custom cmd; Risk/notes: ordering guarantees.

### `sources/base-system/curl/tests/data/test815`
Purpose: IMAP STORE then CLOSE across `-:` sequence; Dependencies: connection reuse and command chaining; Integration: multi-transfer same session behavior; Risk/notes: state preserved between URLs.

### `sources/base-system/curl/tests/data/test816`
Purpose: IMAP STORE then EXPUNGE chain; Dependencies: same as 815 plus expunge response handling; Integration: delete-confirmation workflows; Risk/notes: mailbox state sequencing.

### `sources/base-system/curl/tests/data/test817`
Purpose: IMAP COPY custom command; Integration: server-side message copy support path; Risk/notes: non-selected mailbox command behavior.

### `sources/base-system/curl/tests/data/test818`
Purpose: IMAP NOOP custom command; Integration: keepalive/status update path; Risk/notes: unsolicited server updates handling.

### `sources/base-system/curl/tests/data/test819`
Purpose: IMAP SASL PLAIN auth; Dependencies: SASL state machine; Integration: baseline authenticated fetch flow; Risk/notes: proper base64 payload framing.

### `sources/base-system/curl/tests/data/test82`
Purpose: proxy offers NTLM but client sends Basic by default; Dependencies: proxy auth negotiation default; Integration: demonstrates non-upgrade without explicit ntlm/anyauth; Risk/notes: interoperability behavior.

### `sources/base-system/curl/tests/data/test820`
Purpose: IMAP SASL LOGIN auth; Dependencies: challenge-response handling; Integration: fallback mechanism coverage; Risk/notes: prompt parsing robustness.

### `sources/base-system/curl/tests/data/test821`
Purpose: IMAP SASL CRAM-MD5; Dependencies: crypto/digest features; Integration: HMAC challenge auth path; Risk/notes: deterministic digest correctness.

### `sources/base-system/curl/tests/data/test822`
Purpose: IMAP SASL NTLM multi-step; Dependencies: NTLM support without SSPI; Integration: auth mechanism plumbing; Risk/notes: binary/base64 roundtrip correctness.

### `sources/base-system/curl/tests/data/test823`
Purpose: IMAP SASL DIGEST-MD5; Key config: `CURL_ENTROPY` fixed; Dependencies: digest auth + nonce/cnonce logic; Integration: reproducible auth exchange; Risk/notes: quote escaping and rspauth handling.

### `sources/base-system/curl/tests/data/test824`
Purpose: IMAP XOAUTH2 auth; Dependencies: bearer token mechanism; Integration: OAuth path for IMAP; Risk/notes: correct control-A separators.

### `sources/base-system/curl/tests/data/test825`
Purpose: IMAP PLAIN with SASL-IR (initial response); Dependencies: CAPA SASL-IR detection; Integration: one-round-trip optimization; Risk/notes: fallback if IR unavailable elsewhere.

### `sources/base-system/curl/tests/data/test826`
Purpose: IMAP LOGIN with SASL-IR username inline; Dependencies: mechanism-specific IR behavior; Integration: reduced auth RTT; Risk/notes: mixed inline+challenge correctness.

### `sources/base-system/curl/tests/data/test827`
Purpose: IMAP NTLM with SASL-IR; Dependencies: NTLM initial token emission in AUTH line; Integration: optimized NTLM handshake; Risk/notes: token placement strictness.

### `sources/base-system/curl/tests/data/test828`
Purpose: IMAP XOAUTH2 with SASL-IR; Dependencies: SASL-IR + OAuth2 formatter; Integration: optimized OAuth auth; Risk/notes: initial response exact encoding.

### `sources/base-system/curl/tests/data/test829`
Purpose: CRLF-in-URL rejection for IMAP; Dependencies: URL sanitizer; Integration: injection defense; Risk/notes: must fail with malformat (`3`) pre-connection.

### `sources/base-system/curl/tests/data/test83`
Purpose: proxytunnel with site auth only; Dependencies: CONNECT path + end-server basic auth; Integration: clear auth separation; Risk/notes: proxy request must not include origin Authorization.

### `sources/base-system/curl/tests/data/test830`
Purpose: IMAP CRAM-MD5 graceful cancellation on bad challenge; Dependencies: SASL cancellation path; Integration: fallback/error handling; Risk/notes: no LOGOUT on prematurely broken auth (`67`).

### `sources/base-system/curl/tests/data/test831`
Purpose: IMAP NTLM graceful cancellation; Dependencies: NTLM parser robustness; Integration: failed auth termination path; Risk/notes: expected truncated protocol and `67`.

### `sources/base-system/curl/tests/data/test832`
Purpose: IMAP DIGEST-MD5 graceful cancellation; Dependencies: digest parser error path; Integration: auth abort semantics; Risk/notes: same broken-connect behavior.

### `sources/base-system/curl/tests/data/test833`
Purpose: IMAP SASL downgrade CRAM-MD5→PLAIN after cancellation; Dependencies: mechanism retry ordering; Integration: resilient auth fallback; Risk/notes: must continue safely after `*` cancel marker.

### `sources/base-system/curl/tests/data/test834`
Purpose: IMAP SASL downgrade NTLM→PLAIN; Dependencies: NTLM failure recovery; Integration: multi-mechanism negotiation; Risk/notes: stale auth state must reset cleanly.

### `sources/base-system/curl/tests/data/test835`
Purpose: IMAP SASL downgrade DIGEST-MD5→PLAIN; Dependencies: digest failure recovery; Integration: fallback logic parity; Risk/notes: avoid lockout on first-mech failure.

### `sources/base-system/curl/tests/data/test836`
Purpose: IMAP two credentials in same command should use separate connections; Dependencies: conn reuse keying by user; Integration: auth isolation; Risk/notes: cross-user reuse would leak session state.

### `sources/base-system/curl/tests/data/test837`
Purpose: IMAP SASL EXTERNAL with authzid in URL user; Dependencies: EXTERNAL mechanism; Integration: cert/external identity path emulation; Risk/notes: payload base64 of user only.

### `sources/base-system/curl/tests/data/test838`
Purpose: IMAP EXTERNAL without credentials (`=`); Dependencies: empty initial identity encoding; Integration: anonymous external auth case; Risk/notes: exact `=` handling.

### `sources/base-system/curl/tests/data/test839`
Purpose: IMAP EXTERNAL with SASL-IR; Dependencies: CAPA SASL-IR; Integration: one-shot EXTERNAL auth; Risk/notes: authzid serialization.

### `sources/base-system/curl/tests/data/test84`
Purpose: HTTP over proxy with origin basic auth; Dependencies: proxy absolute-URI request + Authorization; Integration: non-tunnel proxy auth-to-origin behavior; Risk/notes: header routing correctness.

### `sources/base-system/curl/tests/data/test840`
Purpose: IMAP EXTERNAL + SASL-IR without creds (`AUTH EXTERNAL =`); Dependencies: IR special-case empty identity; Integration: no-challenge auth path; Risk/notes: exact protocol tokenization.

### `sources/base-system/curl/tests/data/test841`
Purpose: IMAP custom FETCH should accept continuation data containing `+` lines; Dependencies: parser distinguishing server data vs continuation prompts; Integration: custom request robustness; Risk/notes: historical bug regression.

### `sources/base-system/curl/tests/data/test842`
Purpose: IMAP OAUTHBEARER auth; Dependencies: RFC7628 formatting with host/port attrs; Integration: modern OAuth SASL path; Risk/notes: control-char framing must match server expectation.

### `sources/base-system/curl/tests/data/test843`
Purpose: IMAP OAUTHBEARER with SASL-IR; Dependencies: CAPA SASL-IR and bearer formatter; Integration: optimized OAuth flow; Risk/notes: same payload inline.

### `sources/base-system/curl/tests/data/test844`
Purpose: IMAP OAUTHBEARER fail on continuation; Dependencies: auth failure handling; Integration: login-denied propagation; Risk/notes: no post-failure LOGOUT (`67`).

### `sources/base-system/curl/tests/data/test845`
Purpose: IMAP OAUTHBEARER IR failure with server JSON challenge requiring `AQ==` response; Dependencies: RFC7628 error response handling; Integration: standards-compliant failure ack; Risk/notes: sends `%01` payload then exits `67`.

### `sources/base-system/curl/tests/data/test846`
Purpose: IMAP PREAUTH server greeting path; Dependencies: startup capability/auth state; Integration: skip LOGIN when server preauths; Risk/notes: credential inputs must be ignored safely.

### `sources/base-system/curl/tests/data/test847`
Purpose: IMAP UID fetch variant with escaped credentials; Dependencies: URL `UID=` mapping; Integration: UID-based retrieval flow; Risk/notes: command selection must switch to `UID FETCH`.

### `sources/base-system/curl/tests/data/test848`
Purpose: IMAP PLAIN with `--sasl-authzid`; Dependencies: authzid injection into PLAIN triplet; Integration: shared mailbox access use case; Risk/notes: correct `authzid\0authcid\0passwd` composition.

### `sources/base-system/curl/tests/data/test849`
Purpose: IMAP PLAIN authzid unauthorized failure; Dependencies: login denied path; Integration: negative authzid handling; Risk/notes: expected `67` and short protocol.

### `sources/base-system/curl/tests/data/test85`
Purpose: HTTP proxy with both proxy and origin basic auth; Dependencies: dual header emission; Integration: proper proxy+site auth coexistence; Risk/notes: header order/placement regression guard.

### `sources/base-system/curl/tests/data/test850`
Purpose: POP3 RETR baseline; Dependencies: POP3 cleartext login and retrieval path; Integration: base POP3 transfer workflow; Risk/notes: protocol sequencing.

### `sources/base-system/curl/tests/data/test851`
Purpose: POP3 LIST single message (`-l`); Dependencies: LIST response parser incl terminator; Integration: metadata retrieval mode; Risk/notes: terminator handling.

### `sources/base-system/curl/tests/data/test852`
Purpose: POP3 LIST invalid message failure; Dependencies: error code mapping; Integration: command-level failure propagation; Risk/notes: returns `8`.

### `sources/base-system/curl/tests/data/test853`
Purpose: POP3 LIST from slow server (`SLOWDOWN`); Dependencies: incremental parser across packets; Integration: robustness under fragmented responses; Risk/notes: large numeric values/overflow sanity.

### `sources/base-system/curl/tests/data/test854`
Purpose: POP3 LIST empty mailbox; Dependencies: multi-line parser for immediate `.\r\n`; Integration: no-message edge path; Risk/notes: empty body handling.

### `sources/base-system/curl/tests/data/test855`
Purpose: POP3 RETR invalid message failure; Dependencies: RETR error path; Integration: transfer abort semantics; Risk/notes: returns `8`.

### `sources/base-system/curl/tests/data/test856`
Purpose: POP3 bad password; Dependencies: auth error handling; Integration: login denied flow; Risk/notes: no QUIT after early auth break (`67`).

### `sources/base-system/curl/tests/data/test857`
Purpose: POP3 dot-stuffing unescape on receive; Dependencies: line de-dot logic; Integration: message body fidelity; Risk/notes: ensures leading-dot normalization.

### `sources/base-system/curl/tests/data/test858`
Purpose: POP3 custom DELE via `-X` + `-I`; Dependencies: custom request mode with message-id URL; Integration: mailbox mutation command; Risk/notes: command substitution accuracy.

### `sources/base-system/curl/tests/data/test859`
Purpose: POP3 custom STAT; Dependencies: `-X` passthrough; Integration: status command support; Risk/notes: no data transfer mode.

### `sources/base-system/curl/tests/data/test86`
Purpose: HTTP glob range expansion with `-o #1`; Dependencies: URL globber + output filename substitution; Integration: multi-transfer naming logic; Risk/notes: index mapping correctness.

### `sources/base-system/curl/tests/data/test860`
Purpose: POP3 custom NOOP; Integration: keepalive custom request path; Risk/notes: command dispatch unchanged.

### `sources/base-system/curl/tests/data/test861`
Purpose: POP3 custom UIDL with capability gating; Dependencies: CAPA feature detection; Integration: UID listing request path; Risk/notes: multi-line parse and command availability.

### `sources/base-system/curl/tests/data/test862`
Purpose: POP3 custom TOP retrieval; Dependencies: TOP capability and command formatting; Integration: headers-only retrieval behavior; Risk/notes: numeric args propagation.

### `sources/base-system/curl/tests/data/test863`
Purpose: POP3 custom RSET; Integration: transaction reset command path; Risk/notes: passthrough correctness.

### `sources/base-system/curl/tests/data/test864`
Purpose: POP3 APOP auth; Dependencies: digest feature and greeting challenge parse; Integration: alternate auth mechanism; Risk/notes: MD5 computation determinism.

### `sources/base-system/curl/tests/data/test865`
Purpose: POP3 SASL PLAIN; Dependencies: AUTH command flow; Integration: SASL path baseline; Risk/notes: base64 payload correctness.

### `sources/base-system/curl/tests/data/test866`
Purpose: POP3 SASL LOGIN; Dependencies: challenge prompts parse; Integration: username/password staged auth; Risk/notes: base64 sequencing.

### `sources/base-system/curl/tests/data/test867`
Purpose: POP3 SASL CRAM-MD5; Dependencies: crypto/digest; Integration: challenge-response auth; Risk/notes: hash accuracy.

### `sources/base-system/curl/tests/data/test868`
Purpose: POP3 SASL NTLM; Dependencies: NTLM engine; Integration: multi-step NTLM over POP3; Risk/notes: binary token stability.

### `sources/base-system/curl/tests/data/test869`
Purpose: POP3 SASL DIGEST-MD5; Key config: fixed entropy; Dependencies: digest engine; Integration: RFC2831 flow; Risk/notes: quoted params and rspauth exchange.

### `sources/base-system/curl/tests/data/test87`
Purpose: globbing output index out-of-range (`#2`) filename behavior; Dependencies: output-template parser; Integration: demonstrates literal unresolved token reuse; Risk/notes: overwrite behavior documented.

### `sources/base-system/curl/tests/data/test870`
Purpose: POP3 XOAUTH2 auth; Dependencies: oauth2 bearer formatter; Integration: OAuth SASL path; Risk/notes: control-A delimiters.

### `sources/base-system/curl/tests/data/test871`
Purpose: POP3 PLAIN with SASL-IR; Dependencies: inline initial response support; Integration: fewer RTTs; Risk/notes: command formatting.

### `sources/base-system/curl/tests/data/test872`
Purpose: POP3 LOGIN with SASL-IR; Dependencies: mixed inline/challenge support; Integration: optimized login mechanism; Risk/notes: prompt compatibility.

### `sources/base-system/curl/tests/data/test873`
Purpose: POP3 NTLM with SASL-IR; Dependencies: NTLM initial token inline; Integration: optimized NTLM; Risk/notes: state progression after inline token.

### `sources/base-system/curl/tests/data/test874`
Purpose: POP3 XOAUTH2 with SASL-IR; Dependencies: OAuth formatter + IR; Integration: optimized OAuth auth; Risk/notes: exact base64 body.

### `sources/base-system/curl/tests/data/test875`
Purpose: POP3 URL CRLF injection rejection; Dependencies: URL sanitizer; Integration: input hardening; Risk/notes: must fail `3`.

### `sources/base-system/curl/tests/data/test876`
Purpose: POP3 CRAM-MD5 graceful cancellation; Dependencies: cancellation branch; Integration: auth fallback foundation; Risk/notes: returns `67`, no QUIT.

### `sources/base-system/curl/tests/data/test877`
Purpose: POP3 NTLM graceful cancellation; Dependencies: NTLM bad challenge path; Integration: robust failure semantics; Risk/notes: partial handshake capture.

### `sources/base-system/curl/tests/data/test878`
Purpose: POP3 DIGEST-MD5 graceful cancellation; Dependencies: digest error branch; Integration: consistent login-denied handling; Risk/notes: `*` cancellation token processing.

### `sources/base-system/curl/tests/data/test879`
Purpose: POP3 downgrade CRAM-MD5→PLAIN; Dependencies: mechanism retry logic; Integration: resilient auth negotiation; Risk/notes: state reset between mechanisms.

### `sources/base-system/curl/tests/data/test88`
Purpose: HTTP PUT with Digest auth two-phase retry; Dependencies: digest auth engine + upload rewind; Integration: authenticated upload path; Risk/notes: first unauthenticated probe then replay body safely.

### `sources/base-system/curl/tests/data/test880`
Purpose: POP3 downgrade NTLM→PLAIN; Dependencies: NTLM cancellation recovery; Integration: fallback correctness; Risk/notes: avoid stuck auth state.

### `sources/base-system/curl/tests/data/test881`
Purpose: POP3 downgrade DIGEST-MD5→PLAIN; Dependencies: digest recovery; Integration: fallback parity; Risk/notes: continuation/abort transitions.

### `sources/base-system/curl/tests/data/test882`
Purpose: POP3 multiple credentials in one command uses separate sessions; Dependencies: conn cache keying by user; Integration: auth isolation; Risk/notes: prevent cross-user reuse.

### `sources/base-system/curl/tests/data/test883`
Purpose: POP3 SASL EXTERNAL with username; Dependencies: EXTERNAL mechanism; Integration: external identity auth path; Risk/notes: payload base64 user.

### `sources/base-system/curl/tests/data/test884`
Purpose: POP3 EXTERNAL without creds; Dependencies: empty identity token `=`; Integration: anonymous external mode; Risk/notes: strict token handling.

### `sources/base-system/curl/tests/data/test885`
Purpose: POP3 EXTERNAL with SASL-IR; Dependencies: IR support; Integration: one-step EXTERNAL auth; Risk/notes: inline format correctness.

### `sources/base-system/curl/tests/data/test886`
Purpose: POP3 EXTERNAL no creds with IR; Dependencies: `=` inline handling; Integration: no-challenge path; Risk/notes: parser robustness.

### `sources/base-system/curl/tests/data/test887`
Purpose: POP3 OAUTHBEARER auth; Dependencies: RFC7628 payload formatting; Integration: modern OAuth SASL mechanism; Risk/notes: host/port fields encoded.

### `sources/base-system/curl/tests/data/test888`
Purpose: POP3 OAUTHBEARER with IR; Dependencies: inline initial response; Integration: optimized OAuth flow; Risk/notes: exact encoded payload.

### `sources/base-system/curl/tests/data/test889`
Purpose: POP3 OAUTHBEARER continuation failure requiring `AQ==`; Dependencies: RFC7628 error ack path; Integration: standards-compliant failure closeout; Risk/notes: login denied and no QUIT.

### `sources/base-system/curl/tests/data/test89`
Purpose: NTLM auth across redirect with repeated handshakes; Dependencies: redirect engine + NTLM state reset per new URL; Integration: auth-on-redirect correctness; Risk/notes: prevent token reuse bugs.

### `sources/base-system/curl/tests/data/test890`
Purpose: POP3 OAUTHBEARER IR failure continuation; Dependencies: inline auth + error JSON + `AQ==`; Integration: failure path with IR; Risk/notes: proper negative-flow framing.

### `sources/base-system/curl/tests/data/test891`
Purpose: short/incomplete POP3 auth response handling; Dependencies: tolerant line parser + auth timeout/error mapping; Integration: malformed server resilience; Risk/notes: deny login (`67`) without crash.

### `sources/base-system/curl/tests/data/test892`
Purpose: POP3 PLAIN with `--sasl-authzid`; Dependencies: authzid triplet builder; Integration: delegated/shared mailbox auth; Risk/notes: payload composition.

### `sources/base-system/curl/tests/data/test893`
Purpose: POP3 PLAIN authzid unauthorized; Dependencies: error propagation from auth step; Integration: negative authzid path; Risk/notes: truncated protocol and `67`.

### `sources/base-system/curl/tests/data/test894`
Purpose: POP3 URL with CR in username rejected; Dependencies: URL credential decoding sanitizer; Integration: injection prevention; Risk/notes: malformat (`3`) pre-network.

### `sources/base-system/curl/tests/data/test895`
Purpose: IMAP `--login-options AUTH=*` allows normal mechanism selection; Dependencies: login-options parser; Integration: wildcard auth override behavior; Risk/notes: should still use LOGIN here.

### `sources/base-system/curl/tests/data/test896`
Purpose: IMAP invalid login option `AUTH=dummy` failure; Dependencies: auth mechanism validation; Integration: rejects unsupported mechanism request; Risk/notes: returns URL malformat/error `3`.

### `sources/base-system/curl/tests/data/test897`
Purpose: IMAP FETCH with envelope metadata following literal body; Dependencies: IMAP response parser and debug dump; Integration: body extraction despite trailing metadata; Risk/notes: historical parser confusion on extra tokens.

### `sources/base-system/curl/tests/data/test898`
Purpose: on redirected host/port change, custom `Authorization` and `Cookie` headers should be dropped; Dependencies: redirect security policy; Integration: user-supplied sensitive header scoping; Risk/notes: leak-prevention across origin changes.

### `sources/base-system/curl/tests/data/test899`
Purpose: redirect URL with embedded new credentials overrides prior URL creds; Dependencies: redirect credential precedence; Integration: auth rebind on redirect target URL creds; Risk/notes: avoid stale credential reuse.

### `sources/base-system/curl/tests/data/test9`
Purpose: multipart formpost with file upload (`-F`); Dependencies: MIME/form encoder; Integration: RFC1867 request generation; Risk/notes: boundary/content-length and file part headers.

### `sources/base-system/curl/tests/data/test90`
Purpose: `--anyauth` selects NTLM and repeats on redirected resource; Dependencies: auth negotiation + redirect; Integration: multi-step per-hop auth discovery; Risk/notes: extra unauthenticated probe expected.

### `sources/base-system/curl/tests/data/test900`
Purpose: SMTP large upload data path; Dependencies: SMTP DATA streaming and dot-termination; Integration: high-volume message transfer; Risk/notes: long-body buffering and termination correctness.

### `sources/base-system/curl/tests/data/test901`
Purpose: SMTP dot-stuffing for CRLF-dot-CRLF patterns from stdin; Dependencies: upload encoder; Integration: SMTP transparency rules; Risk/notes: prevent premature DATA termination.

### `sources/base-system/curl/tests/data/test902`
Purpose: SMTP fallback EHLO→HELO on RFC821 server; Dependencies: capability detection/retry; Integration: legacy server compatibility; Risk/notes: seamless downgrade path.

### `sources/base-system/curl/tests/data/test903`
Purpose: SMTP SASL PLAIN auth; Dependencies: AUTH framework; Integration: authenticated mail submission; Risk/notes: challenge/response sequencing.

### `sources/base-system/curl/tests/data/test904`
Purpose: SMTP SASL LOGIN auth; Dependencies: prompt decoding; Integration: LOGIN mechanism path; Risk/notes: base64 user/pass ordering.

### `sources/base-system/curl/tests/data/test905`
Purpose: SMTP CRAM-MD5 auth; Dependencies: digest crypto; Integration: challenge-response mechanism; Risk/notes: deterministic digest.

### `sources/base-system/curl/tests/data/test906`
Purpose: SMTP NTLM auth; Dependencies: NTLM mechanism; Integration: multi-round SMTP AUTH; Risk/notes: token parsing and state transitions.

### `sources/base-system/curl/tests/data/test907`
Purpose: SMTP DIGEST-MD5 with escaped quotes in realm/username; Dependencies: digest parser/serializer escaping; Integration: robust quoted-string handling; Risk/notes: deterministic response with fixed entropy.

### `sources/base-system/curl/tests/data/test908`
Purpose: SMTP XOAUTH2 auth; Dependencies: OAuth SASL formatter; Integration: bearer-based SMTP auth; Risk/notes: control-A separators.

### `sources/base-system/curl/tests/data/test909`
Purpose: SMTP send when server lacks SIZE capability; Dependencies: EHLO capability parsing; Integration: MAIL FROM without `SIZE=` parameter; Risk/notes: avoid assuming extension.

### `sources/base-system/curl/tests/data/test91`
Purpose: anyauth chooses NTLM among mixed `WWW-Authenticate`; Dependencies: auth preference logic; Integration: negotiation correctness with domain-qualified username; Risk/notes: zero-length 401 body handling.

### `sources/base-system/curl/tests/data/test910`
Purpose: SMTP stdin missing trailing newline; Dependencies: upload finalization; Integration: implicit CRLF and terminating dot addition; Risk/notes: no data truncation.

### `sources/base-system/curl/tests/data/test911`
Purpose: SMTP empty message data; Dependencies: DATA phase writer; Integration: minimal body (`.\r\n`) handling; Risk/notes: empty stdin edge case.

### `sources/base-system/curl/tests/data/test912`
Purpose: SMTP SIZE extension usage; Dependencies: CAPA parse and payload length calc; Integration: `MAIL FROM ... SIZE=n`; Risk/notes: byte-count accuracy.

### `sources/base-system/curl/tests/data/test913`
Purpose: SMTP oversized message vs server SIZE limit; Dependencies: extension limit enforcement; Integration: fail early before RCPT/DATA; Risk/notes: maps to send error (`55`).

### `sources/base-system/curl/tests/data/test914`
Purpose: invalid sender rejected by server; Dependencies: MAIL FROM error handling; Integration: abort flow on sender rejection; Risk/notes: no further SMTP commands after failure.

### `sources/base-system/curl/tests/data/test915`
Purpose: SMTP without explicit `--mail-from`; Dependencies: sender default behavior; Integration: empty reverse-path (`<>`) support; Risk/notes: bounce-style sender semantics.

### `sources/base-system/curl/tests/data/test916`
Purpose: invalid recipient rejection; Dependencies: RCPT TO error handling; Integration: stop after first bad recipient; Risk/notes: send error (`55`) mapping.

### `sources/base-system/curl/tests/data/test917`
Purpose: multiple recipients accepted; Dependencies: repeated RCPT command emission; Integration: fan-out recipient handling; Risk/notes: ordering and count.

### `sources/base-system/curl/tests/data/test918`
Purpose: mixed valid/invalid multiple recipients; Dependencies: per-recipient error short-circuit; Integration: failure behavior on first bad RCPT; Risk/notes: partial delivery prevention semantics.

### `sources/base-system/curl/tests/data/test919`
Purpose: SMTP PLAIN with SASL-IR; Dependencies: inline AUTH response; Integration: reduced auth RTT; Risk/notes: exact AUTH command form.

### `sources/base-system/curl/tests/data/test92`
Purpose: HTTP resume where range unsatisfiable (`416` with `Content-Range: */N`); Dependencies: resume logic/parser; Integration: treat as already-complete scenario; Risk/notes: ignore body on 416.

### `sources/base-system/curl/tests/data/test920`
Purpose: SMTP LOGIN with SASL-IR; Dependencies: inline username then password challenge; Integration: optimized LOGIN; Risk/notes: mechanism-specific IR sequencing.

### `sources/base-system/curl/tests/data/test921`
Purpose: SMTP NTLM with SASL-IR; Dependencies: inline type-1 token; Integration: optimized NTLM exchange; Risk/notes: state continuity after inline start.

### `sources/base-system/curl/tests/data/test922`
Purpose: SMTP XOAUTH2 with SASL-IR; Dependencies: OAuth formatter + IR; Integration: one-shot auth optimization; Risk/notes: strict payload format.

### `sources/base-system/curl/tests/data/test923`
Purpose: SMTP VRFY request path; Dependencies: rcpt-as-argument mapping when no upload; Integration: verification mode behavior; Risk/notes: command routing to VRFY not MAIL/RCPT.

### `sources/base-system/curl/tests/data/test924`
Purpose: SMTP ambiguous VRFY multi-line response handling; Dependencies: reply parser for 553- continuations; Integration: info response consumption; Risk/notes: no crash on multiline failure-like codes.

### `sources/base-system/curl/tests/data/test925`
Purpose: SMTP external VRFY `252` handling; Dependencies: non-final success semantics; Integration: permissive verification flow; Risk/notes: treat 252 as acceptable response.

### `sources/base-system/curl/tests/data/test926`
Purpose: SMTP VRFY hard failure; Dependencies: status-code error mapping; Integration: user verification failure propagation; Risk/notes: returns `8`.

### `sources/base-system/curl/tests/data/test927`
Purpose: SMTP custom EXPN request; Dependencies: `-X` command substitution; Integration: list expansion workflow; Risk/notes: custom request should alter verb only.

### `sources/base-system/curl/tests/data/test928`
Purpose: SMTP HELP retrieval; Dependencies: default command mode without recipients/upload; Integration: informational command path; Risk/notes: multiline 214 response handling.

### `sources/base-system/curl/tests/data/test929`
Purpose: SMTP custom NOOP; Integration: keepalive command path for SMTP; Risk/notes: no side effects beyond protocol command.

### `sources/base-system/curl/tests/data/test93`
Purpose: proxy auth required but missing creds; Dependencies: proxy response handling; Integration: unauthenticated proxy failure path; Risk/notes: correct initial absolute-URI request emission.

### `sources/base-system/curl/tests/data/test930`
Purpose: SMTP custom RSET; Dependencies: custom request mode with `-I`; Integration: transaction reset command; Risk/notes: command passthrough integrity.

### `sources/base-system/curl/tests/data/test931`
Purpose: SMTP URL CRLF injection rejection; Dependencies: URL sanitizer; Integration: security hardening; Risk/notes: fail fast with `3`.

### `sources/base-system/curl/tests/data/test932`
Purpose: SMTP CRAM-MD5 graceful cancellation; Dependencies: auth abort path; Integration: failure handling without extra commands; Risk/notes: expected `67`.

### `sources/base-system/curl/tests/data/test933`
Purpose: SMTP NTLM graceful cancellation; Dependencies: NTLM challenge parse failure; Integration: login-denied path; Risk/notes: truncated protocol ending with `*`.

### `sources/base-system/curl/tests/data/test934`
Purpose: SMTP DIGEST-MD5 graceful cancellation; Dependencies: digest failure branch; Integration: uniform SASL cancel behavior; Risk/notes: `67` mapping.

### `sources/base-system/curl/tests/data/test935`
Purpose: SMTP downgrade CRAM-MD5→PLAIN; Dependencies: auth mechanism retry engine; Integration: resilient SASL negotiation; Risk/notes: continue to successful mail transaction.

### `sources/base-system/curl/tests/data/test936`
Purpose: SMTP downgrade NTLM→PLAIN; Dependencies: NTLM recovery and mechanism fallback; Integration: robust auth continuation; Risk/notes: stale auth state reset required.

### `sources/base-system/curl/tests/data/test937`
Purpose: SMTP downgrade DIGEST-MD5→PLAIN; Dependencies: digest recovery; Integration: fallback parity; Risk/notes: correct transition after cancel marker.

### `sources/base-system/curl/tests/data/test938`
Purpose: SMTP multiple URLs with different users should use separate authenticated sessions; Dependencies: connection reuse keying; Integration: cross-transfer auth isolation; Risk/notes: avoid reusing authenticated identity.

### `sources/base-system/curl/tests/data/test939`
Purpose: RFC821-only SMTP with provided creds but no AUTH support; Dependencies: EHLO fallback and auth capability gating; Integration: send mail without AUTH attempt; Risk/notes: avoid false auth failures.

### `sources/base-system/curl/tests/data/test94`
Purpose: HTTPS via proxy CONNECT 1.0 fails proxy auth; Dependencies: CONNECT builder + proxy failure mapping; Integration: TLS tunnel setup error path; Risk/notes: returns connect failure (`7`).

### `sources/base-system/curl/tests/data/test940`
Purpose: SMTP creds present but server has no AUTH capability; Dependencies: EHLO capability parser; Integration: unauthenticated submission fallback; Risk/notes: creds should not force AUTH command.

### `sources/base-system/curl/tests/data/test941`
Purpose: SMTP `--crlf` newline conversion for upload; Dependencies: upload filter and large-stream handling; Integration: CRLF canonicalization path; Risk/notes: performance and correctness over long payloads.

### `sources/base-system/curl/tests/data/test942`
Purpose: SMTP SASL EXTERNAL with credentials; Dependencies: EXTERNAL mechanism; Integration: auth identity sourced from URL user; Risk/notes: base64 identity and full send continues.

### `sources/base-system/curl/tests/data/test943`
Purpose: SMTP EXTERNAL without credentials; Dependencies: empty identity token `=`; Integration: anonymous external auth; Risk/notes: encoding of empty authzid.

### `sources/base-system/curl/tests/data/test944`
Purpose: SMTP EXTERNAL with SASL-IR; Dependencies: inline initial response support; Integration: reduced RTT auth; Risk/notes: command format with payload inline.

### `sources/base-system/curl/tests/data/test945`
Purpose: SMTP EXTERNAL no creds with SASL-IR (`AUTH EXTERNAL =`); Dependencies: IR edge-case handling; Integration: one-line anonymous EXTERNAL; Risk/notes: exact token emission.

### `sources/base-system/curl/tests/data/test946`
Purpose: SMTP OAUTHBEARER auth; Dependencies: RFC7628 payload builder; Integration: bearer-auth SMTP flow; Risk/notes: host/port attrs included.

### `sources/base-system/curl/tests/data/test947`
Purpose: SMTP OAUTHBEARER with SASL-IR; Dependencies: IR support; Integration: one-round auth flow; Risk/notes: payload correctness.

### `sources/base-system/curl/tests/data/test948`
Purpose: SMTP OAUTHBEARER continuation failure with JSON error and `AQ==`; Dependencies: RFC7628 failure handling; Integration: proper negative auth exchange; Risk/notes: map to `67` and stop.

### `sources/base-system/curl/tests/data/test949`
Purpose: SMTP OAUTHBEARER IR failure variant; Dependencies: inline auth + challenge reply handling; Integration: failure path parity with IR; Risk/notes: sends `AQ==` then exits.

### `sources/base-system/curl/tests/data/test95`
Purpose: HTTP POST through CONNECT tunnel; Dependencies: proxytunnel + request body path; Integration: tunneling non-GET methods; Risk/notes: content-length/body integrity over tunnel.

### `sources/base-system/curl/tests/data/test950`
Purpose: SMTP VRFY with custom `--request`; Dependencies: custom verb override and lowercase retention; Integration: flexible command injection path; Risk/notes: respects exact user-specified verb casing.

### `sources/base-system/curl/tests/data/test951`
Purpose: SMTP dot-stuffing line beginning with dot; Dependencies: upload encoder; Integration: transparency rules; Risk/notes: single-dot-prefix duplication.

### `sources/base-system/curl/tests/data/test952`
Purpose: SMTP dot-only line encoding; Dependencies: dot-stuffing edge case; Integration: prevents accidental message termination; Risk/notes: `.` becomes `..` in body.

### `sources/base-system/curl/tests/data/test953`
Purpose: SMTP PLAIN with `--sasl-authzid`; Dependencies: authzid payload builder; Integration: delegated auth identity; Risk/notes: triplet composition validated.

### `sources/base-system/curl/tests/data/test954`
Purpose: SMTP PLAIN authzid unauthorized; Dependencies: auth error handling; Integration: failure path for alt authorization identity; Risk/notes: `67` and no further SMTP transaction.

### `sources/base-system/curl/tests/data/test955`
Purpose: no SMTPUTF8 support, UTF-8 sender local-part should fail; Dependencies: SMTPUTF8 capability detection and UTF-8 validation; Integration: standards compliance; Risk/notes: send error (`55`).

### `sources/base-system/curl/tests/data/test956`
Purpose: no SMTPUTF8 support, UTF-8 recipient local-part failure; Dependencies: recipient validation vs capabilities; Integration: outbound rcpt guard; Risk/notes: reject early with `55`.

### `sources/base-system/curl/tests/data/test957`
Purpose: VRFY UTF-8 local-part without SMTPUTF8; Dependencies: VRFY argument encoding policy; Integration: capability-constrained verify; Risk/notes: maps to weird reply (`8`).

### `sources/base-system/curl/tests/data/test958`
Purpose: external VRFY UTF-8 addr without SMTPUTF8; Dependencies: same as 957 for addr-spec; Integration: failure path; Risk/notes: `8`.

### `sources/base-system/curl/tests/data/test959`
Purpose: no IDN/SMTPUTF8, UTF-8 sender host-part should fail (cannot punycode); Dependencies: IDN feature gating; Integration: domain normalization safety; Risk/notes: send error `55`.

### `sources/base-system/curl/tests/data/test96`
Purpose: memory tracker instrumentation sanity; Key config: `TrackMemory` and memdump filtering; Dependencies: debug allocator hooks; Integration: CI guard for memory-trace plumbing; Risk/notes: path/line normalization prevents flaky output diffs.

### `sources/base-system/curl/tests/data/test960`
Purpose: no IDN/SMTPUTF8, UTF-8 recipient host-part fail; Dependencies: IDN off behavior; Integration: recipient normalization constraints; Risk/notes: send error `55`.

### `sources/base-system/curl/tests/data/test961`
Purpose: VRFY UTF-8 host-part without IDN/SMTPUTF8; Dependencies: address parser; Integration: rejection path; Risk/notes: weird-reply error (`8`) expected.

### `sources/base-system/curl/tests/data/test962`
Purpose: IDN enabled, no SMTPUTF8: sender host-part punycoded and accepted; Dependencies: IDN conversion; Integration: ASCII-safe SMTP path; Risk/notes: local-part remains ASCII-only.

### `sources/base-system/curl/tests/data/test963`
Purpose: IDN enabled recipient host-part punycoding without SMTPUTF8; Dependencies: IDN + rcpt builder; Integration: interoperability with non-UTF8 SMTP; Risk/notes: verify xn-- domain in RCPT.

### `sources/base-system/curl/tests/data/test964`
Purpose: IDN-enabled VRFY with UTF-8 host-part; Dependencies: IDN punycode in VRFY command; Integration: address normalization in verify mode; Risk/notes: no SMTPUTF8 token needed when local-part ASCII.

### `sources/base-system/curl/tests/data/test965`
Purpose: SMTPUTF8-capable server with UTF-8 sender local/host parts; Dependencies: SMTPUTF8 negotiation + IDN punycode host; Integration: MAIL FROM appends `SMTPUTF8`; Risk/notes: mixed UTF-8 local-part + punycoded domain handling.

### `sources/base-system/curl/tests/data/test966`
Purpose: SMTPUTF8-capable server with UTF-8 recipient; Dependencies: SMTPUTF8 flagging and IDN conversion; Integration: UTF-8 RCPT pipeline; Risk/notes: MAIL FROM also marks SMTPUTF8.

### `sources/base-system/curl/tests/data/test967`
Purpose: external VRFY with SMTPUTF8 support and UTF-8 address; Dependencies: SMTPUTF8 capability + IDN conversion; Integration: VRFY command appends `SMTPUTF8`; Risk/notes: command syntax extension coverage.

### `sources/base-system/curl/tests/data/test968`
Purpose: VRFY local-part UTF-8 with SMTPUTF8; Dependencies: UTF-8 command argument path; Integration: verifies SMTPUTF8 token usage for non-ASCII local-part; Risk/notes: extension marker required.

### `sources/base-system/curl/tests/data/test969`
Purpose: custom EXPN with SMTPUTF8 capability; Dependencies: custom request plus extension token policy; Integration: ensures SMTPUTF8 appended where relevant; Risk/notes: extension on non-standard command path.

### `sources/base-system/curl/tests/data/test97`
Purpose: HTTP POST with replaced `Content-Type`; Dependencies: custom header override logic; Integration: user header precedence over defaults; Risk/notes: prevents duplicate/conflicting content-type.

### `sources/base-system/curl/tests/data/test970`
Purpose: `%{json}` write-out object validation; Key config: deterministic env (`CURL_TIME`, `CURL_DEBUG_SIZE`, `CURL_VERSION`); Dependencies: write-out JSON serializer; Integration: schema/field stability in CLI output; Risk/notes: large golden-output regression coverage.

### `sources/base-system/curl/tests/data/test971`
Purpose: source-consistency check between options metadata/docs; Key config: perl script comparing `options-in-versions`, `cmdline-opts`, `VERSIONS.md`; Dependencies: test harness perl tooling; Integration: docs governance CI gate; Risk/notes: prevents silent doc drift.

### `sources/base-system/curl/tests/data/test972`
Purpose: second JSON output verification (`-s` and newline mode); Dependencies: same serializer as 970; Integration: text-mode/newline behavior check; Risk/notes: field consistency across output modes.

### `sources/base-system/curl/tests/data/test973`
Purpose: redirect from HTTP with auth to FTP should not forward HTTP creds; Dependencies: redirect credential scoping + FTP auth defaults; Integration: cross-protocol security policy; Risk/notes: falls back to anonymous FTP.

### `sources/base-system/curl/tests/data/test974`
Purpose: proxy HTTP redirect to same host different port drops auth; Dependencies: redirect origin comparison; Integration: prevent credential leakage across port-origin changes; Risk/notes: proxy path retention unaffected.

### `sources/base-system/curl/tests/data/test975`
Purpose: `--location-trusted` allows credential forwarding across protocol redirect HTTP→FTP; Dependencies: trusted-redirect policy; Integration: explicit opt-in for auth propagation; Risk/notes: security-sensitive option behavior.

### `sources/base-system/curl/tests/data/test976`
Purpose: `--location-trusted` retains auth on redirected different port same hostname; Dependencies: trusted redirect handling with proxy; Integration: confirms opt-in behavior for cross-origin-equivalent hops; Risk/notes: potential credential exposure by design.

### `sources/base-system/curl/tests/data/test977`
Purpose: reject cookie set for public suffix/TLD-like domain with trailing dot URL; Dependencies: cookie domain validation; Integration: anti-cookie-injection policy; Risk/notes: cookie jar remains empty.

### `sources/base-system/curl/tests/data/test978`
Purpose: `--stderr` redirection also applies to `%{stderr}` in `-w`; Dependencies: write-out stream routing; Integration: output-channel control semantics; Risk/notes: prevents mixed stdout/stderr surprises.

### `sources/base-system/curl/tests/data/test979`
Purpose: `-u` credentials persist across same-origin absolute redirect; Dependencies: redirect auth retention rules; Integration: auth continuity on safe redirect; Risk/notes: confirms CLI `-u` overrides URL creds.

### `sources/base-system/curl/tests/data/test98`
Purpose: HTTP PUT from stdin with explicit `Content-Length` and disabled chunked TE; Dependencies: header override + upload framing; Integration: manual length path; Risk/notes: ensures no chunked encoding when user clears header.

### `sources/base-system/curl/tests/data/test980`
Purpose: SMTP STARTTLS pipelined/malformed multi-response hardening; Dependencies: STARTTLS state machine and reply parser; Integration: weird server reply detection; Risk/notes: must abort with `8`.

### `sources/base-system/curl/tests/data/test981`
Purpose: IMAP STARTTLS pipelined response hardening; Dependencies: STARTTLS command parser; Integration: reject protocol desync; Risk/notes: `8` on malformed combined replies.

### `sources/base-system/curl/tests/data/test982`
Purpose: POP3 STLS pipelined response hardening; Dependencies: STLS state transitions; Integration: strict reply parsing; Risk/notes: return `8`.

### `sources/base-system/curl/tests/data/test983`
Purpose: FTP AUTH SSL/TLS pipelined response hardening; Dependencies: FTP TLS negotiation parser; Integration: reject poisoned multi-command responses; Risk/notes: `8` and early abort.

### `sources/base-system/curl/tests/data/test984`
Purpose: IMAP `--ssl-reqd` failure when CAPABILITY itself fails; Dependencies: required-SSL policy; Integration: explicit SSL requirement enforcement; Risk/notes: returns `CURLE_USE_SSL_FAILED (64)`.

### `sources/base-system/curl/tests/data/test985`
Purpose: POP3 `--ssl-reqd` with failing CAPA; Dependencies: capability probing + SSL-required guard; Integration: refusal to continue cleartext; Risk/notes: `64`.

### `sources/base-system/curl/tests/data/test986`
Purpose: FTP preauthenticated server but `--ssl-reqd` cannot AUTH TLS/SSL; Dependencies: TLS requirement logic vs server state; Integration: enforce encryption despite 230 greeting; Risk/notes: tries both AUTH SSL/TLS then fails `64`.

### `sources/base-system/curl/tests/data/test987`
Purpose: SMTPS with redundant `--ssl-reqd`; Dependencies: scheme-implied TLS handling; Integration: option idempotence; Risk/notes: explicit SSL flags should not break implicit TLS schemes.

### `sources/base-system/curl/tests/data/test988`
Purpose: IMAPS fetch with redundant `--ssl-reqd`; Dependencies: implicit TLS IMAP path; Integration: idempotent SSL-required behavior; Risk/notes: preserves normal fetch flow.

### `sources/base-system/curl/tests/data/test989`
Purpose: POP3S retrieval with redundant `--ssl-reqd`; Dependencies: implicit TLS POP3 path; Integration: no-op compatibility for explicit SSL flags; Risk/notes: normal auth/retr sequence preserved.

### `sources/base-system/curl/tests/data/test99`
Purpose: large resume offset on 404 should map to range error; Dependencies: resume logic + status handling; Integration: largefile edge behavior; Risk/notes: returns `CURLE_RANGE_ERROR (33)`.

### `sources/base-system/curl/tests/data/test990`
Purpose: `-w %output{file}` write-out redirection to file; Dependencies: write-out destination parser; Integration: post-transfer metrics/output routing; Risk/notes: verifies created file contains formatted token.

### `sources/base-system/curl/tests/data/test991`
Purpose: `-w %output{>>file}` append mode; Dependencies: write-out append semantics; Integration: non-destructive metric logging; Risk/notes: preserves prior file content.

### `sources/base-system/curl/tests/data/test992`
Purpose: `--login-options AUTH=XOAUTH2` resets default SASL mech list; Dependencies: login-options auth mech filter; Integration: explicit mechanism selection precedence; Risk/notes: ensures no unintended mech fallback.

### `sources/base-system/curl/tests/data/test993`
Purpose: POP3 LIST scalability/memory behavior (1000 lines); Dependencies: line parser and allocator; Integration: large mailbox listing robustness; Risk/notes: allocation limit guards regressions.

### `sources/base-system/curl/tests/data/test994`
Purpose: `--skip-existing` with glob where targets already exist; Dependencies: output path expansion + existence checks; Integration: transfer skip logic per expanded URL; Risk/notes: informative note emission.

### `sources/base-system/curl/tests/data/test995`
Purpose: `--skip-existing` when output file absent should transfer; Dependencies: existence check gate; Integration: normal download path with option enabled; Risk/notes: no false skip.

### `sources/base-system/curl/tests/data/test996`
Purpose: `--skip-existing` single existing file skip; Dependencies: file stat and skip note output; Integration: idempotent download workflows; Risk/notes: file content remains untouched.

### `sources/base-system/curl/tests/data/test997`
Purpose: POP3 custom STAT with CAPA setup; Dependencies: custom request + auth path; Integration: request dispatch and session flow; Risk/notes: command in correct transaction state.

### `sources/base-system/curl/tests/data/test998`
Purpose: `--location-trusted` with URL-embedded creds redirected to another host should still drop auth; Dependencies: redirect credential policy nuanced by credential source; Integration: prevents cross-host URL-cred leakage even when trusted; Risk/notes: subtle security boundary test.

### `sources/base-system/curl/tests/data/test999`
Purpose: two explicit URLs, first with embedded creds, second without: creds must not bleed; Dependencies: per-URL auth context reset; Integration: multi-URL isolation; Risk/notes: protects against credential carryover between independent transfers.

