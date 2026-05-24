# Research: sources/base-system/curl/docs/cmdline-opts/proxy-ssl-auto-client-cert.md

Source group: `group-001316-d0eddb138e6e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `.gitignore`
- **Purpose/config:** Ignores generated `curl.txt` in this docs subtree.
- **Integration/risks/notes:** Prevents accidental commits of build artifacts; low risk.

## `CMakeLists.txt`
- **Purpose/config:** CMake build recipe for generating `curl.1` and `curl.txt` via `scripts/managen`; defines targets `generate-curl.1`, `curl-listhelp`, `curl-listcats`.
- **Integration/risks/notes:** Depends on transformed `Makefile.inc` (`SUPPORT`, `DPAGES`) and Perl; output feeds install/manpage/help-code generation. Risk: missing Perl or stale `DPAGES` list breaks doc/help sync.

## `MANPAGE.md`
- **Purpose/config:** Developer spec for manpage source format and `managen` behavior (metadata schema, body syntax, variables `%DATE/%VERSION/%GLOBALS`, generation commands).
- **Integration/risks/notes:** Canonical authoring contract for all `*.md` option docs and `mainpage.idx`; drift from implementation causes silent formatting or semantic inconsistencies.

## `Makefile.am`
- **Purpose/config:** Automake equivalent of CMake rules; generates `curl.1`/`curl.txt`, exposes `listhelp`/`listcats`, includes `Makefile.inc`.
- **Integration/risks/notes:** Uses `@PERL@` + `scripts/managen`; docs are built when `BUILD_DOCS`. Risk: dual build systems (CMake/Autotools) must stay behaviorally aligned.

## `Makefile.inc`
- **Purpose/config:** Shared manifest of support section files (`SUPPORT`) and option files (`DPAGES`) used by both build systems.
- **Integration/risks/notes:** Core inventory for generated manpage/help; ordering/completeness here directly affects shipped docs. Main risk is omission/misnaming causing missing option docs.

## `_AUTHORS.md`
- **Purpose/config:** AUTHORS manpage section content.
- **Integration/risks/notes:** Included via `mainpage.idx`; low technical risk.

## `_BUGS.md`
- **Purpose/config:** BUGS section with issue tracker URL.
- **Integration/risks/notes:** Integration via `mainpage.idx`; risk is stale support URL.

## `_DESCRIPTION.md`
- **Purpose/config:** DESCRIPTION section and supported protocol list.
- **Integration/risks/notes:** High user-facing accuracy requirement; protocol list must match build/runtime capabilities.

## `_ENVIRONMENT.md`
- **Purpose/config:** ENVIRONMENT section documenting proxy/TLS/home/netrc/etc env vars and precedence.
- **Integration/risks/notes:** Tightly tied to runtime behavior and platform differences; risk of precedence/security drift (`NO_PROXY`, key logging, trust store variables).

## `_EXITCODES.md`
- **Purpose/config:** Enumerates curl exit codes and meanings.
- **Integration/risks/notes:** Script-critical contract; must track libcurl/tool error mapping changes across releases.

## `_FILES.md`
- **Purpose/config:** FILES section (`~/.curlrc` default config file).
- **Integration/risks/notes:** Short but important for discoverability; low risk.

## `_GLOBBING.md`
- **Purpose/config:** Explains URL globbing syntax, quoting, and named globs.
- **Integration/risks/notes:** Must align with parser features/version notes; quoting mistakes are common user risk.

## `_NAME.md`
- **Purpose/config:** NAME section one-liner.
- **Integration/risks/notes:** Low risk, purely descriptive.

## `_OPTIONS.md`
- **Purpose/config:** OPTIONS preface: syntax rules, `--next`, `--`, boolean `--no-` pattern, `%GLOBALS` expansion.
- **Integration/risks/notes:** `%GLOBALS` depends on metadata in option files; mismatch causes incorrect global-option guidance.

## `_OUTPUT.md`
- **Purpose/config:** OUTPUT behavior baseline (stdout default, no implicit decoding unless requested).
- **Integration/risks/notes:** Core mental model for users; low implementation coupling.

## `_PROGRESS.md`
- **Purpose/config:** Progress meter behavior and interactions with terminal output.
- **Integration/risks/notes:** Needs consistency with `--silent/--progress-bar` behavior; user confusion risk if changed.

## `_PROTOCOLS.md`
- **Purpose/config:** Protocol capability overview and caveats.
- **Integration/risks/notes:** High staleness risk as protocol support evolves.

## `_PROXYPREFIX.md`
- **Purpose/config:** Proxy scheme prefixes mapping to proxy mode/options.
- **Integration/risks/notes:** Must track parser/proxy stack capabilities; wrong defaults can mislead security posture.

## `_SEEALSO.md`
- **Purpose/config:** SEE ALSO references.
- **Integration/risks/notes:** Low risk.

## `_SYNOPSIS.md`
- **Purpose/config:** SYNOPSIS section.
- **Integration/risks/notes:** Low risk.

## `_URL.md`
- **Purpose/config:** URL semantics, protocol guessing, sequencing, connection reuse, IPv6 zone-id escaping.
- **Integration/risks/notes:** Important behavioral contract for scripting and multi-URL runs.

## `_VARIABLES.md`
- **Purpose/config:** Command-line variable system (`--variable`, `--expand-*`, functions like `trim/json/url/b64/64dec`).
- **Integration/risks/notes:** Security/escaping-sensitive; must match parser and expansion edge-case handling.

## `_VERSION.md`
- **Purpose/config:** Version section with `%VERSION` and links to latest docs/info endpoint.
- **Integration/risks/notes:** `%VERSION` expansion depends on generator env/header inputs.

## `_WWW.md`
- **Purpose/config:** Project homepage section.
- **Integration/risks/notes:** Low risk.

## `abstract-unix-socket.md`
- **Purpose/config:** Option spec for `--abstract-unix-socket` (`Arg`, `Protocols: HTTP`, `Multi: single`).
- **Integration/risks/notes:** Linux/Unix-socket specific; path semantics (`@` handling) is key usability note.

## `alt-svc.md`
- **Purpose/config:** `--alt-svc` cache-file behavior and in-memory mode.
- **Integration/risks/notes:** Integrates with HTTP/3/alt-authority behavior; file permissions and cache poisoning concerns noted.

## `anyauth.md`
- **Purpose/config:** `--anyauth` auto-negotiated auth selection.
- **Integration/risks/notes:** Adds round-trip and rewind requirements; risky with stdin uploads.

## `append.md`
- **Purpose/config:** `--append` upload append semantics for FTP/SFTP.
- **Integration/risks/notes:** Server support variability (notably SFTP implementations).

## `aws-sigv4.md`
- **Purpose/config:** `--aws-sigv4` signature parameter format and auth behavior.
- **Integration/risks/notes:** Strongly coupled with `--user` credentials and provider/region/service correctness.

## `basic.md`
- **Purpose/config:** `--basic` explicit HTTP Basic selection.
- **Integration/risks/notes:** Mostly override utility; security weaker than stronger schemes.

## `ca-native.md`
- **Purpose/config:** `--ca-native` native trust-store usage, backend/platform matrix.
- **Integration/risks/notes:** Complex backend-specific behavior; Rustls caveat (native only) is critical.

## `cacert.md`
- **Purpose/config:** `--cacert` custom CA bundle file behavior plus Windows/Schannel notes.
- **Integration/risks/notes:** Security-critical trust override; backend/version behavior differences are study priority.

## `capath.md`
- **Purpose/config:** `--capath` CA directory trust source (OpenSSL rehash expectations).
- **Integration/risks/notes:** Platform separator details and rehash requirements are common failure points.

## `cert-status.md`
- **Purpose/config:** `--cert-status` OCSP stapling validation.
- **Integration/risks/notes:** Backend-limited support; failure conditions explicitly strict.

## `cert-type.md`
- **Purpose/config:** `--cert-type` client cert encoding selector (`DER/PEM/ENG/PROV/P12`).
- **Integration/risks/notes:** Defaults backend-dependent; PKCS#11 URI interaction matters.

## `cert.md`
- **Purpose/config:** `--cert` client certificate source/password and PKCS#11/Schannel specifics.
- **Integration/risks/notes:** Escaping rules and backend-specific semantics are high-risk for auth failures.

## `ciphers.md`
- **Purpose/config:** `--ciphers` TLS <=1.2 cipher suite list.
- **Integration/risks/notes:** Backend-dependent validity; weak-suite misconfiguration security risk.

## `compressed-ssh.md`
- **Purpose/config:** `--compressed-ssh` request SSH compression.
- **Integration/risks/notes:** Server may ignore; bandwidth/CPU tradeoff.

## `compressed.md`
- **Purpose/config:** `--compressed` HTTP content-coding negotiation + auto-decompress.
- **Integration/risks/notes:** Decompression bomb risk is documented; output/header interpretation caveat important.

## `config.md`
- **Purpose/config:** `--config` file syntax, escaping, default lookup order, stdin mode.
- **Integration/risks/notes:** High integration value for automation; precedence and Windows path behavior are key study points.

## `connect-timeout.md`
- **Purpose/config:** `--connect-timeout` connection-phase timeout with decimal support.
- **Integration/risks/notes:** Scope excludes full transfer; decimal delimiter strictness noted.

## `connect-to.md`
- **Purpose/config:** `--connect-to` host/port remapping for TCP connection layer only.
- **Integration/risks/notes:** Does not alter SNI/host verification semantics; critical troubleshooting tool.

## `continue-at.md`
- **Purpose/config:** `--continue-at` resume offset or auto (`-`), with range mutex.
- **Integration/risks/notes:** HTTP upload resume non-standard; conflicts with `--no-clobber`/`--remove-on-error`.

## `cookie-jar.md`
- **Purpose/config:** `--cookie-jar` write cookie store on completion.
- **Integration/risks/notes:** Write failures are weakly surfaced unless verbose; operational risk for session persistence.

## `cookie.md`
- **Purpose/config:** `--cookie` dual mode (literal cookie header vs cookie file input).
- **Integration/risks/notes:** Format/domain subtleties and PSL support impact security against super-cookies.

## `create-dirs.md`
- **Purpose/config:** `--create-dirs` local directory creation for output targets.
- **Integration/risks/notes:** Unix mode default documented; distinct from remote-dir creation.

## `create-file-mode.md`
- **Purpose/config:** `--create-file-mode` remote created-file permission mode (octal) for SCP/SFTP/FILE uploads.
- **Integration/risks/notes:** Permission misconfiguration can be security-sensitive.

## `crlf.md`
- **Purpose/config:** `--crlf` LF->CRLF upload conversion.
- **Integration/risks/notes:** Legacy compatibility feature; can corrupt binary/text expectations if misused.

## `crlfile.md`
- **Purpose/config:** `--crlfile` revocation list file for cert checks.
- **Integration/risks/notes:** Security semantics depend on TLS backend CRL handling.

## `curves.md`
- **Purpose/config:** `--curves` explicit elliptic curve list for TLS key exchange.
- **Integration/risks/notes:** OpenSSL-specific tuning; wrong set may reduce interoperability.

## `data-ascii.md`
- **Purpose/config:** `--data-ascii` alias of `--data`.
- **Integration/risks/notes:** Alias documentation must remain synced with primary option behavior.

## `data-binary.md`
- **Purpose/config:** `--data-binary` raw POST payload semantics, file/stdin forms.
- **Integration/risks/notes:** Preserves CRLF/bytes; content-type defaults may surprise without explicit header.

## `data-raw.md`
- **Purpose/config:** `--data-raw` like `--data` but no `@` filename special handling.
- **Integration/risks/notes:** Safer for literal payloads containing `@`.

## `data-urlencode.md`
- **Purpose/config:** `--data-urlencode` multiple syntaxes for encoded form components.
- **Integration/risks/notes:** Syntax overloading (`=`, `@`, `name@file`) is error-prone; name expected pre-encoded.

## `data.md`
- **Purpose/config:** Primary `--data` POST behavior, append semantics, file mode, mutex set.
- **Integration/risks/notes:** Strips CR/LF/NUL when reading `@file`; choosing `--data-binary`/`--data-raw` matters.

## `delegation.md`
- **Purpose/config:** `--delegation` Kerberos delegation policy levels.
- **Integration/risks/notes:** Auth-scope/security-sensitive in enterprise Kerberos deployments.

## `digest.md`
- **Purpose/config:** `--digest` HTTP Digest auth selector.
- **Integration/risks/notes:** Stronger than basic, but still requires correct `--user` usage.

## `disable-eprt.md`
- **Purpose/config:** `--disable-eprt` force PORT fallback for active FTP.
- **Integration/risks/notes:** No effect on IPv6 active FTP where EPRT is required.

## `disable-epsv.md`
- **Purpose/config:** `--disable-epsv` passive FTP EPSV disable.
- **Integration/risks/notes:** No effect on IPv6 where EPSV is required.

## `disable.md`
- **Purpose/config:** `--disable` (`-q`) disables default curlrc loading only when first arg.
- **Integration/risks/notes:** Positional behavior is critical.

## `disallow-username-in-url.md`
- **Purpose/config:** `--disallow-username-in-url` hard-fail on credentialed URLs.
- **Integration/risks/notes:** Security guardrail for runtime-supplied URLs.

## `dns-interface.md`
- **Purpose/config:** `--dns-interface` DNS request egress interface (requires c-ares).
- **Integration/risks/notes:** Build-feature gated; not same scope as `--interface`.

## `dns-ipv4-addr.md`
- **Purpose/config:** `--dns-ipv4-addr` source bind address for IPv4 DNS requests (c-ares).
- **Integration/risks/notes:** Advanced routing/debug option; feature-gated.

## `dns-ipv6-addr.md`
- **Purpose/config:** `--dns-ipv6-addr` source bind address for IPv6 DNS requests (c-ares).
- **Integration/risks/notes:** Same gating/routing caveats as IPv4 variant.

## `dns-servers.md`
- **Purpose/config:** `--dns-servers` override resolver list (c-ares).
- **Integration/risks/notes:** Bypasses system resolver defaults; operational/security implications.

## `doh-cert-status.md`
- **Purpose/config:** `--doh-cert-status` OCSP stapling checks for DoH TLS.
- **Integration/risks/notes:** Backend-limited; separate from normal transfer cert-status settings.

## `doh-insecure.md`
- **Purpose/config:** `--doh-insecure` disable DoH cert verification.
- **Integration/risks/notes:** Security-sensitive; makes DNS resolution channel untrusted.

## `doh-url.md`
- **Purpose/config:** `--doh-url` selects HTTPS DoH endpoint; empty string unsets.
- **Integration/risks/notes:** Bootstrap resolution path and `--resolve` interplay are key for secure pinning.

## `dump-ca-embed.md`
- **Purpose/config:** `--dump-ca-embed` dumps embedded CA bundle then exits.
- **Integration/risks/notes:** Diagnostic/build introspection; empty output when not embedded.

## `dump-header.md`
- **Purpose/config:** `--dump-header` writes protocol headers to file/stdout/stderr (`%`).
- **Integration/risks/notes:** Multi-transfer append behavior and `--create-dirs` support are important scripting details.

## `ech.md`
- **Purpose/config:** `--ech` Encrypted ClientHello mode/config selector (`false/grease/true/hard/ecl:/pn:`).
- **Integration/risks/notes:** Depends on TLS1.3 + DoH/ECH config availability; advanced and failure-prone.

## `egd-file.md`
- **Purpose/config:** Deprecated `--egd-file` entropy socket option.
- **Integration/risks/notes:** Mostly inert in modern builds; legacy OpenSSL context only.

## `engine.md`
- **Purpose/config:** `--engine` selects OpenSSL engine/provider.
- **Integration/risks/notes:** Runtime availability may differ from build listing.

## `etag-compare.md`
- **Purpose/config:** `--etag-compare` conditional request using ETag file.
- **Integration/risks/notes:** Assumes single-line ETag; intended single-URL workflow with `--etag-save`.

## `etag-save.md`
- **Purpose/config:** `--etag-save` captures response ETag to file.
- **Integration/risks/notes:** Works best paired with `--etag-compare`; empty file on no ETag.

## `expect100-timeout.md`
- **Purpose/config:** `--expect100-timeout` wait time for `100-continue` response.
- **Integration/risks/notes:** Decimal parsing rules and upload behavior impact latency/perf.

## `fail-early.md`
- **Purpose/config:** Global `--fail-early` stops multi-transfer run at first transfer failure.
- **Integration/risks/notes:** Does not imply `--fail`; critical for script correctness with many URLs.

## `fail-with-body.md`
- **Purpose/config:** `--fail-with-body` returns error on HTTP >=400 but preserves body.
- **Integration/risks/notes:** Mutex with `--fail`; useful for diagnostics.

## `fail.md`
- **Purpose/config:** `--fail` returns 22 and suppresses body for HTTP errors.
- **Integration/risks/notes:** Not fully fail-safe with some auth flows (401/407 edge cases).

## `false-start.md`
- **Purpose/config:** Deprecated/inert `--false-start`.
- **Integration/risks/notes:** Explicitly states no backend support; should not be relied on.

## `follow.md`
- **Purpose/config:** `--follow` redirect behavior aligned with HTTP method semantics under `--request`.
- **Integration/risks/notes:** Distinct from `--location`; method retention differences are study-critical.

## `form-escape.md`
- **Purpose/config:** `--form-escape` toggles form field escaping mode to backslash.
- **Integration/risks/notes:** Interacts with `--form` parsing and special-char payload safety.

## `form-string.md`
- **Purpose/config:** `--form-string` literal multipart field value (no `@`/`<` magic).
- **Integration/risks/notes:** Safer for untrusted/user-provided text.

## `form.md`
- **Purpose/config:** `--form` multipart upload/mail construction with rich subsyntax (`@`, `<`, `type=`, `filename=`, `headers=`, multiparts, encoders).
- **Integration/risks/notes:** Highest syntax complexity; quoting/escaping and protocol-specific behavior are major error sources.

## `ftp-account.md`
- **Purpose/config:** `--ftp-account` sends ACCT data.
- **Integration/risks/notes:** Niche FTP auth flow.

## `ftp-alternative-to-user.md`
- **Purpose/config:** `--ftp-alternative-to-user` fallback command when USER/PASS auth fails.
- **Integration/risks/notes:** Server-specific interoperability knob.

## `ftp-create-dirs.md`
- **Purpose/config:** `--ftp-create-dirs` creates missing remote directories on FTP/SFTP.
- **Integration/risks/notes:** Distinct from local `--create-dirs`.

## `ftp-method.md`
- **Purpose/config:** `--ftp-method` path traversal strategy (`multicwd/singlecwd/nocwd`).
- **Integration/risks/notes:** Performance vs compatibility tradeoff.

## `ftp-pasv.md`
- **Purpose/config:** `--ftp-pasv` enforces passive mode (mutex with `--ftp-port`).
- **Integration/risks/notes:** Control/data path/network policy implications.

## `ftp-port.md`
- **Purpose/config:** `--ftp-port` active mode endpoint/range configuration.
- **Integration/risks/notes:** NAT/firewall sensitive; syntax includes interface/host/range forms.

## `ftp-pret.md`
- **Purpose/config:** `--ftp-pret` sends non-standard PRET before passive commands.
- **Integration/risks/notes:** Needed only for specific server implementations.

## `ftp-skip-pasv-ip.md`
- **Purpose/config:** `--ftp-skip-pasv-ip` ignores PASV-returned IP and reuses control IP.
- **Integration/risks/notes:** Default-on behavior note is important for debugging legacy expectations.

## `ftp-ssl-ccc-mode.md`
- **Purpose/config:** `--ftp-ssl-ccc-mode` selects active/passive CCC shutdown behavior.
- **Integration/risks/notes:** Relevant only with `--ftp-ssl-ccc`; interop/security tradeoff.

## `ftp-ssl-ccc.md`
- **Purpose/config:** `--ftp-ssl-ccc` clears FTP command channel TLS post-auth.
- **Integration/risks/notes:** Security downgrade for NAT compatibility.

## `ftp-ssl-control.md`
- **Purpose/config:** `--ftp-ssl-control` secures login only, clear data channel.
- **Integration/risks/notes:** Explicit confidentiality tradeoff.

## `get.md`
- **Purpose/config:** `--get` moves `--data*` payload into query string and uses GET/HEAD.
- **Integration/risks/notes:** Method switching behavior with `--head` is key.

## `globoff.md`
- **Purpose/config:** `--globoff` disables URL glob parser.
- **Integration/risks/notes:** Important when URLs include literal `{}`/`[]`.

## `happy-eyeballs-timeout-ms.md`
- **Purpose/config:** `--happy-eyeballs-timeout-ms` IPv6 head-start delay tuning.
- **Integration/risks/notes:** Impacts dual-stack latency and connection strategy.

## `haproxy-clientip.md`
- **Purpose/config:** `--haproxy-clientip` sets client IP in PROXY v1 header.
- **Integration/risks/notes:** Testing/proxy emulation tool; malformed values may still pass as raw string.

## `haproxy-protocol.md`
- **Purpose/config:** `--haproxy-protocol` enables PROXY v1 preface.
- **Integration/risks/notes:** Only relevant when upstream expects it.

## `head.md`
- **Purpose/config:** `--head` header-only/meta retrieval mode.
- **Integration/risks/notes:** Protocol-specific semantics differ (HTTP vs FTP/FILE).

## `header.md`
- **Purpose/config:** `--header` custom request/MIME headers, include `@file` form.
- **Integration/risks/notes:** Powerful but dangerous; redirects can leak headers cross-host unless guarded.

## `help.md`
- **Purpose/config:** `--help` option/category/all/category listing behavior.
- **Integration/risks/notes:** Depends on generated option metadata and categories.

## `hostpubmd5.md`
- **Purpose/config:** `--hostpubmd5` SSH host key pin by MD5 hex.
- **Integration/risks/notes:** MD5 is legacy/weak compared to SHA256 option.

## `hostpubsha256.md`
- **Purpose/config:** `--hostpubsha256` SSH host key pin by base64 SHA256.
- **Integration/risks/notes:** Preferred modern pinning primitive.

## `hsts.md`
- **Purpose/config:** `--hsts` HSTS cache load/save/in-memory behavior and cap.
- **Integration/risks/notes:** Security-critical persistence; file permission hygiene needed.

## `http0.9.md`
- **Purpose/config:** `--http0.9` permit HTTP/0.9 responses.
- **Integration/risks/notes:** Disabled by default for security/sanity; can accept non-HTTP-like responses.

## `http1.0.md`
- **Purpose/config:** `--http1.0` force HTTP/1.0; mutex with other HTTP version selectors.
- **Integration/risks/notes:** Useful for legacy interop testing.

## `http1.1.md`
- **Purpose/config:** `--http1.1` force HTTP/1.1.
- **Integration/risks/notes:** Version negotiation control point.

## `http2-prior-knowledge.md`
- **Purpose/config:** `--http2-prior-knowledge` direct h2 for cleartext HTTP; HTTPS ALPN behavior note since 8.10.0.
- **Integration/risks/notes:** Requires certainty server supports h2 path.

## `http2.md`
- **Purpose/config:** `--http2` use/attempt HTTP/2 (TLS negotiation or Upgrade for HTTP).
- **Integration/risks/notes:** Requires build support; TLS version constraints may need explicit `--tlsv1.2`.

## `http3-only.md`
- **Purpose/config:** `--http3-only` strict QUIC/h3 with no fallback.
- **Integration/risks/notes:** Failure-prone if h3 unavailable; HTTPS-only.

## `http3.md`
- **Purpose/config:** `--http3` h3 preferred with delayed fallback to h1/h2.
- **Integration/risks/notes:** Cannot work through proxies; nuanced parallel fallback behavior.

## `ignore-content-length.md`
- **Purpose/config:** `--ignore-content-length` skip trust in size hints (HTTP header / FTP SIZE).
- **Integration/risks/notes:** Useful for broken servers; impacts progress/size assumptions.

## `insecure.md`
- **Purpose/config:** `--insecure` disables TLS cert or SSH known_hosts verification.
- **Integration/risks/notes:** Major security downgrade; can poison trusted state (HSTS/Alt-Svc).

## `interface.md`
- **Purpose/config:** `--interface` bind transfer to interface/address/host (`if!`, `host!`, `ifhost!`).
- **Integration/risks/notes:** Platform limitations and privilege requirements (e.g., Linux VRF/CAP_NET_RAW).

## `ip-tos.md`
- **Purpose/config:** `--ip-tos` set DSCP/TOS/Traffic Class via numeric or named values.
- **Integration/risks/notes:** Network policy/QoS-sensitive tuning.

## `ipfs-gateway.md`
- **Purpose/config:** `--ipfs-gateway` chooses gateway for IPFS/IPNS URLs.
- **Integration/risks/notes:** Trust model warning is central; remote gateway can tamper unless trustless verification used.

## `ipv4.md`
- **Purpose/config:** `--ipv4` restrict DNS resolution results to IPv4.
- **Integration/risks/notes:** Mutex with `--ipv6`; affects connection strategy only.

## `ipv6.md`
- **Purpose/config:** `--ipv6` restrict DNS resolution results to IPv6.
- **Integration/risks/notes:** Resolver may still return mapped forms on some OSes.

## `json.md`
- **Purpose/config:** `--json` shortcut for JSON POST (`--data-binary` + JSON headers).
- **Integration/risks/notes:** No JSON validation; multi-use concatenates fragments.

## `junk-session-cookies.md`
- **Purpose/config:** `--junk-session-cookies` drop session cookies loaded from file.
- **Integration/risks/notes:** Browser-like “fresh session” behavior for automation.

## `keepalive-cnt.md`
- **Purpose/config:** `--keepalive-cnt` probe-count threshold for TCP keepalive failures.
- **Integration/risks/notes:** OS support matrix matters; ineffective with `--no-keepalive`.

## `keepalive-time.md`
- **Purpose/config:** `--keepalive-time` idle/probe interval tuning.
- **Integration/risks/notes:** OS socket-option support dependent; interacts with `keepalive-cnt`.

## `key-type.md`
- **Purpose/config:** `--key-type` private key format selector.
- **Integration/risks/notes:** Wrong type triggers auth failures.

## `key.md`
- **Purpose/config:** `--key` private key file/PKCS#11 URI; SSH defaults listed.
- **Integration/risks/notes:** Backend-specific behavior (Schannel ignore for TLS) is critical.

## `knownhosts.md`
- **Purpose/config:** `--knownhosts` custom known_hosts file path for SCP/SFTP.
- **Integration/risks/notes:** Security-critical SSH host identity control.

## `krb.md`
- **Purpose/config:** Deprecated `--krb` Kerberos level option; now no-op.
- **Integration/risks/notes:** Legacy docs retained for compatibility awareness.

## `libcurl.md`
- **Purpose/config:** Global `--libcurl` emits equivalent C libcurl source.
- **Integration/risks/notes:** Valuable migration/debug aid; output correctness depends on option mapping coverage.

## `limit-rate.md`
- **Purpose/config:** `--limit-rate` throughput cap with suffixes/fractions.
- **Integration/risks/notes:** Averaged limiting and precedence interplay with `--speed-limit`.

## `list-only.md`
- **Purpose/config:** `--list-only` name-focused listing semantics across FTP/SFTP/POP3/FILE.
- **Integration/risks/notes:** Protocol-specific command substitution details matter for scripting.

## `local-port.md`
- **Purpose/config:** `--local-port` local source port/range preference.
- **Integration/risks/notes:** Too-narrow ranges can cause connection failures.

## `location-trusted.md`
- **Purpose/config:** `--location-trusted` redirect-following while forwarding credentials/secrets cross-host.
- **Integration/risks/notes:** Explicitly high security risk; only for controlled scenarios.

## `location.md`
- **Purpose/config:** `--location` redirect handling, auth/cookie forwarding constraints, method rewrite behavior.
- **Integration/risks/notes:** Widely used; interaction with `--request` and `--post30x` flags is core study item.

## `login-options.md`
- **Purpose/config:** `--login-options` protocol-specific auth options for IMAP/POP3/SMTP/LDAP context notes.
- **Integration/risks/notes:** Contains plain-login caveat (`AUTH=+LOGIN`) with password exposure risk.

## `mail-auth.md`
- **Purpose/config:** `--mail-auth` SMTP AUTH identity address.
- **Integration/risks/notes:** Specific to relaying/auth semantics.

## `mail-from.md`
- **Purpose/config:** `--mail-from` SMTP sender address.
- **Integration/risks/notes:** Core envelope setting for SMTP operations.

## `mail-rcpt-allowfails.md`
- **Purpose/config:** `--mail-rcpt-allowfails` continue despite some RCPT failures.
- **Integration/risks/notes:** Behavior when all recipients fail is explicitly defined.

## `mail-rcpt.md`
- **Purpose/config:** `--mail-rcpt` recipient(s), including VRFY/EXPN usage notes.
- **Integration/risks/notes:** Multi-use append semantics important.

## `mainpage.idx`
- **Purpose/config:** Ordered include list for top-level manpage sections; `%options` insertion point.
- **Integration/risks/notes:** Primary document assembly topology; order changes alter final manpage structure.

## `manual.md`
- **Purpose/config:** `--manual` displays full huge help.
- **Integration/risks/notes:** Depends on generated help/man content consistency.

## `max-filesize.md`
- **Purpose/config:** `--max-filesize` download size guard with suffix/fraction support and decompression-aware behavior.
- **Integration/risks/notes:** Version-history caveats are crucial for legacy script expectations.

## `max-redirs.md`
- **Purpose/config:** `--max-redirs` cap redirect count (supports `-1` unlimited).
- **Integration/risks/notes:** Safety control for redirect loops.

## `max-time.md`
- **Purpose/config:** `--max-time` per-transfer total time cap with decimals.
- **Integration/risks/notes:** Retry interactions require `--retry-max-time` for overall window control.

## `metalink.md`
- **Purpose/config:** Deprecated `--metalink`; feature removed/disabled for security reasons.
- **Integration/risks/notes:** Important historical compatibility marker.

## `mptcp.md`
- **Purpose/config:** `--mptcp` enables Multipath TCP where supported.
- **Integration/risks/notes:** Linux kernel/server capability dependent; falls back to TCP.

## `negotiate.md`
- **Purpose/config:** `--negotiate` SPNEGO auth toggle; requires dummy `--user`.
- **Integration/risks/notes:** Build-feature dependent (GSS-API/SSPI).

## `netrc-file.md`
- **Purpose/config:** `--netrc-file` explicit netrc path override.
- **Integration/risks/notes:** Mutex/interaction with `--netrc` semantics important.

## `netrc-optional.md`
- **Purpose/config:** `--netrc-optional` opportunistic netrc use.
- **Integration/risks/notes:** Less strict auth source requirement than `--netrc`.

## `netrc.md`
- **Purpose/config:** `--netrc` mandatory netrc credential loading behavior and lookup rules.
- **Integration/risks/notes:** Credential-scope semantics across protocol/port and precedence rules matter for security.

## `next.md`
- **Purpose/config:** `--next` operation divider; resets local options, retains globals.
- **Integration/risks/notes:** Critical for multi-operation command design.

## `no-alpn.md`
- **Purpose/config:** `--no-alpn` disables ALPN TLS extension.
- **Integration/risks/notes:** Can impact HTTP/2 negotiation; negated-option naming convention noted.

## `no-buffer.md`
- **Purpose/config:** `--no-buffer` disables stdout buffering.
- **Integration/risks/notes:** Useful for streaming/real-time consumption.

## `no-clobber.md`
- **Purpose/config:** `--no-clobber` avoids overwriting output files, auto suffixes.
- **Integration/risks/notes:** Conflicts with resume (`--continue-at`).

## `no-keepalive.md`
- **Purpose/config:** `--no-keepalive` disables TCP keepalive probes.
- **Integration/risks/notes:** Overrides keepalive tuning options.

## `no-npn.md`
- **Purpose/config:** `--no-npn` documented as no-op/deprecated.
- **Integration/risks/notes:** Retained for compatibility; avoid relying on effect.

## `no-progress-meter.md`
- **Purpose/config:** `--no-progress-meter` hides meter without full silence.
- **Integration/risks/notes:** Better UX choice than `--silent` when diagnostics needed.

## `no-sessionid.md`
- **Purpose/config:** `--no-sessionid` disables TLS session-ID cache reuse.
- **Integration/risks/notes:** Workaround for broken TLS stacks; performance impact possible.

## `noproxy.md`
- **Purpose/config:** `--noproxy` explicit bypass host/CIDR list; can override env behavior.
- **Integration/risks/notes:** Matching rules and CIDR support are scripting/security-relevant.

## `ntlm-wb.md`
- **Purpose/config:** Deprecated `--ntlm-wb` external winbind helper path.
- **Integration/risks/notes:** Legacy only.

## `ntlm.md`
- **Purpose/config:** `--ntlm` NTLM auth selector.
- **Integration/risks/notes:** Legacy/proprietary auth with security/interoperability concerns.

## `oauth2-bearer.md`
- **Purpose/config:** `--oauth2-bearer` bearer token auth across multiple protocols.
- **Integration/risks/notes:** Token handling sensitivity; requires matching user/context.

## `out-null.md`
- **Purpose/config:** `--out-null` portable sink for response bytes.
- **Integration/risks/notes:** Efficient alternative to `/dev/null`/`nul`; per-URL behavior.

## `output-dir.md`
- **Purpose/config:** `--output-dir` target directory prefix for output-related options.
- **Integration/risks/notes:** Requires directory existence unless `--create-dirs`.

## `output.md`
- **Purpose/config:** `--output` filename mapping, glob placeholders, per-URL association, stdout override.
- **Integration/risks/notes:** Rich glob name support and ordering rules are common scripting pitfalls.

## `parallel-immediate.md`
- **Purpose/config:** Global `--parallel-immediate` favors immediate new connections over waiting for multiplexing.
- **Integration/risks/notes:** Throughput/connection-count tradeoff tuning.

## `parallel-max-host.md`
- **Purpose/config:** Global `--parallel-max-host` per-target concurrency cap.
- **Integration/risks/notes:** Queued transfers still appear started; affects observability.

## `parallel-max.md`
- **Purpose/config:** Global `--parallel-max` total concurrent transfer cap.
- **Integration/risks/notes:** Primary control for resource pressure.

## `parallel.md`
- **Purpose/config:** Global `--parallel` enables concurrent transfer engine.
- **Integration/risks/notes:** Changes progress display and scheduling model.

## `pass.md`
- **Purpose/config:** `--pass` passphrase for TLS/SSH private key.
- **Integration/risks/notes:** Secret handling concern on command line.

## `path-as-is.md`
- **Purpose/config:** `--path-as-is` disables path normalization (`/../`, `/./` squashing).
- **Integration/risks/notes:** Useful for testing/proxy edge cases; can request unusual paths.

## `pinnedpubkey.md`
- **Purpose/config:** `--pinnedpubkey` TLS public-key pinning by file or `sha256//...`.
- **Integration/risks/notes:** Security-hardening option independent of CA validation mode.

