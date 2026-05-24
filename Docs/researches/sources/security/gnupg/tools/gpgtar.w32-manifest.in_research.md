# Research: sources/security/gnupg/tools/gpgtar.w32-manifest.in

Source group: `group-026513-bb23d31fa7ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnupg/tools/gpgtar-extract.c`
- Purpose: extraction engine for `gpgtar` archives, with optional decrypt-through-`gpg` pipe setup.
- Important symbols/config: `check_suspicious_name`, `try_mkdir_p`, `extract_regular`, `extract_directory`, `check_output_directory`, `create_directory`, `gpgtar_extract`, `COMPAT_NO_DIR_CHECK`, `opt.dry_run/verbose/directory/with_log/status_fd`.
- Dependencies: `gpgtar_read_header` (from list module), `read_record` (core), `ccparray`, `gpgrt_process_spawn`, `gnupg_mkdir/access/remove`.
- Integration role: called from `gpgtar.c` for `--decrypt`/`--extract`; reports `[GNUPG:] GPGTAR_EXTRACT ...` stats.
- Risks: probable ENOENT-check bug in `extract_regular` (`gpg_err_code (GPG_ERR_ENOENT)` uses constant, not `err`); partial path sanitization is good but still relies on string checks rather than dirfd-based safe extraction; file permission restoration is marked `Fixme`.
- Study notes: compare behavior with `gpgtar-create` and confirm symmetry for extended headers and status reporting.

## `sources/security/gnupg/tools/gpgtar-list.c`
- Purpose: TAR header parsing/listing and extended-header decoding; exports shared header parser API.
- Important symbols/config: `parse_xoctal`, `parse_header`, `parse_extended_header`, `read_header`, `skip_data`, `print_header`, `gpgtar_list`, `gpgtar_read_header`.
- Dependencies: `read_record`, `gpgtar.h` header structs, `rfc`-like timestamp helper `isotimestamp`, `ccparray`/spawn path for decrypt mode.
- Integration role: both CLI `--list-archive` path and extractor depend on this parser.
- Risks: mode bit rendering seems wrong in `print_header` (`setuid/setgid/sticky` checks use `typeflag` instead of `mode`); extended-header limits are fixed heuristic (64 KiB).
- Study notes: verify how `TF_UNKNOWN` is intentionally treated as regular data for compatibility.

## `sources/security/gnupg/tools/gpgtar-w32info.rc`
- Purpose: Windows resource metadata for `gpgtar.exe` (icon, version info, manifest link).
- Important symbols/config: `W32INFO_*` macros, `1 ICON`, `1 VERSIONINFO`, `1 RT_MANIFEST`.
- Dependencies: `afxres.h`, `../common/w32info-rc.h`, `gpgtar.w32-manifest`.
- Integration role: build-time Windows packaging/branding artifact.
- Risks: metadata drift risk if version macros are not kept consistent with binaries.
- Study notes: ties into installer UX and Windows file properties, not runtime logic.

## `sources/security/gnupg/tools/gpgtar.c`
- Purpose: `gpgtar` main program, command parsing, mode dispatch (`create/extract/list`, encrypt/sign/decrypt).
- Important symbols/config: option enums, `opts`/`tar_opts`, `parse_arguments`, `shell_parse_stringlist`, `set_cmd`, `main`, global `opt` population.
- Dependencies: common GnuPG argparser/log/init stack; delegates to `gpgtar_create`, `gpgtar_extract`, `gpgtar_list`.
- Integration role: orchestration layer between CLI and all gpgtar submodules.
- Risks: shell-style parser is intentionally simple and not fully shell-compatible; ambiguous option-like positional args are only warned; several “dummy” compatibility options accepted but ignored.
- Study notes: status-fd handling and `skip_crypto` logic are key for understanding behavior differences vs `gpg-zip`.

