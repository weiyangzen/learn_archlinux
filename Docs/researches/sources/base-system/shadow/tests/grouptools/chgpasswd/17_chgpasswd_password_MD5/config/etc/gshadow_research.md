# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/17_chgpasswd_password_MD5/config/etc/gshadow

Source group: `group-005702-080a9116a0f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/chgpasswd/17_chgpasswd_password_MD5/config/etc/group`
- **Purpose**: Static `/etc/group` fixture for the `chgpasswd` MD5 test case; defines baseline group namespace and GID mapping.
- **Important symbols/config**: Standard `name:x:GID:members` entries; many system groups plus `crontab` (GID 101) and `Debian-exim` (GID 102). Most member lists are empty.
- **Dependencies**: Must stay consistent with `/etc/passwd` primary GIDs and with `/etc/gshadow` group names.
- **Integration role**: Input state loaded by test harness before running group/password update tooling; provides deterministic group metadata.
- **Risks**: Any mismatch with `passwd`/`gshadow` (missing group, GID drift) can cause test failures unrelated to MD5 behavior.
- **Study notes**: Not all groups require corresponding users here; this is normal for system fixtures.

### `sources/base-system/shadow/tests/grouptools/chgpasswd/17_chgpasswd_password_MD5/config/etc/gshadow`
- **Purpose**: Companion `/etc/gshadow` fixture for secure group password/admin/member metadata.
- **Important symbols/config**: Format `group:passwd:admins:members`; most groups use `*` (no valid group password). `crontab` and `Debian-exim` use `x`.
- **Dependencies**: Group names must mirror `/etc/group`; semantic interaction with tools that read/write group password state.
- **Integration role**: Ensures `chgpasswd`/group tools run against realistic shadow-group data, not just `/etc/group`.
- **Risks**: `x` vs `*` handling may vary by code path; if parser assumptions differ, tests may fail for fixture-format reasons.
- **Study notes**: Empty admin/member fields across the board indicates this fixture focuses on password-field behavior, not membership logic.

### `sources/base-system/shadow/tests/grouptools/chgpasswd/17_chgpasswd_password_MD5/config/etc/passwd`
- **Purpose**: Baseline `/etc/passwd` user database fixture used with the same test scenario.
- **Important symbols/config**: Standard `user:x:UID:GID:gecos:home:shell`; includes core system users and `Debian-exim` with `/bin/false`.
- **Dependencies**: UIDs/GIDs should align with `/etc/group`; usernames should align with `/etc/shadow`.
- **Integration role**: Provides account identity and primary-group linkage while secret hashes are stored separately in `/etc/shadow`.
- **Risks**: Missing user/group alignment can trigger account-resolution errors that mask the intended `chgpasswd` MD5 assertion.
- **Study notes**: Password field is `x` for all users, correctly delegating secrets to `/etc/shadow`.

### `sources/base-system/shadow/tests/grouptools/chgpasswd/17_chgpasswd_password_MD5/config/etc/shadow`
- **Purpose**: Secure password-aging fixture; key file for validating MD5-encoded password handling.
- **Important symbols/config**: `root` has `$1$...` hash prefix (MD5 crypt). Most system users are locked with `*`; `Debian-exim` is `!` (locked). Aging fields are populated uniformly.
- **Dependencies**: Username set must match `/etc/passwd`; hash-format expectations depend on `chgpasswd` crypt-method logic.
- **Integration role**: Likely the primary assertion target for this test variant (`password_MD5`), either as initial state or expected transformation baseline.
- **Risks**: MD5 is weak/legacy; acceptable for regression testing but insecure in production contexts.
- **Study notes**: The `$1$` marker is the strongest clue this fixture is specifically about MD5 crypt compatibility behavior.