## `post301.md`
- **Purpose/config:** `--post301` keep POST on 301 when following redirects.
- **Integration/risks/notes:** Alters browser-like default behavior; only relevant with redirects.

## `post302.md`
- **Purpose/config:** `--post302` keep POST on 302 redirects.
- **Integration/risks/notes:** Same method-preservation concern as 301 variant.

## `post303.md`
- **Purpose/config:** `--post303` keep POST on 303 (explicit RFC-violating mode).
- **Integration/risks/notes:** High compatibility sensitivity; use deliberately.

## `preproxy.md`
- **Purpose/config:** `--preproxy` chained SOCKS-before-HTTP(S)-proxy configuration.
- **Integration/risks/notes:** Complex proxy path with URI-decoded credentials.

## `progress-bar.md`
- **Purpose/config:** Global `--progress-bar` alternate concise progress UI.
- **Integration/risks/notes:** Presentation-only but important for UX in scripts/TTY.

## `proto-default.md`
- **Purpose/config:** `--proto-default` default scheme for schemeless URLs.
- **Integration/risks/notes:** Changes protocol-guessing behavior; can harden predictability.

## `proto-redir.md`
- **Purpose/config:** `--proto-redir` redirect-protocol allow/deny policy.
- **Integration/risks/notes:** Security boundary control; `all` can be dangerous.

