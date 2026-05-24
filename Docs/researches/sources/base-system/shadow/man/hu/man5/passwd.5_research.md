# Research: sources/base-system/shadow/man/hu/man5/passwd.5

Source group: `group-004480-ef7defa3e2a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/man/hu/man5/passwd.5`

### Purpose
Hungarian `man 5` documentation for the `passwd` file format. It explains what `/etc/passwd` stores, why it is world-readable but root-writable, and how shadow passwords moved real hashes to `/etc/shadow`.

### Important Symbols / Configuration
- **Primary file described**: `/etc/passwd`
- **Referenced related files**: `/etc/shadow`, `/etc/group`
- **Record format** (colon-separated):
  - `username:password:UID:GID:gecos:home:shell`
- **Field semantics highlighted**:
  - `password` may be `*` (login disabled via `login(1)` path)
  - empty password placeholder can be set later with `passwd(1)`
  - default shell behavior if missing: `/bin/sh`
- **Manual metadata**:
  - Section/title: `PASSWD 5`
  - Language: Hungarian translation (`MAGYAR FORDÍTÁS`)
  - Older timestamped manpage lineage (1993–1995 edits)

### Dependencies / Cross-References
- Commands/manpages referenced:
  - `ls(1)` (UID→name lookup usage context)
  - `passwd(1)`, `login(1)`
  - `group(5)`, `shadow(5)`
- Operational dependency implied:
  - UID/GID consistency with `/etc/group`

### Integration Role in Repository
- Acts as localized documentation under `shadow` manpage tree (`man/hu/man5`).
- Supports base-system learning/reference workflows by documenting account database structure and security model transition (`passwd` → `shadow` split).

### Risks / Caveats
- Content is historically old; some operational notes are legacy-specific (e.g., `/dev/ram` root filesystem + floppy persistence warning).
- Translation quality/typos may affect precision (minor spelling/grammar artifacts in Hungarian text).
- Security guidance is conceptual; modern systems may layer NSS/PAM/LDAP behaviors beyond this static file model.

### Study Notes
- Core takeaway: `/etc/passwd` remains identity metadata, while secret hashes belong in `/etc/shadow`.
- `*` in password field indicates account cannot authenticate through standard `login`.
- Keep focus on schema compatibility: UID/GID mapping and shell/home defaults are critical for account behavior.


