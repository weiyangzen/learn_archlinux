# Research: sources/base-system/shadow/man/zh_TW/man5/passwd.5

Source group: `group-004512-8b518c41b2fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/man/zh_TW/man5/passwd.5`

### Purpose
Traditional Chinese (`zh_TW`) man page for `passwd(5)` describing the `/etc/passwd` file format, semantics of each field, and operational/security notes around password handling and account login behavior.

### Important Symbols / Configuration
- Canonical record format:
  - `account:password:UID:GID:GECOS:directory:shell`
- Field meanings documented:
  - `account`, `password`, `UID`, `GID`, `GECOS`, `directory` (`$HOME`), `shell`
- Security-related value conventions:
  - `password` may be encrypted hash, `*`, or shadow placeholder behavior reference
  - Empty shell defaults to `/bin/sh`
  - Non-existent shell prevents `login(1)` login
- File paths called out:
  - `/etc/passwd` (primary)
  - `/etc/shadow` (shadowed password storage)
  - `/etc/group` (GID validity relation)

### Dependencies / Cross-References
- Command/manpage references:
  - `passwd(1)`, `login(1)`, `su(1)`, `group(5)`, `shadow(5)`
  - Also mentions `rlogin(1)`, `rsh(1)`, `cron(1)`, `at(1)` in lockout caveats
- Uses classic roff man macros (`.TH`, `.SH`, `.TP`, `.BR`, etc.), consistent with man-db toolchain expectations.

### Integration Role
- Documentation artifact in shadow’s localized man tree.
- Provides user/admin guidance complementing actual account-management binaries and PAM/login stack behavior.
- Helps explain why `/etc/passwd` remains world-readable while secrets move to `/etc/shadow`.

### Risks / Caveats
- Translation is old (dated `2000/11/26`) and based on older upstream text (`1998`), so behavior notes may not fully match modern PAM/systemd-hardening practices.
- Contains historically accurate but potentially misleading modern guidance (e.g., `*` lock semantics and non-password login vectors), which should be validated against current distro policy.
- Wording quality/encoding artifacts suggest possible localization drift; technical intent should be cross-checked with current upstream English manpages.

### Study Notes
- Core takeaway: `passwd(5)` is an identity-mapping database first, credential container second (or pointer when shadow is enabled).
- For secure account lock analysis, treat this page as baseline history and compare with:
  - current `shadow(5)`/`passwd(5)` upstream,
  - PAM module behavior,
  - distro-specific account lock tooling (`passwd -l`, `usermod -L`, shell lockdown, expiry).