## `proto.md`
- **Purpose/config:** `--proto` base protocol allowlist/denylist DSL (`+/-/=` modifiers).
- **Integration/risks/notes:** Core security hardening control; warnings for unknown protocols aid portability.

## `proxy-anyauth.md`
- **Purpose/config:** `--proxy-anyauth` auto-select proxy auth mechanism.
- **Integration/risks/notes:** May incur extra round-trip.

## `proxy-basic.md`
- **Purpose/config:** `--proxy-basic` force basic auth to proxy.
- **Integration/risks/notes:** Default/probably weakest proxy auth.

## `proxy-ca-native.md`
- **Purpose/config:** `--proxy-ca-native` native CA store for HTTPS proxy verification.
- **Integration/risks/notes:** Proxy-context counterpart of `--ca-native`; same backend caveats.

## `proxy-cacert.md`
- **Purpose/config:** `--proxy-cacert` CA bundle for HTTPS proxy trust.
- **Integration/risks/notes:** Enables split trust between proxy and origin.

## `proxy-capath.md`
- **Purpose/config:** `--proxy-capath` CA directory for HTTPS proxy trust.
- **Integration/risks/notes:** OpenSSL rehash/path separator details matter.

## `proxy-cert-type.md`
- **Purpose/config:** `--proxy-cert-type` client-cert type for HTTPS proxy auth.
- **Integration/risks/notes:** Backend defaults/PKCS#11 interactions parallel origin cert behavior.

