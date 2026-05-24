# Research: sources/base-system/shadow/tests/system/etc/login.defs

Source group: `group-007263-550c3c6b1b8e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/system/etc/login.defs`

**Purpose**
- Canonical `login.defs` fixture for shadow system tests, defining account/login defaults consumed by shadow tools and some PAM-related behavior.
- Covers authentication timing, logging, password policy, UID/GID allocation ranges, environment defaults, and account lifecycle behavior.

**Important symbols / configuration**
- Login/auth flow: `FAIL_DELAY=3`, `LOGIN_RETRIES=5`, `LOGIN_TIMEOUT=60`, `PREVENT_NO_AUTH=superuser`, `SU_WHEEL_ONLY=no`.
- Logging/audit: `FAILLOG_ENAB=yes`, `LASTLOG_ENAB=yes`, `FTMP_FILE=/var/log/btmp`, `SYSLOG_SU_ENAB=yes`, `SYSLOG_SG_ENAB=yes`.
- Password policy: `PASS_MAX_DAYS=99999`, `PASS_MIN_DAYS=0`, `PASS_MIN_LEN=5`, `PASS_WARN_AGE=7`, `PASS_ALWAYS_WARN=yes`, `OBSCURE_CHECKS_ENAB=yes`.
- Hashing: `ENCRYPT_METHOD SHA512` with SHA/BCRYPT/YESCRYPT tuning options present but commented.
- Account ID allocation: `UID_MIN/MAX`, `GID_MIN/MAX`, `SYS_UID/GID_*`, `SUB_UID/GID_*` ranges defined.
- User creation/deletion defaults: `CREATE_HOME=yes`, `USERGROUPS_ENAB=yes`, `FORCE_SHADOW=yes`, `NONEXISTENT=/nonexistent`.
- Session/env defaults: `ENV_PATH`, `ENV_SUPATH`, `UMASK=022`, `TTYGROUP=tty`, `TTYPERM=0600`, `ENVIRON_FILE=/etc/environment`.

**Dependencies**
- Shadow utilities: `login(1)`, `su(1)`, `useradd(8)`, `groupadd(8)`, `newusers(8)`, `userdel(8)`, `pwck(8)`, `chfn(1)`, `chsh(1)`.
- PAM modules/config influence effective behavior (`pam_unix`, `pam_umask`, `pam_timestamp`), so this file is not always the sole authority.
- External files referenced: `/etc/securetty`, `/etc/motd`, `/etc/nologin`, `/var/log/btmp`, `/etc/environment`, mail spool paths.

**Integration role**
- In `tests/system/etc`, this acts as a controlled policy input so tests can validate shadow behavior under explicit defaults.
- Bridges legacy `login.defs` semantics with PAM-aware environments by documenting overlap points.

**Risks / caveats**
- Security posture is mixed: `PASS_MIN_LEN=5` is weak by modern standards; `SHA512` is acceptable but cost rounds are unset.
- `DEFAULT_HOME=yes` may permit login even when home directory is inaccessible.
- `PREVENT_NO_AUTH=superuser` only hardens UID 0; non-root empty-password interpretation risk depends on broader auth stack.
- Several knobs are compile-time/feature-dependent (comments note conditional effectiveness), so behavior may vary by build.

**Study notes**
- Treat as policy fixture, not necessarily production-hardening guidance.
- When analyzing failures, cross-check PAM config first, then `login.defs` values for overlap/precedence.
- Focus test impact areas: password hashing method, UID/GID allocation boundaries, and login/audit file outputs.

