# Research: sources/base-system/shadow/tests/log/faillog/52_faillog-t-l_exclusive/config/etc/gshadow

Source group: `group-006496-af43d7c795fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/faillog/52_faillog-t-l_exclusive/config/etc/group`
- **Purpose**: Group database fixture for a `shadow` test scenario (`faillog` + `-t/-l` exclusivity case), providing deterministic GID/name resolution.
- **Important symbols/config**: Standard `/etc/group` format `name:x:GID:members`; mostly empty member lists; includes canonical system groups (`root`, `daemon`, `shadow`, `utmp`, `nogroup`) plus service groups (`www-data`, `Debian-exim`, `crontab`).
- **Dependencies**: Must align with `/etc/passwd` primary GIDs and with `/etc/gshadow` group names/GIDs.
- **Integration role**: Supplies group metadata used when test binaries enumerate or format account/login failure data.
- **Risks**: If group names or GIDs drift from paired fixtures, tests may fail for reasons unrelated to `faillog` logic; empty member fields can hide supplementary-group behavior.
- **Study notes**: Coverage is broad for low-numbered system GIDs; good for testing display/lookup paths without user-specific membership complexity.

### FILE: `sources/base-system/shadow/tests/log/faillog/52_faillog-t-l_exclusive/config/etc/gshadow`
- **Purpose**: Secure group shadow fixture paired with `group`, controlling group-password/admin/member state.
- **Important symbols/config**: Format `group:password:admins:members`; most entries use `*` (group password disabled), while `crontab` and `Debian-exim` use `x`.
- **Dependencies**: Name parity with `/etc/group` is required; parser behavior in `shadow` tools depends on valid 4-field structure.
- **Integration role**: Ensures tests run against realistic group-shadow records even when group passwords/admins are not actively used.
- **Risks**: Inconsistent password markers (`*` vs `x`) can produce edge-case behavior in tools that interpret lock/placeholder semantics differently.
- **Study notes**: Fixture appears intentionally minimal (no admins/members), emphasizing account lookup paths over group administration logic.

### FILE: `sources/base-system/shadow/tests/log/faillog/52_faillog-t-l_exclusive/config/etc/passwd`
- **Purpose**: User account fixture for deterministic UID/GID, shell, and home-directory resolution in the test environment.
- **Important symbols/config**: Standard `/etc/passwd` `user:x:UID:GID:gecos:home:shell`; mostly system/service users; includes `root` and `nobody`; `Debian-exim` uses `/bin/false`.
- **Dependencies**: Primary GIDs should exist in `/etc/group`; usernames must map to `/etc/shadow` entries.
- **Integration role**: Drives which accounts `faillog` can list/filter and how output labels IDs.
- **Risks**: Limited account set may miss behaviors tied to normal interactive users; service-account shells (`/bin/sh`, `/bin/false`) may affect test assumptions about “login-capable” users.
- **Study notes**: Fixture is Debian-like and intentionally system-account heavy, useful for validating filtering logic around non-human accounts.

### FILE: `sources/base-system/shadow/tests/log/faillog/52_faillog-t-l_exclusive/config/etc/shadow`
- **Purpose**: Password-aging and lock-state fixture backing `passwd` entries for authentication-related tooling behavior.
- **Important symbols/config**: Format `user:hash:lastchg:min:max:warn:inactive:expire:reserved`; `root` has an MD5-style hash (`$1$...`), most others are `*` (locked/unusable), `Debian-exim` is `!` (locked).
- **Dependencies**: Username parity with `/etc/passwd` is critical; field counts and numeric aging values must remain parseable by `shadow` utilities.
- **Integration role**: Provides realistic lock/aging states that can influence whether users are considered valid for login/failure reporting paths.
- **Risks**: Legacy MD5 hash marker for `root` may not reflect modern policy; mixed lock markers (`*` vs `!`) can create subtle interpretation differences across tools.
- **Study notes**: Aging values are uniform for non-root accounts, suggesting fixture focus is identity/lock-state parsing rather than detailed password-policy edge cases.