## `proxy-cert.md`
- **Purpose/config:** `--proxy-cert` client certificate for HTTPS proxy.
- **Integration/risks/notes:** Requires key/password coordination; sensitive credential path.

## `proxy-ciphers.md`
- **Purpose/config:** `--proxy-ciphers` TLS<=1.2 cipher suites to proxy.
- **Integration/risks/notes:** Proxy leg hardening/interoperability tuning.

## `proxy-crlfile.md`
- **Purpose/config:** `--proxy-crlfile` CRL checks for HTTPS proxy cert chain.
- **Integration/risks/notes:** Security control depends on backend CRL implementation.

## `proxy-digest.md`
- **Purpose/config:** `--proxy-digest` digest auth for proxy.
- **Integration/risks/notes:** Proxy-auth selection option.

## `proxy-header.md`
- **Purpose/config:** `--proxy-header` custom headers for proxy requests only.
- **Integration/risks/notes:** Helps segregate proxy vs origin headers; supports `@file`.

## `proxy-http2.md`
- **Purpose/config:** `--proxy-http2` negotiate h2 with HTTPS proxy.
- **Integration/risks/notes:** No effect outside HTTPS proxy context.

## `proxy-insecure.md`
- **Purpose/config:** `--proxy-insecure` disable HTTPS proxy cert verification.
- **Integration/risks/notes:** Explicit security downgrade for proxy leg.

