# Research: sources/base-system/shadow/tests/failures/pwck/01_pwck_system_passwd_open_failure/config/etc/gshadow

Source group: `group-005409-9e814dc8dc59`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/shadow/tests/failures/pwck/01_pwck_system_passwd_open_failure/config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/pwck/01_pwck_system_passwd_open_failure/config/etc/group)
- **Purpose:** Test fixture for `/etc/group` in a `pwck` failure scenario; provides group database content for account-consistency checks.
- **Important symbols/config:** Standard `name:passwd:GID:members` format; mostly Debian-like system groups plus `foo:x:1000:` and service groups (`crontab`, `Debian-exim`).
- **Dependencies:** Paired with `gshadow` (group security metadata) and indirectly with `passwd`/`shadow` for UID/GID/account consistency validation.
- **Integration role:** Loaded by shadow test harness under `config/etc/*` to emulate system files during `pwck` run.
- **Risks:** Cross-file drift is possible (`foo` group exists, but no `foo` user in `passwd`), which may be intentional or may trigger secondary warnings if reused outside this case.
- **Study notes:** Check whether this case expects only file-open failure or also mismatch diagnostics from extra groups/users.

### [sources/base-system/shadow/tests/failures/pwck/01_pwck_system_passwd_open_failure/config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/pwck/01_pwck_system_passwd_open_failure/config/etc/gshadow)
- **Purpose:** Companion secure group file fixture for `group`, used by shadow tools in validation paths.
- **Important symbols/config:** `name:password:admins:members`; most entries use `*` (locked/no usable group password), while `crontab` and `Debian-exim` use `x`.
- **Dependencies:** Must align with `/etc/group` group names; consumed by shadow suite functions that validate group security entries.
- **Integration role:** Supplies expected `gshadow` presence/content in the synthetic test root for `pwck`/related checks.
- **Risks:** Any missing/extra group names versus `group` can create noise unrelated to the targeted open-failure condition.
- **Study notes:** Verify if `x` vs `*` values are significant in this test, or just inherited fixture defaults.

### [sources/base-system/shadow/tests/failures/pwck/01_pwck_system_passwd_open_failure/config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/pwck/01_pwck_system_passwd_open_failure/config/etc/passwd)
- **Purpose:** Primary account database fixture for the test case; central input for `pwck`.
- **Important symbols/config:** `name:passwd:UID:GID:GECOS:home:shell`; includes system users plus `Debian-exim`; `nobody` present; no `foo` user.
- **Dependencies:** Should correspond to `shadow` by username and to `group` by primary GID values.
- **Integration role:** Represents the file that `pwck` is expected to process; case name implies test may force failure opening this file.
- **Risks:** If this file is inaccessible/corrupted by test setup, content-level consistency checks may not execute, masking other issues.
- **Study notes:** Confirm test harness manipulates permissions/path/FD state to trigger “system passwd open failure,” not data-format failure.

### [sources/base-system/shadow/tests/failures/pwck/01_pwck_system_passwd_open_failure/config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/pwck/01_pwck_system_passwd_open_failure/config/etc/shadow)
- **Purpose:** Secure password-aging fixture paired with `passwd`.
- **Important symbols/config:** `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; root has `$1$...` hash (MD5-crypt style), many system users `*`, `Debian-exim` uses `!` lock.
- **Dependencies:** Username parity with `passwd` is required for normal `pwck` account checks.
- **Integration role:** Provides realistic shadow metadata so the case isolates file-open behavior rather than missing-file defaults.
- **Risks:** Legacy hash format (`$1$`) is weak by modern standards if copied into real environments; fixture is suitable for tests only.
- **Study notes:** If expected output includes security warnings, root hash algorithm may be intentionally old to exercise warning paths.