## `sources/security/gnupg/tools/gpgtar.h`
- Purpose: shared gpgtar types, options struct, TAR format structs/constants, function declarations.
- Important symbols/config: global `opt`, `tarinfo_s`, `ustar_raw_header`, `typeflag_t`, `tar_header_s`, `RECORDSIZE`, `COMPAT_NO_DIR_CHECK`.
- Dependencies: common `util.h`/`strlist.h`.
- Integration role: ABI contract across gpgtar modules.
- Risks: global mutable `opt` simplifies usage but centralizes state and coupling.
- Study notes: `mtime` is `unsigned long long` to avoid 32-bit `time_t` limits.

## `sources/security/gnupg/tools/gpgtar.w32-manifest.in`
- Purpose: Windows app manifest template for `gpgtar`.
- Important symbols/config: `assemblyIdentity` with `@BUILD_VERSION@`, supported OS GUIDs, `asInvoker`.
- Dependencies: resource compilation substitution during build.
- Integration role: controls Windows compatibility and UAC behavior.
- Risks: supported OS list is static; may lag modern Windows declarations.
- Study notes: security posture intentionally avoids elevation prompts.

## `sources/security/gnupg/tools/lspgpot`
- Purpose: shell+awk helper to convert trust data to GnuPG ownertrust import format.
- Important symbols/config: `gpg --dry-run --with-fingerprint --with-colons`, `rtv` value mapping to trust levels.
- Dependencies: external `gpg`, `awk`.
- Integration role: migration/admin utility script.
- Risks: uses `$*` (word-splitting/globbing risk) instead of `"$@"`; assumes stable `--with-colons` field semantics.
- Study notes: quick one-way export tool, not full trust DB roundtrip.

## `sources/security/gnupg/tools/mail-signed-keys`
- Purpose: discover keys signed by a signer and mail signed pubkeys to recipients.
- Important symbols/config: temp trustdb (`.#tdb.tmp`), `--check-sigs --with-colons`, awk `myflush()` piping to `/usr/lib/sendmail -oi -t`.
- Dependencies: external `gpg`, `awk`, sendmail path.
- Integration role: operational script for key-signing events.
- Risks: many unquoted shell variables; potential header/content injection via UID strings; hardcoded sendmail path; loop currently sends only first UID (`for(i=0; i < 1; i++)`).
- Study notes: legacy script with clear FIXMEs; not hardened for hostile input.

## `sources/security/gnupg/tools/make-dns-cert.c`
- Purpose: emit DNS `TYPE37` records from OpenPGP key file or fingerprint/URL metadata.
- Important symbols/config: `cert_key`, `url_key`, `-f/-u/-k/-n` args, size checks (64 KiB hard cap).
- Dependencies: libc I/O/syscalls only.
- Integration role: standalone conversion tool used in DNS publishing workflows.
- Risks: minimal validation (especially URL payload semantics); no DNS line-length management beyond raw hex output.
- Study notes: intentionally favors broad nameserver compatibility by using numeric type.

## `sources/security/gnupg/tools/mime-maker.c`
- Purpose: in-memory MIME tree builder and serializer for mail/WKS generation.
- Important symbols/config: `mime_maker_context_s`, `part_s`, `add_header/body/container`, `mime_maker_qp_encode`, boundary generator `gcry_create_nonce + zb32`, `mime_maker_make/get_part`.
- Dependencies: `rfc822parse` header validation helpers, common util/estream, libgcrypt nonce.
- Integration role: composing outbound MIME structures in WKS and related tools.
- Risks: no automatic line wrapping and limited transfer-encoding handling (`Fixme` comments); `find_part` appears to return parent node rather than exact part (possible retrieval bug); edge-case header-value trimming logic is fragile for empty strings.
- Study notes: core behavior is tree-based and deterministic; review with `t-mime-maker.c` for encoding expectations.

## `sources/security/gnupg/tools/mime-maker.h`
- Purpose: public API for MIME builder module.
- Important symbols/config: object lifecycle, header/body/container APIs, `mime_maker_make`, `mime_maker_get_part`.
- Dependencies: estream and `gpg_error_t`.
- Integration role: abstraction boundary for mail assembly consumers.
- Risks: API allows misuse order (headers/body/container conflicts) and returns runtime errors rather than compile-time constraints.
- Study notes: concise, callback-free API compared with parser side.