## `proxy-key-type.md`
- **Purpose/config:** `--proxy-key-type` private key format for proxy client key.
- **Integration/risks/notes:** Mis-match causes proxy-auth failures.

## `proxy-key.md`
- **Purpose/config:** `--proxy-key` private key for HTTPS proxy client cert.
- **Integration/risks/notes:** Sensitive key path handling.

## `proxy-negotiate.md`
- **Purpose/config:** `--proxy-negotiate` SPNEGO auth with proxy.
- **Integration/risks/notes:** Enterprise proxy auth feature.

## `proxy-ntlm.md`
- **Purpose/config:** `--proxy-ntlm` NTLM auth with proxy.
- **Integration/risks/notes:** Legacy/proprietary auth caveats apply.

## `proxy-pass.md`
- **Purpose/config:** `--proxy-pass` private key passphrase for HTTPS proxy auth.
- **Integration/risks/notes:** Secret exposure risk on CLI.

## `proxy-pinnedpubkey.md`
- **Purpose/config:** `--proxy-pinnedpubkey` key pinning for proxy certificate.
- **Integration/risks/notes:** Notes historical bug before 8.10.0; security-hardening option.

## `proxy-service-name.md`
- **Purpose/config:** `--proxy-service-name` SPNEGO service principal hint for proxy auth.
- **Integration/risks/notes:** Kerberos/SPNEGO environment-specific.

