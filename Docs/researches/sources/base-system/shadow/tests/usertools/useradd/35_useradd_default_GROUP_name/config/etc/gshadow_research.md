# Research: sources/base-system/shadow/tests/usertools/useradd/35_useradd_default_GROUP_name/config/etc/gshadow

Source group: `group-007834-288426070b08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/35_useradd_default_GROUP_name/config/etc/group)

- **Purpose**: Baseline group database fixture for the `useradd` test case `35_useradd_default_GROUP_name`; defines which group names/GIDs already exist before test actions.
- **Important symbols/configuration**:
  - Standard `/etc/group` format: `name:passwd_placeholder:gid:members`.
  - Key anchors likely relevant to default-group behavior: `users:x:100:` and `nogroup:x:65534:`.
  - Includes many low/system GIDs plus `crontab:101` and `Debian-exim:102`.
- **Dependencies**:
  - Must stay consistent with `passwd` primary GIDs and with `gshadow` group names.
  - Consumed by shadow-utils NSS/parsing logic during `useradd` execution.
- **Integration role**:
  - Provides deterministic pre-state so test can verify how `useradd` resolves/creates a default group name under existing namespace constraints.
- **Risks**:
  - Fixture is distro-shaped (Debian-like names/GIDs); portability assumptions can leak into expectations.
  - Any mismatch with paired files (`passwd`, `gshadow`) can cause failures unrelated to target behavior.
- **Study notes**:
  - Check whether the test expects collision handling with existing group names versus creation of new user-private groups.
  - Track whether GID `100` (`users`) is treated specially by the test logic or only as background data.

### [config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/35_useradd_default_GROUP_name/config/etc/gshadow)

- **Purpose**: Shadow group database fixture matching `group`, used when tools require secure group metadata.
- **Important symbols/configuration**:
  - `/etc/gshadow` format: `name:passwd:admins:members`.
  - Most entries use `*` (no valid group password); `crontab` and `Debian-exim` use `x`.
  - Empty admin/member fields throughout.
- **Dependencies**:
  - Group name set must mirror `/etc/group`; ordering is similar and supports direct lookup consistency.
- **Integration role**:
  - Ensures `useradd`/supporting library calls that touch group shadow info run in a realistic environment, not just plain `group`.
- **Risks**:
  - Divergence from `/etc/group` names causes ambiguous failures in group-management code paths.
  - Different password markers (`*` vs `x`) may alter edge behavior if test unexpectedly inspects lock semantics.
- **Study notes**:
  - Verify whether test assertions depend only on existence or also on exact gshadow password token values.

### [config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/35_useradd_default_GROUP_name/config/etc/passwd)

- **Purpose**: Baseline user account database fixture defining existing users, UIDs, primary GIDs, homes, and shells.
- **Important symbols/configuration**:
  - `/etc/passwd` format: `name:passwd_placeholder:uid:gid:gecos:home:shell`.
  - Contains system/service users plus `nobody` (UID/GID `65534`) and `Debian-exim` (UID/GID `102`).
  - Primary GIDs align with entries in `/etc/group`.
- **Dependencies**:
  - Coupled with `/etc/group` for primary group resolution.
  - Coupled with `/etc/shadow` for password-aging/auth fields.
- **Integration role**:
  - Establishes pre-existing account namespace so `useradd` behavior can be tested without host-machine interference.
- **Risks**:
  - UID/GID collisions or inconsistent entries across fixtures can mask the target default-group-name behavior.
  - Shell/home choices (for service users) may influence unrelated validation paths if test unexpectedly touches login-class rules.
- **Study notes**:
  - Focus on how `useradd` chooses primary group when username/groupname interactions occur, given this existing account set.

### [config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/35_useradd_default_GROUP_name/config/etc/shadow)

- **Purpose**: Shadow password/aging fixture paired with `passwd`; supplies authentication-state realism for existing users.
- **Important symbols/configuration**:
  - `/etc/shadow` format: `name:hash_or_lock:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an actual hash; most accounts use `*` (non-login); `Debian-exim` uses `!` (locked).
  - Aging values are largely uniform (`0:99999:7` patterns).
- **Dependencies**:
  - Usernames must match `/etc/passwd` exactly.
  - Parsed by shadow-utils during account operations even when password content is not the test’s primary concern.
- **Integration role**:
  - Prevents test environment from being under-specified; keeps account-management calls on normal code paths.
- **Risks**:
  - If shadow entries drift from `passwd`, failures may appear as account DB corruption rather than `useradd` default-group logic issues.
  - Static historical `lastchg` values can be brittle only if tests compare date-sensitive fields (not visible here).
- **Study notes**:
  - Treat this file as structural support; the key research target remains group-name defaulting, but shadow consistency is required for clean isolation.

