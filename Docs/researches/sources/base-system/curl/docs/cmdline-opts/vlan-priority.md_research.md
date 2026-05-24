# Research: sources/base-system/curl/docs/cmdline-opts/vlan-priority.md

Source group: `group-001317-c4e1ffa14081`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/curl/docs/cmdline-opts/tlsv1.2.md`
- Purpose: Documents `--tlsv1.2` as a TLS minimum-version selector (TLS 1.2 or newer).
- Important symbols/config: `Long: tlsv1.2`, `Help: TLSv1.2 or greater`, `Protocols: TLS`, `Multi: mutex`, added in `7.34.0`; see also `--tlsv1.3`, `--tls-max`.
- Dependencies/integration: Affects TLS handshake behavior only; practical pairing with `--tls-max` to define both floor and ceiling.
- Risks: Historical behavior differed by TLS backend (previously interpreted as “only 1.2” in some builds); relying on old semantics can break compatibility/security intent.
- Study notes: Treat this as “minimum version”, not exact version pinning.

## `sources/base-system/curl/docs/cmdline-opts/tlsv1.3.md`
- Purpose: Documents `--tlsv1.3` as minimum TLS version 1.3.
- Important symbols/config: `Long: tlsv1.3`, `Help: TLSv1.3 or greater`, `Protocols: TLS`, `Multi: mutex`, added `7.52.0`.
- Dependencies/integration: No effect on non-TLS connections, including QUIC/HTTP3 transfers per doc note.
- Risks: Backend support is not universal; option may fail or be unavailable depending on TLS library.
- Study notes: Use with `--tls-max` when strict range control is needed.

## `sources/base-system/curl/docs/cmdline-opts/tlsv1.md`
- Purpose: Base TLS minimum switch (`--tlsv1`), meaning TLS 1.0+.
- Important symbols/config: short `-1`, `Tags: Versions`, `Mutexed: tlsv1.1 tlsv1.2 tlsv1.3`, `Requires: TLS`, added `7.9.2`.
- Dependencies/integration: Mutually exclusive with finer-grained TLS version flags.
- Risks: Weak minimum by modern standards; allowing TLS 1.0 may violate policy/compliance.
- Study notes: Prefer newer minimums (`--tlsv1.2`/`--tlsv1.3`) in hardened configs.

## `sources/base-system/curl/docs/cmdline-opts/tr-encoding.md`
- Purpose: Requests compressed `Transfer-Encoding` and auto-decompresses.
- Important symbols/config: `--tr-encoding`, HTTP-only, boolean, added `7.21.6`.
- Dependencies/integration: Alternative to `--compressed` (`Content-Encoding`) path.
- Risks: Largely legacy; doc explicitly says it is often not what users want now.
- Study notes: Prefer `--compressed` for modern HTTP compression workflows.

## `sources/base-system/curl/docs/cmdline-opts/trace-ascii.md`
- Purpose: Full trace output without hex dump for readability.
- Important symbols/config: `--trace-ascii <file>`, `Mutexed: trace verbose`, global scope, `-` => stdout, `%` => stderr.
- Dependencies/integration: Works with trace enhancers like `--trace-time`, `--trace-ids`, `--trace-config`.
- Risks: Sensitive data exposure in logs (credentials/payloads).
- Study notes: Good human-readable debugging mode when binary hex is unnecessary.

## `sources/base-system/curl/docs/cmdline-opts/trace-config.md`
- Purpose: Selects trace components to include in trace/verbose output.
- Important symbols/config: `--trace-config <string>`, comma-separated, case-insensitive, `all` keyword; `ids`/`time` can replace separate flags.
- Dependencies/integration: Extends `--trace`/`--verbose`; references `curl_global_trace(3)` for component catalog.
- Risks: Over-collection can leak sensitive internals and produce high-volume logs.
- Study notes: Prefer targeted component sets for reproducible diagnostics.

## `sources/base-system/curl/docs/cmdline-opts/trace-ids.md`
- Purpose: Prefixes trace/verbose lines with transfer and connection IDs.
- Important symbols/config: `--trace-ids`, boolean, global, added `8.2.0`.
- Dependencies/integration: Useful with parallel/multi-transfer logs to correlate events.
- Risks: Minimal functional risk; operationally can still expose metadata.
- Study notes: Pair with `--trace-time` for sequence reconstruction.

## `sources/base-system/curl/docs/cmdline-opts/trace-time.md`
- Purpose: Adds timestamps to each trace/verbose line.
- Important symbols/config: `--trace-time`, boolean, global, added `7.14.0`.
- Dependencies/integration: Used alongside `--trace`/`--trace-ascii`/`--verbose`.
- Risks: Timestamped logs can reveal activity timing patterns.
- Study notes: Baseline flag for latency/event-order debugging.

## `sources/base-system/curl/docs/cmdline-opts/trace.md`
- Purpose: Full debug trace (includes hex + descriptive info) to file/stdout/stderr.
- Important symbols/config: `--trace <file>`, `Mutexed: verbose trace-ascii`, global, single.
- Dependencies/integration: Primary deep-debug mechanism; enhanced by `--trace-config`, `--trace-time`, `--trace-ids`.
- Risks: High sensitivity of recorded data.
- Study notes: Use when `--verbose` detail is insufficient.

## `sources/base-system/curl/docs/cmdline-opts/unix-socket.md`
- Purpose: Route HTTP connection through a Unix domain socket instead of network host:port path.
- Important symbols/config: `--unix-socket <path>`, HTTP protocol, connection category.
- Dependencies/integration: Local IPC-style integration (e.g., daemon API sockets); proxy-over-UDS handled via `--proxy`.
- Risks: Path/permission errors; portability limits on non-Unix environments.
- Study notes: Useful for local service endpoints (Docker-style sockets, local agents).

## `sources/base-system/curl/docs/cmdline-opts/upload-file.md`
- Purpose: Upload local file(s) to remote URL (`-T/--upload-file`).
- Important symbols/config: per-URL semantics, supports globbing, stdin via `-`, non-blocking stdin via `.`, HTTP implies `PUT`.
- Dependencies/integration: Interacts with URL parsing, remote path rules, output options for response capture, SMTP expects RFC 5322 payload.
- Risks: Remote filename ambiguity without trailing `/`; shell/glob surprises; accidental credential/data leakage in upload content.
- Study notes: Since `8.21.0`, named upload globs can be reused in output naming (`#<name>`).