## `proxy-ssl-allow-beast.md`
- **Purpose/config:** `--proxy-ssl-allow-beast` relax TLS1.0 BEAST mitigation for proxy leg.
- **Integration/risks/notes:** Security reduction for compatibility.

## `proxy-ssl-auto-client-cert.md`
- **Purpose/config:** `--proxy-ssl-auto-client-cert` Schannel auto client cert for proxy.
- **Integration/risks/notes:** Privacy/selection risks parallel origin-side auto-cert.

## `proxy-tls13-ciphers.md`
- **Purpose/config:** `--proxy-tls13-ciphers` TLS1.3 cipher suite selection to HTTPS proxy.
- **Integration/risks/notes:** Backend/version support matrix important.

## `proxy-tlsauthtype.md`
- **Purpose/config:** `--proxy-tlsauthtype` TLS auth type (SRP) for HTTPS proxy.
- **Integration/risks/notes:** Build-feature dependent; niche usage.

## `proxy-tlspassword.md`
- **Purpose/config:** `--proxy-tlspassword` TLS auth password for proxy.
- **Integration/risks/notes:** Requires paired `--proxy-tlsuser`; not for TLS1.3.

## `proxy-tlsuser.md`
- **Purpose/config:** `--proxy-tlsuser` TLS auth username for proxy.
- **Integration/risks/notes:** Requires `--proxy-tlspassword`; TLS1.3 limitation.

