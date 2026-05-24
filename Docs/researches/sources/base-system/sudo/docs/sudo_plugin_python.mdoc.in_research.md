# Research: sources/base-system/sudo/docs/sudo_plugin_python.mdoc.in

Source group: `group-008241-8f33bae36b86`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/sudo/docs/sudo_plugin_python.man.in`
- **Purpose:** Generated manpage for Python support in the sudo plugin API; documents how to implement and register Python policy, I/O, audit, approval, and group-provider plugins.
- **Important symbols/configuration:** `sudo.Plugin` base class; return codes `sudo.RC.*`; exception signaling via `sudo.PluginError` / `sudo.PluginReject`; loader args `ModulePath` and optional `ClassName`; plugin registration in `sudo.conf` and `Defaults group_plugin=...`; utility APIs `sudo.conv`, `sudo.log_info`, `sudo.log_error`, `sudo.debug`, `options_as_dict`, `options_from_dict`; limits (max 8 Python I/O/audit/approval plugins, single policy plugin, single group plugin).
- **Dependencies:** Built only when configured with `--enable-python`; requires Python 3+; depends on dynamic bridge plugin `@python_plugin@`; references `sudo_plugin`, `sudo.conf`, `sudoers`, `sudo_conf`.
- **Integration role:** User/admin-facing contract for Python plugin behavior and lifecycle methods (`check_policy`, `open`, `log_*`, `accept/reject/error`, `check`, `query`, etc.), including expected tuples and semantics that must match C plugin API expectations.
- **Risks:** Editing this file directly is fragile (`Automatically generated... Do not edit`); `ModulePath` naming collisions can load wrong module; plugin exceptions/backtraces may leak details; plugins run as root; missing required keys (e.g., `command`, `runas_uid`, `runas_gid`) causes policy failures.
- **Study notes:** Treat as rendered output for packaging/release verification; for source-of-truth changes, inspect `sudo_plugin_python.mdoc.in`.

### FILE: `sources/base-system/sudo/docs/sudo_plugin_python.mdoc.in`
- **Purpose:** Authoritative mdoc source for the Python plugin manual.
- **Important symbols/configuration:** mdoc macros (`.Sh`, `.Ss`, `.Bl`, `.It`, `.Bd`) structure the API spec; template vars `@python_plugin@`, `@plugindir@`, `@sysconfdir@`, `@EXAMPLES@`, `@log_dir@`, `@mansectform@`, `@mansectsu@`.
- **Dependencies:** Converted to `*.man.in` by the docs build pipeline; same functional dependencies as rendered page (Python build option, sudo plugin framework, sudo config files).
- **Integration role:** Canonical documentation artifact maintainers should edit; feeds generated manpage consumed by distro/man installs.
- **Risks:** Any mismatch with actual implementation can mislead plugin authors; macro/template mistakes propagate to generated docs; large API surface makes regressions easy when plugin callbacks evolve.
- **Study notes:** Prefer reviewing this file during source research and code/doc sync checks; compare generated `man.in` only to validate transformation fidelity.

### FILE: `sources/base-system/sudo/docs/sudo_sendlog.man.in`
- **Purpose:** Generated manpage for `sudo_sendlog`, a tool that replays local sudo I/O logs to remote log servers (e.g., `sudo_logsrvd`).
- **Important symbols/configuration:** CLI flags for TLS (`-b/-c/-k/-n`), routing (`-h/-p`), replay control (`-r` with `-i`, `-s`), event simulation (`-A`, `-R`), load test (`-t`), version/help; default port `30344`.
- **Dependencies:** Uses `sudo.conf` for debug framework; interoperates with `sudo_logsrvd` and protocol docs `sudo_logsrv.proto`.
- **Integration role:** Operational utility for centralized logging pipelines, replay/recovery testing, and stress testing log server ingest.
- **Risks:** `--no-verify` weakens TLS authenticity; misuse of restart/stop points can produce partial or duplicate ingestion; this file is generated and should not be hand-edited.
- **Study notes:** Good quick reference for transport/testing behavior; authoritative edits belong in `sudo_sendlog.mdoc.in`.

### FILE: `sources/base-system/sudo/docs/sudo_sendlog.mdoc.in`
- **Purpose:** mdoc source for `sudo_sendlog` manual.
- **Important symbols/configuration:** Encodes complete option semantics and debug section; template tokens like `@mansectsu@`, `@mansectform@`, `@sysconfdir@`.
- **Dependencies:** Doc build system generates corresponding `man.in`; runtime docs tie into `sudo_logsrvd` ecosystem and `sudo.conf`.
- **Integration role:** Primary documentation source for command behavior, especially restart/reject/test modes and TLS validation rules.
- **Risks:** Option docs must track binary behavior exactly; errors here can cause unsafe deployment patterns (notably TLS verification choices).
- **Study notes:** Use this file for documentation diffs and API change audits; `man.in` is for rendered output review only.

### FILE: `sources/base-system/sudo/docs/sudoers.ldap.man.in`
- **Purpose:** Generated manpage for LDAP-backed sudoers policy configuration.
- **Important symbols/configuration:** Core LDAP object model (`sudoRole`, attributes like `sudoUser`, `sudoHost`, `sudoCommand`, `sudoOption`, `sudoRunAs*`, `sudoNotBefore/After`, `sudoOrder`); LDAP client config knobs (`SUDOERS_BASE`, `URI`, `BIND*`, `SSL/TLS_*`, `SASL_*`, `NETGROUP_*`, `SUDOERS_TIMED`); source-order integration via `nsswitch.conf`/AIX `netsvc.conf`; SSSD integration via `sss`.
- **Dependencies:** Depends on LDAP server schema installation and indexing (`sudoUser`), LDAP client library variant behavior (OpenLDAP, Netscape-derived, IBM), `sudo.conf` plugin args (`ldap_conf`, `ldap_secret`), optional group plugin/netgroup support.
- **Integration role:** Defines enterprise policy distribution model replacing/augmenting local `sudoers`; specifies lookup flow, precedence behavior, and conversion guidance from file-based policies.
- **Risks:** Security-sensitive settings (`TLS_CHECKPEER`/`TLS_REQCERT`, plaintext secrets, world-readable config); semantic differences from file sudoers (ordering/alias behavior) can create policy drift; server capability mismatches for netgroup queries can hurt correctness/performance.
- **Study notes:** High-value for production architecture and migration planning; generated artifact, so source edits should target `sudoers.ldap.mdoc.in`.

### FILE: `sources/base-system/sudo/docs/sudoers.ldap.mdoc.in`
- **Purpose:** Authoritative mdoc source for LDAP sudoers documentation.
- **Important symbols/configuration:** Full normative text for LDAP schema, query anatomy, config options, nsswitch/netsvc ordering semantics, SSSD path, and large embedded examples (ldap.conf + OpenLDAP schema).
- **Dependencies:** Drives generation of `sudoers.ldap.man.in`; references many companion manuals (`sudoers`, `sudo.conf`, `ldap.conf`, `sssd-sudo`, `cvtsudoers`).
- **Integration role:** Single source used by maintainers to document LDAP policy behavior across platforms and LDAP library stacks.
- **Risks:** Size/complexity increases chance of stale option docs and copy mistakes; template placeholders and macro structure must remain valid for successful rendering.
- **Study notes:** For repository-wide source research, this is the file to map LDAP feature support, version gates, and operational caveats; compare with implementation when validating defaults/security posture.