## `sources/base-system/curl/docs/cmdline-opts/upload-flags.md`
- Purpose: Sets IMAP-specific flags on uploaded messages.
- Important symbols/config: `--upload-flags <flags>`, IMAP-only, comma list, case-sensitive, negation with `-` prefix.
- Dependencies/integration: Designed to be used with `--upload-file` during IMAP uploads.
- Risks: Incorrect flags can alter mailbox state unexpectedly.
- Study notes: Accepted flags currently: `answered`, `deleted`, `draft`, `flagged`, `seen`.

## `sources/base-system/curl/docs/cmdline-opts/url-query.md`
- Purpose: Appends query data to URL query component.
- Important symbols/config: `--url-query <data>`, `Multi: append`, syntax mirrors `--data-urlencode`; leading `+` means raw unencoded tail.
- Dependencies/integration: Bridges request-construction with URL encoding behavior.
- Risks: Misuse of `+` can bypass encoding and introduce malformed URLs/injection issues.
- Study notes: Good for incremental query construction without manually editing base URL.

## `sources/base-system/curl/docs/cmdline-opts/url.md`
- Purpose: Explicitly supplies URL(s) for transfer, including file-based URL lists.
- Important symbols/config: `--url <url/file>`, `Multi: append`; supports `--url @filename` and `@-` (stdin) since `8.13.0`.
- Dependencies/integration: Ties into protocol guessing, `--proto-default`, output routing (`--output`, `--remote-name`, `--remote-name-all`).
- Risks: Scheme guessing can target unintended protocol; URL-file mode implies remote-name behavior and no globbing.
- Study notes: `#` comments are allowed in URL list files.

## `sources/base-system/curl/docs/cmdline-opts/use-ascii.md`
- Purpose: Enables ASCII/text transfer mode for FTP/LDAP/TFTP.
- Important symbols/config: short `-B`, protocol-specific equivalents via URL suffix (`;type=A`, `;mode=netascii`).
- Dependencies/integration: Influences transfer mode and Win32 stdout text handling.
- Risks: Text-mode transforms can corrupt binary payloads if misapplied.
- Study notes: Legacy/protocol-specific behavior; avoid for binary-safe transfers.