## `proxy-tlsv1.md`
- **Purpose/config:** `--proxy-tlsv1` minimum TLS1.x for HTTPS proxy.
- **Integration/risks/notes:** Proxy-leg version floor control.

## `proxy-user.md`
- **Purpose/config:** `--proxy-user` proxy credentials (`user:password`) with SSPI `-U :` note.
- **Integration/risks/notes:** Command-line secret visibility caveat explicitly documented.

## `proxy.md`
- **Purpose/config:** `--proxy` primary proxy endpoint option with scheme semantics and capability notes.
- **Integration/risks/notes:** Central proxy behavior switch; interacts with FTP mode, tunneling, env overrides.

## `proxy1.0.md`
- **Purpose/config:** `--proxy1.0` force HTTP/1.0 proxy CONNECT behavior.
- **Integration/risks/notes:** Legacy interoperability option.

## `proxytunnel.md`
- **Purpose/config:** `--proxytunnel` use CONNECT tunneling through HTTP proxy.
- **Integration/risks/notes:** Needed for non-HTTP protocol transparency over proxy; headers can be suppressed separately.

## `pubkey.md`
- **Purpose/config:** `--pubkey` SSH public key file for SCP/SFTP auth.
- **Integration/risks/notes:** Usually auto-derived from private key when supported.

## `quote.md`
- **Purpose/config:** `--quote` pre/post transfer FTP/SFTP command injection facility.
- **Integration/risks/notes:** Very powerful and error-prone; protocol-specific parsing/escaping rules are crucial.

## `random-file.md`
- **Purpose/config:** Deprecated `--random-file`, now ignored.
- **Integration/risks/notes:** Legacy OpenSSL entropy seeding only.

## `range.md`
- **Purpose/config:** `--range` partial retrieval syntax across HTTP/FTP/SFTP/FILE.
- **Integration/risks/notes:** Multi-range response parsing responsibility left to caller; mutex with `--continue-at`.

## `rate.md`
- **Purpose/config:** Global `--rate` transfer-start frequency limiter (`N/U` with optional unit counts).
- **Integration/risks/notes:** Serial-transfer only; retries use separate delay logic.

## `raw.md`
- **Purpose/config:** `--raw` disables internal HTTP transfer/content decoding.
- **Integration/risks/notes:** Needed for exact wire-level payload handling.

## `referer.md`
- **Purpose/config:** `--referer` sets HTTP Referer with optional `;auto` redirect propagation.
- **Integration/risks/notes:** Privacy/traceability implications.

## `remote-header-name.md`
- **Purpose/config:** `--remote-header-name` (`-J`) uses server `Content-Disposition` filename with `-O`.
- **Integration/risks/notes:** Filename trust/security risk (especially Windows) is explicitly called out.

## `remote-name-all.md`
- **Purpose/config:** `--remote-name-all` makes all URLs behave as `--remote-name`.
- **Integration/risks/notes:** Can be locally disabled with `-o -` / `--no-remote-name`.

## `remote-name.md`
- **Purpose/config:** `--remote-name` (`-O`) saves using URL-derived filename.
- **Integration/risks/notes:** Overwrite behavior and slash-ending fallback changes since 8.10.0 are key.

## `remote-time.md`
- **Purpose/config:** `--remote-time` applies remote timestamp to local output file.
- **Integration/risks/notes:** Metadata-preservation convenience for sync workflows.

## `remove-on-error.md`
- **Purpose/config:** `--remove-on-error` deletes partial regular output files on transfer failure.
- **Integration/risks/notes:** Mutex with `--continue-at`; reduces partial-file hazards.

## `request-target.md`
- **Purpose/config:** `--request-target` custom HTTP request target path/token.
- **Integration/risks/notes:** Verbatim insertion includes control-char risk if untrusted input.

## `request.md`
- **Purpose/config:** `--request` custom method/command for HTTP/FTP/POP3/IMAP/SMTP.
- **Integration/risks/notes:** Changes method token, not full behavior model; easy to misuse vs dedicated options.

## `resolve.md`
- **Purpose/config:** `--resolve` host:port -> address mapping override with wildcard and timed entries.
- **Integration/risks/notes:** Powerful DNS override for testing/pinning; exact host/port matching is critical.

## `retry-all-errors.md`
- **Purpose/config:** `--retry-all-errors` broad retry policy extension for `--retry`.
- **Integration/risks/notes:** High duplicate-data risk with redirected IO; strong warning documented.

## `retry-connrefused.md`
- **Purpose/config:** `--retry-connrefused` treats ECONNREFUSED as transient.
- **Integration/risks/notes:** Narrow retry policy extension.

## `retry-delay.md`
- **Purpose/config:** `--retry-delay` fixed sleep between retries (overrides exponential backoff).
- **Integration/risks/notes:** Decimal seconds support/version note relevant for precise pacing.

## `retry-max-time.md`
- **Purpose/config:** `--retry-max-time` total retry window cap across attempts + delays.
- **Integration/risks/notes:** Does not preempt an already started transfer; pair with `--max-time` as needed.

## `retry.md`
- **Purpose/config:** `--retry` transient failure retries and built-in backoff policy.
- **Integration/risks/notes:** Specific HTTP/FTP timeout codes included; `Retry-After` compliance noted.

## `sasl-authzid.md`
- **Purpose/config:** `--sasl-authzid` sets SASL PLAIN authorization identity.
- **Integration/risks/notes:** Can grant access to delegated/shared mailboxes depending on server policy.

## `sasl-ir.md`
- **Purpose/config:** `--sasl-ir` enables SASL initial response.
- **Integration/risks/notes:** Auth-flow optimization/compatibility toggle.

## `service-name.md`
- **Purpose/config:** `--service-name` sets SPNEGO service name.
- **Integration/risks/notes:** Kerberos principal matching detail.

## `show-error.md`
- **Purpose/config:** Global `--show-error` prints error even with `--silent`.
- **Integration/risks/notes:** Important for quiet-but-observable scripts.

## `show-headers.md`
- **Purpose/config:** `--show-headers` includes response headers in output stream.
- **Integration/risks/notes:** Output-mixing implications; old name `--include` compatibility note.

## `sigalgs.md`
- **Purpose/config:** `--sigalgs` explicit TLS signature algorithm list (OpenSSL-focused).
- **Integration/risks/notes:** Advanced TLS interoperability/security tuning; misconfig can break handshakes.

## `silent.md`
- **Purpose/config:** `--silent` suppresses progress/warnings/errors while still outputting data.
- **Integration/risks/notes:** Pair with `--show-error` to avoid invisible failures.

## `skip-existing.md`
- **Purpose/config:** `--skip-existing` skips download when target file already exists.
- **Integration/risks/notes:** Existence-only check can preserve incomplete/corrupt local files.

## `socks4.md`
- **Purpose/config:** `--socks4` SOCKS4 proxy (local hostname resolution).
- **Integration/risks/notes:** Largely superseded by `--proxy socks4://...`; mutex with other proxy selectors.

## `socks4a.md`
- **Purpose/config:** `--socks4a` SOCKS4a proxy (proxy-side hostname resolution).
- **Integration/risks/notes:** Also superseded by proxy URI scheme usage.

