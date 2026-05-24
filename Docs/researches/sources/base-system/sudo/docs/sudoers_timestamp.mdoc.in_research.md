# Research: sources/base-system/sudo/docs/sudoers_timestamp.mdoc.in

Source group: `group-008243-12e991781248`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/sudo/docs/sudoers.mdoc.in`
- **Purpose:** Canonical manpage source for the `sudoers` policy plugin; defines policy model, grammar, Defaults, logging, I/O logging, and security behavior for `sudo`.
- **Important symbols/config:** Heavy use of configure-time placeholders (`@sysconfdir@`, `@sudoers_plugin@`, `@timeout@`, `@runas_default@`, etc.), grammar productions (Aliases, `User_Spec`, `Runas_Spec`, `Tag_Spec`), Defaults keys/flags (`env_reset`, `use_pty`, `intercept`, `log_*`, `timestamp_type`, `fdexec`, etc.), and plugin args in `sudo.conf` (`sudoers_file`, `sudoers_uid/gid/mode`, `error_recovery`, LDAP overrides).
- **Dependencies:** References runtime/manual interfaces across `sudo`, `sudo.conf`, `visudo`, `sudo_logsrvd`, `sudoers.ldap`, `sudoers_timestamp`, libc/syscalls (`glob`, `fnmatch`, `regexec`, `fexecve`, `seccomp`, `ptrace`, PAM, syslog).
- **Integration role:** Primary policy documentation and operator contract; also a spec-like source for expected parser/authorization behavior and compatibility/version gates.
- **Risks:** Misreading wildcard/regex/negation semantics can create privilege bypasses; risky options (`env_editor`, `SETENV`, permissive `env_keep`, `fast_glob`, broad `ALL`) are explicitly security-sensitive; feature support differs by OS/version.
- **Study notes:** Treat as normative reference for sudoers semantics; track “Starting with version …” clauses for behavior changes; distinguish command-path matching vs argument matching rules carefully.

### `sources/base-system/sudo/docs/sudoers_timestamp.man.in`
- **Purpose:** Generated manpage describing on-disk/in-kernel credential timestamp record format and locking behavior.
- **Important symbols/config:** `struct timestamp_entry`; record types `TS_GLOBAL`, `TS_TTY`, `TS_PPID`, `TS_LOCKEXCL`; flags `TS_DISABLED`, `TS_ANYUID`; fields `auth_uid`, `sid`, `start_time`, `ts`, union `ttydev/ppid`.
- **Dependencies:** Credential caching behavior from `sudoers`, timeout policy (`timestamp_timeout`), auth mode options (`rootpw/runaspw/targetpw`), and `tsdump` utility.
- **Integration role:** Consumer-facing format reference for debugging/forensics and compatibility expectations.
- **Risks:** Versioned records may coexist but are not interoperable; incorrect assumptions about locking (pre/post 1.8.15) can misdiagnose auth races; platform differences (OpenBSD kernel timestamps) affect expectations.
- **Study notes:** This file is auto-generated (“Do not edit”); source of truth for edits is the `.mdoc.in` counterpart.

### `sources/base-system/sudo/docs/sudoers_timestamp.mdoc.in`
- **Purpose:** Editable mdoc source for `sudoers_timestamp` manual; same technical content as generated `.man.in`.
- **Important symbols/config:** Same timestamp constants/struct and history milestones (1.8.10 multi-record format, 1.8.15 record-level locking, 1.8.22 start-time field, 1.9.15 UID-based paths).
- **Dependencies:** mdoc toolchain and configure substitutions (`@mansectform@`, `@PACKAGE_VERSION@`, `@timeout@`), plus `sudoers` runtime behavior.
- **Integration role:** Upstream documentation source that feeds generated man output used in builds/packages.
- **Risks:** Divergence risk if maintainers edit generated `.man.in` instead of this file; subtle wording changes here alter operational/security guidance.
- **Study notes:** Prefer this file for source diffs and future edits; use generated `.man.in` only to verify render/output.

### `sources/base-system/sudo/docs/sudoreplay.man.in`
- **Purpose:** Generated manpage for `sudoreplay`, covering replay/list modes for sudo I/O logs.
- **Important symbols/config:** CLI switches (`-l`, `-f`, `-F`, `-m`, `-s`, `-n`, `-R`, `-S`, `-d`), `ID[@offset]`, list predicates (`user`, `runas`, `command`, `tty`, `fromdate/todate`), and date/time parser behavior.
- **Dependencies:** I/O logs produced by sudoers logging settings (`log_output`, related streams), default `@iolog_dir@`, `sudo.conf` debug config.
- **Integration role:** Operational tooling doc for incident review/audit playback and session discovery.
- **Risks:** Ambiguous relative date expressions (`next week` caveat documented); follow mode completion semantics depend on timing-file write bits (older sudo versions differ).
- **Study notes:** Auto-generated from `.mdoc.in`; includes practical query grammar that maps directly to audit workflows.

### `sources/base-system/sudo/docs/sudoreplay.mdoc.in`
- **Purpose:** Editable mdoc source of the `sudoreplay` manual.
- **Important symbols/config:** Same replay/list interface and predicate grammar; explains interactive key controls and timing/speed controls.
- **Dependencies:** mdoc + configure substitutions (`@mansectsu@`, `@iolog_dir@`, `@PACKAGE_VERSION@`), and availability of sudo I/O log artifacts (`log`, `log.json`, `timing`, stream files).
- **Integration role:** Authoritative documentation source used to generate distribution manpage.
- **Risks:** Changes here directly affect audit/replay operator guidance; misunderstanding filter semantics (`stdin/stdout/stderr/ttyin/ttyout`) can skew investigations.
- **Study notes:** Use this file for content maintenance; validate that examples stay aligned with actual log format evolution.

### `sources/base-system/sudo/docs/visudo.man.in`
- **Purpose:** Generated manpage for `visudo`, describing safe sudoers editing/checking and strict validation behavior.
- **Important symbols/config:** Core options (`-c`, `-f`, `-I`, `-O`, `-P`, `-q`, `-s`, `-V`), editor selection controls (`editor`, `env_editor`, `SUDO_EDITOR`/`VISUAL`/`EDITOR`), plugin override args (`sudoers_file/uid/gid/mode` via `sudo.conf`).
- **Dependencies:** `sudoers` parser/grammar, include processing (`@include`, `@includedir`), file ownership/mode policy, `sudo.conf` debug/plugin configuration.
- **Integration role:** Admin-facing guardrail for policy edits; documents lock/check workflow that prevents broken policy deployment.
- **Risks:** `env_editor` can be privilege-escalation prone if editor policy is lax; forcing save (`Q`) on syntax errors can break sudo access; strict mode may flag alias/uppercase-name ambiguities.
- **Study notes:** Generated file; source edits should be made in `visudo.mdoc.in` (not included in this work item).