## `sources/base-system/curl/docs/cmdline-opts/user-agent.md`
- Purpose: Sets/removes HTTP `User-Agent` header.
- Important symbols/config: `-A/--user-agent <name>`, empty string removes header, single space produces blank header value.
- Dependencies/integration: Equivalent effect possible via `--header`/`--proxy-header`.
- Risks: UA spoofing may violate service expectations/policies; incorrect quoting can break command parsing.
- Study notes: Default UA is `curl/VERSION`.

## `sources/base-system/curl/docs/cmdline-opts/user.md`
- Purpose: Supplies server auth credentials (`-u/--user`).
- Important symbols/config: format `<user:password>`, username-only prompts password; first `:` splits user/pass.
- Dependencies/integration: Overrides `--netrc`/`--netrc-optional`; supports Windows SSPI `-u :`; Kerberos/NTLM domain formatting notes included.
- Risks: Command-line credential exposure window despite best effort masking.
- Study notes: Colons cannot appear in username with this syntax.

## `sources/base-system/curl/docs/cmdline-opts/variable.md`
- Purpose: Defines/imports variables for later expansion in `--expand-*` options.
- Important symbols/config: `--variable <[%]name=text/@file>`, append mode, env import via `%name`, default/fail behaviors, byte-range slicing `[start-end]` (8.12.0), functions (`trim`, `json`, `url`, `b64`, `64dec`).
- Dependencies/integration: Works with `--expand-url`, `--expand-data`, `--expand-variable`; expansion syntax `{{name}}` with function pipeline.
- Risks: Null-byte handling can error; environment case-sensitivity varies by platform.
- Study notes: Provides lightweight templating and transformation in CLI-only workflows.

## `sources/base-system/curl/docs/cmdline-opts/verbose.md`
- Purpose: Enables progressively richer runtime diagnostics.
- Important symbols/config: `-v/--verbose`, boolean, global, mutex with `trace`/`trace-ascii`; repeated use since 8.10 increases detail (`-vv`, `-vvv`, `-vvvv`).
- Dependencies/integration: Escalation maps to `--trace-time`, `--trace-ids`, `--trace-config`, and eventually `--trace-ascii %`.
- Risks: Sensitive data in headers/body/traces; CR characters may appear in header lines.
- Study notes: Prefer `--trace-config` for targeted debugging rather than max verbosity.

## `sources/base-system/curl/docs/cmdline-opts/version.md`
- Purpose: Prints curl/libcurl version, linked libs, release date, protocols, and features.
- Important symbols/config: `-V/--version`; feature inventory includes TLS/protocol/compression/auth capabilities and `MultiSSL` handling.
- Dependencies/integration: Operational capability discovery endpoint for scripts and troubleshooting.
- Risks: Environment fingerprinting (reveals linked libs/features).
- Study notes: In MultiSSL builds, default backend is unparenthesized; others appear in parentheses.

## `sources/base-system/curl/docs/cmdline-opts/vlan-priority.md`
- Purpose: Sets IEEE 802.1Q VLAN priority.
- Important symbols/config: `--vlan-priority <0-7>`, connection category, added `8.9.0`.
- Dependencies/integration: Ethernet-layer setting; relevant only on local network segments supporting VLAN tagging.
- Risks: Out-of-range value invalid; may have no effect depending on network stack/hardware.
- Study notes: Useful for QoS experiments in controlled LAN environments.

## `sources/base-system/curl/docs/cmdline-opts/write-out.md`
- Purpose: Post-transfer reporting/templating channel for metrics, headers, timing, routing output to stdout/stderr/files.
- Important symbols/config: `-w/--write-out <format>`, variables `%{name}`, special forms `%header{}`, `%output{}`, `%time{}`; supports file/stdin formats (`@file`, `@-`).
- Dependencies/integration: Integrates with most transfer options; exposes protocol/timing/TLS/URL metadata and redirect-chain details.
- Risks: Very large surface; scripts can break across versions if using newly added variables; sensitive data can be emitted; Windows `%` escaping pitfalls.
- Study notes: Central observability primitive for automation; note version-gated additions (e.g., header all-chain from 8.17.0, time format from 8.16.0).

## `sources/base-system/curl/docs/cmdline-opts/xattr.md`
- Purpose: Stores transfer metadata into filesystem extended attributes on saved files.
- Important symbols/config: `--xattr`, boolean; writes `creator`, `xdg.origin.url`, and HTTP `mime_type`.
- Dependencies/integration: Requires file output mode and filesystem xattr support.
- Risks: Unsupported FS triggers warning; metadata may leak origin URLs/content type in shared environments.
- Study notes: Useful provenance feature when artifact traceability matters.