## `sources/security/gnupg/tools/mime-parser.c`
- Purpose: high-level MIME parser with callback hooks and PGP/MIME state machine.
- Important symbols/config: `mime_parser_context_s`, callback setters, `PGPMIME_*` states, `qp_decode`, `process_part_data`, `mime_parser_parse`.
- Dependencies: `rfc822parse` event parser, base64 decoder (`gpgrt_b64dec_*`), estream.
- Integration role: central input parser for WKS receive path and other MIME-consuming flows.
- Risks: fixed line buffer (`5000`) and `fgets`-style processing (embedded NUL/long-line limits); some state branches use suspicious callback condition checks (signature collection gated on `collect_signeddata`).
- Study notes: excellent place to trace MIME/PGP boundary sequencing and decoded-vs-raw part delivery semantics.

## `sources/security/gnupg/tools/mime-parser.h`
- Purpose: API surface for MIME parser and callback registration.
- Important symbols/config: setters for `t2body`, `new_part`, `part_data`, encrypted/signed/signature collectors, `mime_parser_parse`.
- Dependencies: `rfc822parse.h`.
- Integration role: consumer-facing contract for streaming MIME parsing.
- Risks: callback-heavy API makes lifecycle/state-order correctness caller-dependent.
- Study notes: pair with implementation to understand callback return-code conventions (`GPG_ERR_FALSE/TRUE` behaviors).

## `sources/security/gnupg/tools/no-libgcrypt.c`
- Purpose: fallback stubs replacing libgcrypt allocation/control functions for tools that don’t link real libgcrypt.
- Important symbols/config: `gcry_malloc/xmalloc/...`, `gcry_control`, `gcry_create_nonce` (fatal).
- Dependencies: libc + common logging/i18n.
- Integration role: compatibility shim for minimal builds/tooling.
- Risks: “secure” allocators are plain malloc; nonce generation is unsupported and aborts, so modules depending on it cannot run safely in this mode.
- Study notes: clearly a build-time compromise, not a crypto-capable substitute.

## `sources/security/gnupg/tools/pgpgroup-to-gpggroup`
- Purpose: Perl converter from legacy PGP group listing output to GnuPG `group ... = ...` config format.
- Important symbols/config: runs `pgp -gvv`, regexes for group header and key IDs.
- Dependencies: external PGP CLI with group support.
- Integration role: migration helper for old deployments.
- Risks: brittle parsing against specific PGP output; no robust error handling.
- Study notes: historical interoperability script.

## `sources/security/gnupg/tools/rfc822parse.c`
- Purpose: foundational RFC822/MIME line parser producing part tree and parser events.
- Important symbols/config: parser context/tree (`part`, `hdr_line`), event dispatch, header tokenization (`TOKEN`), field query helpers (`query_parameter`, `query_media_type`).
- Dependencies: libc only; consumed heavily by MIME modules.
- Integration role: low-level engine beneath `mime-parser.c`.
- Risks: documented limitation with binary NUL handling; memory growth can be large for hostile/huge headers; permissive parsing may accept malformed structures.
- Study notes: understand event model (`T2BODY`, `BOUNDARY`, `LEVEL_UP/DOWN`) to reason about higher-level MIME behavior.

## `sources/security/gnupg/tools/rfc822parse.h`
- Purpose: public declarations for RFC822 parser/events/field-query helpers.
- Important symbols/config: `rfc822parse_event_t`, context/field opaque types, open/insert/finish/query APIs.
- Dependencies: standard `size_t`.
- Integration role: shared contract for MIME parser/maker ecosystem.
- Risks: C API exposes manual memory ownership (`rfc822_free`, release functions).
- Study notes: event enum is key when implementing callbacks.

## `sources/security/gnupg/tools/send-mail.c`
- Purpose: delivery abstraction for sending MIME via sendmail tool or writing mail to file/stdout.
- Important symbols/config: `run_sendmail`, `send_mail`, `send_mail_to_file`, `NAME_OF_SENDMAIL`.
- Dependencies: `gnupg_exec_tool_stream`, estream I/O, filesystem helpers.
- Integration role: used by WKS utilities for actual dispatch/output.
- Risks: likely bug in copy loop uses `sizeof buffer` where `buffer` is a pointer (tiny chunk writes, poor performance); delivery depends on system-installed sendmail path.
- Study notes: error-path cleanup removes incomplete output files.

