# Research: sources/base-system/shadow/tests/chroot/useradd/01_useradd--root/config_chroot/etc/login.defs

Source group: `group-004747-76fab17f8118`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chroot/useradd/01_useradd--root/config_chroot/etc/group`
- **Purpose**: Baseline group database for a chrooted `useradd --root` test fixture.
- **Important symbols/config**: Standard system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`) plus test-relevant entries like `myuser:x:424242:`.
- **Dependencies**: Must align with `/etc/passwd` primary GIDs and `/etc/gshadow` group names.
- **Integration role**: Provides existing group namespace so `useradd` can resolve/allocate group IDs and membership behavior under chroot.
- **Risks/oddities**: No group for GID `424243` (while `testsuite` in passwd uses that GID) suggests intentional fixture mismatch for edge-case coverage.
- **Study notes**: Format is `name:passwd_placeholder:gid:member_list`; member lists are empty in this fixture.

### `sources/base-system/shadow/tests/chroot/useradd/01_useradd--root/config_chroot/etc/gshadow`
- **Purpose**: Shadowed group-password/administration counterpart to `/etc/group` in the same fixture.
- **Important symbols/config**: Most entries use `*` (locked/no usable group password), while `crontab`, `Debian-exim`, `myuser` use `x`.
- **Dependencies**: Group names should correspond to `/etc/group`; tools may read both files when updating groups.
- **Integration role**: Lets tests verify group updates in environments where both `group` and `gshadow` exist.
- **Risks/oddities**: Mixed `*` vs `x` placeholders can surface parser/update-path differences; good for compatibility testing.
- **Study notes**: Format is `group:passwd:admins:members`; admins/members are empty throughout.

### `sources/base-system/shadow/tests/chroot/useradd/01_useradd--root/config_chroot/etc/login.defs`
- **Purpose**: Policy/config source used by shadow utilities (`useradd`, `userdel`, login-related tools) inside chroot.
- **Important symbols/config**:
  - `UID_MIN 1000`, `UID_MAX 60000`, `GID_MIN 1000`, `GID_MAX 60000` (auto-allocation ranges).
  - `USERGROUPS_ENAB yes` (default per-user group behavior).
  - `UMASK 022`, `MAIL_DIR /var/mail`, password aging (`PASS_MAX_DAYS 99999`, etc.).
  - Logging/login controls (`FAILLOG_ENAB yes`, `LOGIN_RETRIES 5`, `LOGIN_TIMEOUT 60`).
- **Dependencies**: Consumed by shadow tools; behavior may still be overridden by PAM for auth-related settings (noted in file comments).
- **Integration role**: Defines deterministic defaults for `useradd --root` test outcomes (UID/GID selection, home perms, group creation semantics).
- **Risks/oddities**: Many options are documented as PAM-obsoleted; relying on them outside this controlled test context can mislead expectations.
- **Study notes**: This is Debian-style, heavily commented, and useful for understanding which knobs `useradd` still honors directly.

### `sources/base-system/shadow/tests/chroot/useradd/01_useradd--root/config_chroot/etc/passwd`
- **Purpose**: Baseline account database in the chroot fixture.
- **Important symbols/config**:
  - Standard system users plus `myuser:x:424242:424242::/home/:/bin/sh`.
  - `testsuite::424243:424243::/home:/bin/bash` has **empty password field** in passwd and high UID/GID.
- **Dependencies**: UID/GID mappings should correspond with `/etc/group`; password auth state typically resolved via `/etc/shadow`.
- **Integration role**: Seed state for tests that mutate accounts with `useradd --root`, including behavior when users already exist.
- **Risks/oddities**:
  - `testsuite` has no matching shadow entry in provided `/etc/shadow`.
  - `testsuite` GID `424243` has no visible matching group entry.
  - These may be intentional edge conditions for robustness testing.
- **Study notes**: Field format `name:passwd:uid:gid:gecos:home:shell`; `/bin/false` on `Debian-exim` models non-login service account.

### `sources/base-system/shadow/tests/chroot/useradd/01_useradd--root/config_chroot/etc/shadow`
- **Purpose**: Secure password/aging database corresponding to passwd users.
- **Important symbols/config**:
  - Root and `myuser` have MD5-hash style entries (`$1$...`).
  - Many system accounts use `*` (locked), `Debian-exim` uses `!` (disabled login).
  - Aging fields mostly `:0:99999:7`.
- **Dependencies**: Should track `/etc/passwd` user list; used by authentication/account-management utilities.
- **Integration role**: Enables tests around user creation/update when shadow file exists and contains mixed lock states.
- **Risks/oddities**:
  - Missing `testsuite` shadow entry despite passwd entry.
  - MD5 hashes are weak for production but acceptable as deterministic fixture data.
- **Study notes**: Distinguish lock markers: `*` (no valid password), `!` (account/password locked), hash prefixes (`$1$`) identify algorithm class.

