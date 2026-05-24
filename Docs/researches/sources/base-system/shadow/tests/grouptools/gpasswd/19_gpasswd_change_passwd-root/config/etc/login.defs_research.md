# Research: sources/base-system/shadow/tests/grouptools/gpasswd/19_gpasswd_change_passwd-root/config/etc/login.defs

Source group: `group-005819-cc68b5292b84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/gpasswd/19_gpasswd_change_passwd-root/config/etc/group`
- **Purpose**: Seed `/etc/group` for the `gpasswd` test case (`19_gpasswd_change_passwd-root`), defining group names, GIDs, and member lists.
- **Important symbols/config**: `root:x:0:` (target admin group), `foo:x:1000:` (non-system test principal), many Debian-style system groups, and `nogroup:65534`.
- **Dependencies**: Must stay consistent with `/etc/passwd` primary GIDs and `/etc/gshadow` group-name set.
- **Integration role**: Baseline group database consumed by shadow tools during the test run; `gpasswd` updates group password/admin/member state across group/gshadow.
- **Risks**: Any group-name/GID drift against `passwd` or `gshadow` can cause false failures not related to `gpasswd` behavior.
- **Study notes**: Focus on `root` and `foo` entries when tracing test assertions; most other lines are fixture realism.

### `sources/base-system/shadow/tests/grouptools/gpasswd/19_gpasswd_change_passwd-root/config/etc/gshadow`
- **Purpose**: Secure group database fixture for `gpasswd`, pairing each group with password/admin/member metadata.
- **Important symbols/config**: Most groups use `*` (locked/no usable group password); `crontab` and `Debian-exim` use `x`; `foo:*::`.
- **Dependencies**: Group names must match `/etc/group` exactly; format is `group:passwd:admins:members`.
- **Integration role**: Primary file `gpasswd` modifies for group password/admin/member changes, while `/etc/group` mirrors public group info.
- **Risks**: `x` vs `*` semantics can affect expectations if test checks exact token values; name mismatches break shadow tool lookups.
- **Study notes**: For this case, inspect expected before/after of `root` entry in `gshadow` first.

### `sources/base-system/shadow/tests/grouptools/gpasswd/19_gpasswd_change_passwd-root/config/etc/login.defs`
- **Purpose**: Provide global shadow/login defaults in test environment.
- **Important symbols/config**: `ENV_SUPATH`, `ENV_PATH`, `UMASK 022`, `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`, `GID_MIN 1000`, `UID_MIN 1000`, `SYSLOG_SU_ENAB yes`, `SYSLOG_SG_ENAB yes`.
- **Dependencies**: Read by multiple shadow utilities; behavior may still be overridden by PAM in real systems.
- **Integration role**: Context/config backdrop for tool execution; likely not the main subject of this specific `gpasswd` password-change test, but ensures deterministic defaults.
- **Risks**: If harness unexpectedly relies on PAM or host defaults, `login.defs` assumptions may not fully apply.
- **Study notes**: Treat as environmental control file; only chase it if test outcome depends on policy defaults.

### `sources/base-system/shadow/tests/grouptools/gpasswd/19_gpasswd_change_passwd-root/config/etc/passwd`
- **Purpose**: Account database fixture mapping usernames to UID/GID/home/shell.
- **Important symbols/config**: `root:x:0:0:...:/bin/bash`, `foo:x:1000:1000:::/bin/false`, service/system accounts, `nobody:65534`.
- **Dependencies**: Primary GIDs must exist in `/etc/group`; usernames should align with `/etc/shadow`.
- **Integration role**: Provides identity context for who invokes or is referenced by `gpasswd` operations in test sandbox.
- **Risks**: UID/GID mismatch with group file can produce permission/auth side effects unrelated to target behavior.
- **Study notes**: `foo` is likely a control/non-privileged actor; `root` is privileged actor for this case.

### `sources/base-system/shadow/tests/grouptools/gpasswd/19_gpasswd_change_passwd-root/config/etc/shadow`
- **Purpose**: Secure password/aging fixture for user accounts.
- **Important symbols/config**: `root` has MD5 hash (`$1$...`) and aging fields; many system users are `*` (locked); `Debian-exim` and `foo` are `!` (disabled login).
- **Dependencies**: Usernames must match `/etc/passwd`; aging defaults align with `login.defs` style values.
- **Integration role**: Enables authentication/privilege state needed by tools in the test environment, especially root-driven operations.
- **Risks**: Legacy MD5 hash format and fixed day counters are test-fixture artifacts; changing them can alter auth-path behavior.
- **Study notes**: For root-password-change-related group tests, confirm whether auth path consults user shadow credentials or only effective UID/root privileges.

