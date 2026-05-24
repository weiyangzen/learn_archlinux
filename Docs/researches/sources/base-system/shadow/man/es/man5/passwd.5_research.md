# Research: sources/base-system/shadow/man/es/man5/passwd.5

Source group: `group-004473-dc433cbc9f81`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/man/es/man5/passwd.5`

### Purpose
Spanish `man 5` documentation for the `/etc/passwd` file format in Linux. It explains structure, field semantics, access expectations, and operational/security implications (including interaction with shadow passwords).

### Important symbols / configuration
- File format (one entry per line):  
  `cuenta:contraseña:UID:GID:GECOS:directorio:intérprete`
- Key fields described:
  - `cuenta`: username (states it should not include uppercase letters).
  - `contraseña`: encrypted password or `*`.
  - `UID` / `GID`: numeric user/group identifiers.
  - `GECOS`: informational metadata (typically full name).
  - `directorio`: home directory (`$HOME`).
  - `intérprete`: login shell; empty implies `/bin/sh`; non-existent binary blocks `login`.
- Shadow model described:
  - `/etc/passwd` may contain `*` instead of hashes.
  - Real hashes moved to `/etc/shadow` (root-readable).

### Dependencies / references
- Cross-referenced commands/manpages: `passwd(1)`, `ls(1)`, `login(1)`, `rlogin(1)`, `rsh(1)`, `cron(1)`, `at(1)`, `su(1)`, `group(5)`, `shadow(5)`.
- Operationally tied to `/etc/group` for valid group mapping semantics.

### Integration role
- Acts as user/admin-facing canonical format guidance for account records consumed by core system utilities.
- Bridges base account DB (`/etc/passwd`) with authentication split design (`/etc/shadow`) and group DB (`/etc/group`).

### Risks / caveats noted
- World-readable `/etc/passwd` is expected, but historical password-hash exposure risk is why shadowing exists.
- Setting password field to `*` does **not** fully disable all access paths; doc explicitly warns about alternate execution/auth channels (`rlogin`, `rsh`, `cron`, `at`, mail filters, existing processes).
- Disabling by shell-field changes alone has similar incompleteness and may still allow `su`.
- Invalid/missing shell executable prevents `login` access.

### Study notes
- This is an older Spanish translation (`TH` date: January 5, 1998) with historical context and legacy services; useful for format fundamentals, but modern hardening practices should be validated against newer docs/policies.
- Strong emphasis: account lock strategy must consider multiple entry points, not just password/shell field edits.

