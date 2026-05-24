# Research: sources/base-system/sudo/docs/sudo_logsrv.proto.mdoc.in

Source group: `group-008239-8ce27d3b41d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/sudo/docs/sudo.mdoc.in`
- **Purpose:** Canonical mdoc source for `sudo(8)`/`sudoedit(8)` behavior, options, security model, environment, diagnostics, and operational caveats.
- **Important symbols/config:** Build-time m4/Autoconf placeholders (`@PACKAGE_VERSION@`, `@sysconfdir@`, `@timeout@`, `@password_timeout@`, `@mansect*@`), plus roff conditionals via `.nr` flags (`SL`, `BA`, `LC`, `PS`) gating SELinux/BSD auth/login class/Solaris-specific docs.
- **Dependencies:** References policy/audit/I/O plugins, `sudoers`, `sudo.conf`, PAM, SELinux, system calls (`fork`, `execve`, `stat`), and companion tools (`visudo`, `sudoreplay`).
- **Integration role:** Primary operator/developer contract for CLI semantics and policy interactions; downstream man pages are generated from this source.
- **Risks:** High impact if docs drift from runtime defaults (notably process model default change in 1.9.14+, credential caching semantics, deprecated `-R/--chroot`); scripts may mis-handle single-use option semantics.
- **Study notes:** Focus on `COMMAND EXECUTION` + `Process model` + `Signal handling` + `SECURITY NOTES`; they explain subtle behavior differences that affect logging, PAM session closure, and shell-escape risk.

### `sources/base-system/sudo/docs/sudo_logsrv.proto.man.in`
- **Purpose:** Generated man-page rendering of the sudo log server wire protocol.
- **Important symbols/config:** `ClientMessage`/`ServerMessage` `oneof` schemas; 32-bit network-byte-order length prefix; 2MB max message requirement; `commit_point`/`log_id`/`abort` flow.
- **Dependencies:** Protocol Buffers (`proto3` schema style), TLS transport behavior, log server/client implementations (`sudo_logsrvd`, `sudo`/`sudo_sendlog` paths).
- **Integration role:** Installed documentation artifact for administrators/integrators who need protocol-level behavior without reading mdoc source.
- **Risks:** Marked auto-generated (“Do not edit”); manual edits will be lost. Contains spec/example duplication that can diverge over time.
- **Study notes:** Validate handshake and restart semantics first (`ClientHello`, `ServerHello`, `RestartMessage`, `commit_point`) when debugging relay/resume issues.

### `sources/base-system/sudo/docs/sudo_logsrv.proto.mdoc.in`
- **Purpose:** Canonical source for the log-server protocol spec used by sudo remote event/I/O logging.
- **Important symbols/config:** Full message taxonomy (`Accept`, `Reject`, `Exit`, `Restart`, `Alert`, `IoBuffer`, window/suspend events), required `InfoMessage` keys (`command`, `runuser`, `submithost`, `submituser`), and protocol flow steps.
- **Dependencies:** Protocol Buffer encoding conventions, TLS-capable transport, event metadata producers in sudo policy/logging stack.
- **Integration role:** Authoritative documentation for implementers of compatible servers/relays and for reviewing protocol compatibility changes.
- **Risks:** Backward-compatibility sensitivity around required keys and `oneof` usage; restart correctness depends on persisted `commit_point` tracking.
- **Study notes:** Treat `EVENT LOG VARIABLES` as the minimum interoperability contract; unknown keys must be tolerated by servers.

### `sources/base-system/sudo/docs/sudo_logsrvd.conf.man.in`
- **Purpose:** Generated man page describing `sudo_logsrvd.conf` INI configuration.
- **Important symbols/config:** Sections `[server]`, `[relay]`, `[iolog]`, `[eventlog]`, `[syslog]`, `[logfile]`; key defaults for TLS, keepalive/timeout, relay buffering, I/O storage, event format, syslog limits.
- **Dependencies:** OpenSSL/TLS settings, syslog, `strftime`, `zlib`, `sudo_logsrv.proto` storage/relay format.
- **Integration role:** Packaged operational reference for deploying/maintaining log server and relay topologies.
- **Risks:** Security-sensitive defaults (`tls_checkpeer=false`), potential JSON truncation via syslog, password logging edge cases, future `json` alias behavior change (`json` -> planned `json_compact` semantics).
- **Study notes:** For secure deployments, review `listen_address`, `tls_*`, `relay_host`, `store_first`, and `log_passwords/passprompt_regex` together as one policy set.

### `sources/base-system/sudo/docs/sudo_logsrvd.conf.mdoc.in`
- **Purpose:** Canonical mdoc source for `sudo_logsrvd.conf(5)` semantics and defaults.
- **Important symbols/config:** Same config keys as `.man.in`, plus template placeholders (`@relay_dir@`, `@iolog_dir@`, `@logfac@`, `@goodpri@`, `@badpri@`, `@logpath@`) expanded at build/install time.
- **Dependencies:** Same runtime stack as generated page, with direct cross-references to `sudoers`, `sudo_logsrv.proto`, `openssl-ciphers`.
- **Integration role:** Upstream-editable documentation source; distro/build systems transform this into final man output.
- **Risks:** Config misunderstandings can weaken transport/authentication or leak sensitive I/O; placeholder substitutions can mask distro-specific defaults if readers assume upstream literal values.
- **Study notes:** Compare this file against generated `.man.in` when auditing packaging/toolchain transformations.

### `sources/base-system/sudo/docs/sudo_logsrvd.man.in`
- **Purpose:** Generated man page for `sudo_logsrvd(8)` daemon operation, options, signals, and TLS setup procedures.
- **Important symbols/config:** CLI options `-f`, `-n`, `-R`, `-V`; signal handling (`HUP`, `USR1`); file locations (`@sysconfdir@`, `@relay_dir@`, `@iolog_dir@`, `@rundir@`); certificate creation walkthrough.
- **Dependencies:** `sudo_logsrvd.conf`, `sudo_logsrv.proto`, `sudo.conf` debug settings, `openssl`, `sudoreplay`, client logging components.
- **Integration role:** Ops runbook for starting, securing, and troubleshooting centralized sudo logging services.
- **Risks:** Auto-generated artifact (not editable source). Copy/paste TLS examples without adaptation can produce weak/mis-scoped cert identity settings.
- **Study notes:** `-R/--random-drop` is test-only chaos mode; verify it is never enabled in production automation.

### `sources/base-system/sudo/docs/sudo_logsrvd.mdoc.in`
- **Purpose:** Canonical source for `sudo_logsrvd(8)` behavior and admin guidance.
- **Important symbols/config:** Describes local vs relay mode, restartable log transfer semantics, TLS certificate requirements, debug framework via `sudo.conf`.
- **Dependencies:** Same daemon ecosystem as generated page, with stronger cross-man linking for operator navigation.
- **Integration role:** Primary editable documentation defining operational expectations for the log server daemon.
- **Risks:** Security posture depends heavily on TLS/cert config consistency between server and clients; outdated CA/cert practices in examples can be misapplied if not modernized per environment.
- **Study notes:** Read alongside `sudo_logsrvd.conf.mdoc.in` and `sudo_logsrv.proto.mdoc.in` as a three-part set: daemon lifecycle, config controls, and wire protocol contract.