## `sources/security/gnupg/tools/send-mail.h`
- Purpose: header for sendmail/file output helpers.
- Important symbols/config: `send_mail`, `send_mail_to_file`.
- Dependencies: estream, `gpg_error_t`.
- Integration role: lightweight interface for mail-producing tools.
- Risks: none in header itself; behavior risks are in implementation/tool availability.
- Study notes: intentionally minimal API.

## `sources/security/gnupg/tools/sockprox.c`
- Purpose: local socket proxy that forwards traffic and logs byte streams in hex.
- Important symbols/config: `create_server_socket`, `connect_to_socket`, `io_loop`, `serve_client`, detached pthread per client.
- Dependencies: Unix domain sockets, `select`, pthreads, stdio logging.
- Integration role: debugging/inspection utility for agent/socket protocols.
- Risks: unauthenticated proxy endpoint; several robustness issues (nonblocking I/O complexity, possible uninitialized `server_sock` close path on early connect failure, typo “nonblicking” hints low polish).
- Study notes: useful for protocol tracing but not hardened for production exposure.

## `sources/security/gnupg/tools/t-mime-maker.c`
- Purpose: unit-style test for `mime_maker_qp_encode`.
- Important symbols/config: sample vectors include From-line escaping, dot-line escaping, UTF-8 cases.
- Dependencies: common init/log + mime-maker.
- Integration role: regression coverage for QP encoder behavior.
- Risks: narrow test scope (only QP path).
- Study notes: good reference for expected encoding output semantics.

## `sources/security/gnupg/tools/watchgnupg.c`
- Purpose: socket/TCP log collector that accepts multiple clients and prints timestamped log lines.
- Important symbols/config: `--tcp`, `--force`, `--time-only`, `--clock`, `get_logname` via `gpgconf`, client buffer accumulation/flush.
- Dependencies: sockets/select/fork/pipe, optional gpgconf discovery.
- Integration role: diagnostics tool for observing GnuPG daemon logs.
- Risks: no authentication; accepts arbitrary local/TCP writers; single-process loop with potentially unbounded client buffers.
- Study notes: blends local socket and TCP modes; useful for debugging deployment environments.

## `sources/security/gnupg/tools/wks-receive.c`
- Purpose: parse and process incoming WKS mails, including decrypt/verify and extraction of key/WKD MIME parts.
- Important symbols/config: size caps (`MAX_*`), receive context streams, parser callbacks (`t2body/new_part/part_data/collect_*`), `wks_receive`.
- Dependencies: `mime-parser`, `rfc822parse`, `gnupg_exec_tool_stream`, gpg binary invocation via `ccparray`.
- Integration role: core inbound pipeline for WKS server-side handling.
- Risks: signature verification result currently not acted upon (“Fixme”); MIME structure validation is partial; bounded buffers help DoS resistance but policy decisions are still permissive.
- Study notes: two-pass parse model (outer mail then decrypted plaintext) is central to understanding flow.

## `sources/security/gnupg/tools/wks-util.c`
- Purpose: shared WKS utility layer for status output, key export/filter/list, policy parsing, file placement, install/remove helpers.
- Important symbols/config: `wks_set_status_fd`, `wks_get_key`, `wks_list_key`, `wks_filter_uid`, `wks_send_mime`, `wks_parse_policy`, `wks_install_key_core`, WKD hash/path helpers.
- Dependencies: many common modules (`ccparray`, `exectool`, `userids`, `mbox-util`, `mime-maker`, `send-mail`), `gpg` subprocess.
- Integration role: heavy-lift backend used by WKS commands for both crypto-side and filesystem-side operations.
- Risks: global `statusfp` state; policy parser is simple and order/duplication tolerant; WKD hash uses SHA-1 by spec (legacy cryptographic primitive, but protocol-required).
- Study notes: this file is the best map of end-to-end WKS command behavior and filesystem layout decisions.