## `socks5-basic.md`
- **Purpose/config:** `--socks5-basic` force username/password auth for SOCKS5.
- **Integration/risks/notes:** Auth-mode toggle with `--socks5-gssapi`.

## `socks5-gssapi-nec.md`
- **Purpose/config:** `--socks5-gssapi-nec` compatibility mode for non-RFC NEC GSS negotiation.
- **Integration/risks/notes:** Interop escape hatch for specific server behavior.

## `socks5-gssapi-service.md`
- **Purpose/config:** `--socks5-gssapi-service` service name for SOCKS GSS auth.
- **Integration/risks/notes:** Kerberos naming correctness needed.

## `socks5-gssapi.md`
- **Purpose/config:** `--socks5-gssapi` enable GSS-API auth with SOCKS5.
- **Integration/risks/notes:** Build support dependent; auth preference control.

## `socks5-hostname.md`
- **Purpose/config:** `--socks5-hostname` SOCKS5 with proxy-side name resolution.
- **Integration/risks/notes:** Superseded by `socks5h://` URI in `--proxy`; mutex constraints apply.

## `socks5.md`
- **Purpose/config:** `--socks5` SOCKS5 with local name resolution.
- **Integration/risks/notes:** Not compatible with FTPS/LDAP per doc; superseded by proxy URI mode.

## `speed-limit.md`
- **Purpose/config:** `--speed-limit` low-throughput threshold to trigger abort.
- **Integration/risks/notes:** Effective only with `--speed-time` windowing semantics.

## `speed-time.md`
- **Purpose/config:** `--speed-time` duration window for `--speed-limit` enforcement.
- **Integration/risks/notes:** Applies to transfer rate, not connection setup latency.

## `ssl-allow-beast.md`
- **Purpose/config:** `--ssl-allow-beast` disables TLS1.0 BEAST workaround.
- **Integration/risks/notes:** Explicit security weakening for compatibility.

## `ssl-auto-client-cert.md`
- **Purpose/config:** `--ssl-auto-client-cert` Schannel auto client cert selection.
- **Integration/risks/notes:** Privacy/surprise cert disclosure risk.

## `ssl-no-revoke.md`
- **Purpose/config:** `--ssl-no-revoke` disables Schannel revocation checks.
- **Integration/risks/notes:** Security downgrade.

## `ssl-reqd.md`
- **Purpose/config:** `--ssl-reqd` require STARTTLS-like upgrade for supported protocols.
- **Integration/risks/notes:** Stronger than opportunistic `--ssl`; backend-specific LDAP handling documented.

## `ssl-revoke-best-effort.md`
- **Purpose/config:** `--ssl-revoke-best-effort` Schannel revocation-softening for offline/missing DP.
- **Integration/risks/notes:** Security/availability tradeoff.

## `ssl-sessions.md`
- **Purpose/config:** Experimental `--ssl-sessions` import/export session tickets file for reuse and 0-RTT enablement.
- **Integration/risks/notes:** Requires SSLS-EXPORT build feature; replay/security considerations with early data.

## `ssl.md`
- **Purpose/config:** `--ssl` opportunistic TLS upgrade mode.
- **Integration/risks/notes:** Marked insecure vs `--ssl-reqd` due to fallback to cleartext.

## `sslv2.md`
- **Purpose/config:** Deprecated `--sslv2`, now ignored.
- **Integration/risks/notes:** Historical compatibility only; insecure protocol.

## `sslv3.md`
- **Purpose/config:** Deprecated `--sslv3`, now ignored.
- **Integration/risks/notes:** Historical compatibility only; insecure protocol.

## `stderr.md`
- **Purpose/config:** Global `--stderr` redirects stderr stream to file/stdout.
- **Integration/risks/notes:** Useful for separating data and diagnostics in scripts.

## `styled-output.md`
- **Purpose/config:** Global `--styled-output` enables terminal styling for HTTP headers.
- **Integration/risks/notes:** Platform capability caveat (not Windows build).

## `suppress-connect-headers.md`
- **Purpose/config:** `--suppress-connect-headers` hides proxy CONNECT response headers in normal header outputs.
- **Integration/risks/notes:** Only affects header-output paths, not debug traces/stats.

## `tcp-fastopen.md`
- **Purpose/config:** `--tcp-fastopen` enables TCP Fast Open.
- **Integration/risks/notes:** Benefits depend on prior connection/server support.

## `tcp-nodelay.md`
- **Purpose/config:** `--tcp-nodelay` toggles Nagle algorithm setting.
- **Integration/risks/notes:** Default-on behavior noted; tuning can affect latency vs packet efficiency.

## `telnet-option.md`
- **Purpose/config:** `--telnet-option` sets TELNET negotiation variables (`TTYPE`, `XDISPLOC`, `NEW_ENV`).
- **Integration/risks/notes:** Niche protocol support; parser format strict.

## `tftp-blksize.md`
- **Purpose/config:** `--tftp-blksize` sets TFTP block size >=512.
- **Integration/risks/notes:** Interop/performance tuning for TFTP servers.

## `tftp-no-options.md`
- **Purpose/config:** `--tftp-no-options` disables TFTP option negotiation.
- **Integration/risks/notes:** Compatibility mode for legacy servers; ignores `--tftp-blksize`.

## `time-cond.md`
- **Purpose/config:** `--time-cond` conditional transfer based on mtime/date expression.
- **Integration/risks/notes:** Flexible parsing with filename fallback; missing file only warns.

## `tls-earlydata.md`
- **Purpose/config:** `--tls-earlydata` enables TLS1.3 0-RTT where session supports it.
- **Integration/risks/notes:** Replay-risk warning is central; backend support is selective.

## `tls-max.md`
- **Purpose/config:** `--tls-max` sets TLS version ceiling.
- **Integration/risks/notes:** Must be combined with minimum selector (`tlsv1.x`) for bounded ranges.

## `tls13-ciphers.md`
- **Purpose/config:** `--tls13-ciphers` TLS1.3 cipher suite selection.
- **Integration/risks/notes:** Backend/version gating and legacy behavior notes are important.

## `tlsauthtype.md`
- **Purpose/config:** `--tlsauthtype` TLS auth mechanism (`SRP`).
- **Integration/risks/notes:** Build support dependent; niche auth path.

## `tlspassword.md`
- **Purpose/config:** `--tlspassword` TLS auth password.
- **Integration/risks/notes:** Requires `--tlsuser`; not usable with TLS1.3.

## `tlsuser.md`
- **Purpose/config:** `--tlsuser` TLS auth username.
- **Integration/risks/notes:** Requires `--tlspassword`; TLS1.3 limitation.

## `tlsv1.0.md`
- **Purpose/config:** `--tlsv1.0` sets minimum TLS version to 1.0 (not strict-only).
- **Integration/risks/notes:** Historical documentation mismatch clarified; use `--tls-max` for strict ceilings.

## `tlsv1.1.md`
- **Purpose/config:** `--tlsv1.1` sets minimum TLS version to 1.1 (not strict-only).
- **Integration/risks/notes:** Same min-version semantics caveat as `tlsv1.0`; ceiling via `--tls-max`.

