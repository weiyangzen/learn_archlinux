# Research: sources/base-system/shadow/tests/chroot/lastlog/01_lastlog--root/config_chroot/etc/login.defs

Source group: `group-004722-fa3ffa85a0e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chroot/lastlog/01_lastlog--root/config_chroot/etc/group`
- **Purpose**: Static group database fixture for a chrooted shadow test (`lastlog` scenario as `root`).
- **Important symbols/config**: Standard system groups (`root`, `tty`, `adm`, `sudo`, etc.), service groups (`www-data`, `Debian-exim`), plus test-specific `myuser:x:424242:`.
- **Dependencies**: Consumed via `files` NSS backend and shadow/group-aware tools (`login`, `su`, `id`, `groups`, user/group management binaries).
- **Integration role**: Supplies deterministic GID/name mapping so account/session behavior in test chroot is reproducible.
- **Risks**:  
  - Fixture drift vs other account files (`passwd`, `gshadow`) can create false test failures.  
  - High custom IDs (424242) may exercise edge handling but can also hide assumptions about typical UID/GID ranges.
- **Study notes**: Entry ordering is mostly Debian-like baseline; `disk` appears late but valid. Focus on cross-file consistency, not order.

### FILE: `sources/base-system/shadow/tests/chroot/lastlog/01_lastlog--root/config_chroot/etc/gshadow`
- **Purpose**: Secure group-password/admin membership fixture paired with `/etc/group`.
- **Important symbols/config**: Most groups use `*` (locked/no direct group password); `crontab`, `Debian-exim`, `myuser` use `x`.
- **Dependencies**: Used by shadow-aware group tooling (`gpasswd`, `newgrp`, libc/group resolution where applicable).
- **Integration role**: Completes group security state for the chroot so tests run with realistic group metadata.
- **Risks**:  
  - `x` vs `*` semantics differ; incorrect expectations in tests can misread account lock/password behavior.  
  - Any missing/extra group relative to `/etc/group` can cause mismatch behavior.
- **Study notes**: No explicit admins/members are populated (`::`), keeping fixture minimal and deterministic.

### FILE: `sources/base-system/shadow/tests/chroot/lastlog/01_lastlog--root/config_chroot/etc/login.defs`
- **Purpose**: Baseline login/shadow policy config inside test chroot.
- **Important symbols/config**:  
  - Logging/session: `FAILLOG_ENAB yes`, `FTMP_FILE /var/log/btmp`, `SYSLOG_SU_ENAB yes`, `SYSLOG_SG_ENAB yes`.  
  - Paths/env: `ENV_SUPATH`, `ENV_PATH`.  
  - TTY/session defaults: `TTYGROUP tty`, `TTYPERM 0600`, `UMASK 022`, `LOGIN_TIMEOUT 60`, `LOGIN_RETRIES 5`.  
  - Account ranges: `UID_MIN 1000..60000`, `GID_MIN 1000..60000`.  
  - Password aging defaults: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`.
- **Dependencies**: Read by shadow utilities and login-related programs; partially superseded by PAM (explicitly noted in file comments).
- **Integration role**: Provides deterministic policy surface for auth/account tools during chroot test execution.
- **Risks**:  
  - Many options are marked PAM-obsoleted; behavior may differ across environments depending on PAM stack presence/config.  
  - `ENCRYPT_METHOD` unset while fixture hashes are MD5-formatted (`$1$`), so hash-policy assumptions should not be inferred from this file alone.
- **Study notes**: `LASTLOG_ENAB` is commented under “OBSOLETED BY PAM”; relevant when interpreting why `lastlog` behavior may be tool/PAM-version dependent.

### FILE: `sources/base-system/shadow/tests/chroot/lastlog/01_lastlog--root/config_chroot/etc/passwd`
- **Purpose**: User/account identity fixture for the chroot test.
- **Important symbols/config**:  
  - `root` uses `/bin/bash`; most system users use `/bin/sh` and service homes.  
  - Test users: `myuser:x:424242:424242::/home/:/bin/sh`; `testsuite::424243:424243::/home:/bin/bash`.  
  - `Debian-exim` shell is `/bin/false` (non-login service account).
- **Dependencies**: Primary passwd database for NSS lookups and login/account utilities.
- **Integration role**: Defines accounts used by the `lastlog` test scenario and system background identities.
- **Risks**:  
  - `testsuite` has empty password field in `passwd` and no matching `shadow` entry in provided fixture, which can trigger implementation-specific auth behavior.  
  - Nonstandard home path for `myuser` (`/home/` without username suffix) may expose path-handling assumptions.
- **Study notes**: High test UIDs/GIDs (424242/424243) likely intentional to avoid collisions and verify large numeric handling.

### FILE: `sources/base-system/shadow/tests/chroot/lastlog/01_lastlog--root/config_chroot/etc/shadow`
- **Purpose**: Secure password-aging/auth fixture corresponding to `/etc/passwd`.
- **Important symbols/config**:  
  - `root` and `myuser` have MD5-crypt hashes (`$1$...`).  
  - Most system/service accounts are locked with `*`; `Debian-exim` uses `!` (explicitly disabled).  
  - Aging fields largely uniform: `:0:99999:7:::`.
- **Dependencies**: Used by PAM/unix auth modules and shadow utilities (`passwd`, `chage`, `login`, etc.).
- **Integration role**: Establishes controlled authentication state in the chroot for deterministic test behavior.
- **Risks**:  
  - MD5 hashes are legacy/weak by modern standards; acceptable for fixture realism but unsuitable for production assumptions.  
  - Missing `testsuite` shadow entry relative to `/etc/passwd` may be deliberate edge coverage but can also mask fixture inconsistency.
- **Study notes**: Day counters (`12977`, `12991`) are fixed historical values; tests should treat them as fixture constants, not current-time semantics.

