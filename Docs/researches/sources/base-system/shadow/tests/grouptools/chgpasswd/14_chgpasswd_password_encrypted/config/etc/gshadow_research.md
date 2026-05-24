# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/14_chgpasswd_password_encrypted/config/etc/gshadow

Source group: `group-005696-43b422290401`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/shadow/tests/grouptools/chgpasswd/14_chgpasswd_password_encrypted/config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/chgpasswd/14_chgpasswd_password_encrypted/config/etc/group)
- **Purpose:** Baseline `/etc/group` fixture for the `chgpasswd` encrypted-password test case.
- **Important symbols/config:**
  - Format: `group_name:passwd_field:GID:members`.
  - `passwd_field` is uniformly `x`, indicating group password data is expected in `/etc/gshadow`.
  - System groups and fixed GIDs (e.g., `root:0`, `users:100`, `nogroup:65534`) create deterministic identity mapping.
- **Dependencies:** Must stay aligned with matching entries in `gshadow`; GIDs should match primary GIDs used in `passwd`.
- **Integration role:** Provides the non-secret group registry that `chgpasswd`/group-management tools resolve while updating group passwords.
- **Risks:**
  - Missing/misaligned group names vs `gshadow` can break updates or assertions.
  - GID drift would invalidate cross-file consistency expected by tests.
- **Study notes:** Focus on how test harness mutates password-related fields while keeping names/GIDs stable.

### [sources/base-system/shadow/tests/grouptools/chgpasswd/14_chgpasswd_password_encrypted/config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/chgpasswd/14_chgpasswd_password_encrypted/config/etc/gshadow)
- **Purpose:** Secure group credential fixture paired with `/etc/group`.
- **Important symbols/config:**
  - Format: `group_name:passwd:admins:members`.
  - Most groups use `*` in `passwd` (effectively no usable group password).
  - `crontab` and `Debian-exim` use `x` in `passwd`, likely serving as explicit placeholders in this fixture for password-update behavior.
  - Admin/member lists are empty across entries.
- **Dependencies:** One-to-one name correspondence with `/etc/group`; consumed by shadow-utils group password codepaths.
- **Integration role:** Primary target file for `chgpasswd` encrypted group password operations.
- **Risks:**
  - Ambiguity of `x` vs real hash semantics can cause brittle expectations if parser behavior changes.
  - Empty admin/member fields mean test isolates password handling only (not membership/admin logic).
- **Study notes:** Key file for this case; inspect expected post-run diffs here first.

### [sources/base-system/shadow/tests/grouptools/chgpasswd/14_chgpasswd_password_encrypted/config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/chgpasswd/14_chgpasswd_password_encrypted/config/etc/passwd)
- **Purpose:** Account database fixture to provide a coherent system context.
- **Important symbols/config:**
  - Format: `user:passwd:UID:GID:gecos:home:shell`.
  - Password field is `x` for all users, delegating secrets to `/etc/shadow`.
  - Mostly system/service users with non-interactive shells; `root` uses `/bin/bash`.
- **Dependencies:** Primary GIDs should exist in `/etc/group`; usernames should exist in `/etc/shadow`.
- **Integration role:** Not the direct `chgpasswd` target (group tool), but required for realistic NSS/shadow fixture integrity.
- **Risks:**
  - UID/GID mismatches can introduce side effects unrelated to group-password logic.
  - Service account shell/home assumptions may affect broader harness behavior.
- **Study notes:** Treat as support fixture; verify only consistency, not password mutation behavior.

### [sources/base-system/shadow/tests/grouptools/chgpasswd/14_chgpasswd_password_encrypted/config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/chgpasswd/14_chgpasswd_password_encrypted/config/etc/shadow)
- **Purpose:** Secure user-password/aging fixture paired with `/etc/passwd`.
- **Important symbols/config:**
  - Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an MD5 hash (`$1$...`), others mostly `*` (disabled), `Debian-exim` uses `!` (locked).
  - Aging fields are populated (`12977`/`12991`, `0:99999:7`) for deterministic parsing.
- **Dependencies:** Username alignment with `/etc/passwd`; shadow-utils parsers for lock/hash semantics.
- **Integration role:** Background authenticity for system credential state; likely unaffected by group-password test actions.
- **Risks:**
  - Legacy hash type (`$1$`) is weak by modern standards (acceptable for fixture realism, not production guidance).
  - Confusing `*` vs `!` lock semantics can cause mistaken assertions in related tests.
- **Study notes:** Useful as a control baseline: if this file changes during `chgpasswd` group tests, that likely signals unintended side effects.

