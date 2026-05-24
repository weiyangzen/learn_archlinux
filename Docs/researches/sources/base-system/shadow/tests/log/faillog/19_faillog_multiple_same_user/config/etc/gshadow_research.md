# Research: sources/base-system/shadow/tests/log/faillog/19_faillog_multiple_same_user/config/etc/gshadow

Source group: `group-006366-5285f75de61c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Group database fixture for `shadow` test case `19_faillog_multiple_same_user`; defines supplementary group memberships used during authentication/account checks.
- **Important symbols/config**:
  - Format: `group_name:passwd:GID:user_list`.
  - Test-relevant principals: `foo` (UID/GID 1000 owner group `foo`, plus many supplemental groups), `bar`/`baz` users exist in passwd but are mostly not group-listed.
  - System groups cover typical Debian-like baseline (`root`, `adm`, `sudo`, `users`, `nogroup`, etc.).
- **Dependencies**:
  - Must align with `passwd` (user names) and partially with `gshadow` (group metadata/members/admins).
- **Integration role**:
  - Provides POSIX group resolution context when test harness runs account/login tools against the staged `/etc`.
- **Risks**:
  - `group`/`gshadow` membership drift exists (e.g., `users` has `foo` here but not in `gshadow`; `tty` differs), which may be intentional for parser/robustness testing but can alter behavior depending on which file is authoritative.
- **Study notes**:
  - Confirm whether the test expects strict `grpck` consistency or intentionally tolerates divergence.

### `config/etc/gshadow`
- **Purpose**: Secure group-shadow fixture paired with `group`, including group admin/member lists and lock markers.
- **Important symbols/config**:
  - Format: `group:password:admins:members`.
  - Mostly `*` (locked/no valid group password), with `x` used for some entries (`crontab`, `Debian-exim`).
  - Explicit admin/member examples: `fax:*:foo:foo`, `cdrom:*:foo:foo`, `sys:*::root`.
- **Dependencies**:
  - Mirrors group names from `group`; references users from `passwd` (`foo`, `root`).
- **Integration role**:
  - Used when tools consult shadowed group credentials/admins (instead of plain `group` only).
- **Risks**:
  - Inconsistencies versus `group` can trigger warnings or edge behavior in group validation utilities.
- **Study notes**:
  - Check test scripts to see whether this inconsistency is a deliberate fault-injection input.

### `config/etc/passwd`
- **Purpose**: User account fixture for the faillog scenario; defines account identity, UID/GID mapping, homes, and shells.
- **Important symbols/config**:
  - Format: `user:x:UID:GID:gecos:home:shell`.
  - Test users: `foo` (1000), `bar` (1001), `baz` (1002).
  - Mix of service/system users and human-like accounts.
  - `Debian-exim` uses `/bin/false`; many system users use `/bin/sh`.
- **Dependencies**:
  - Password state comes from `shadow`; group membership from `group`/`gshadow`.
- **Integration role**:
  - Primary identity source for whatever command/test manipulates faillog records.
- **Risks**:
  - No duplicate usernames here despite test name “multiple_same_user”; repeated-user behavior must come from login/faillog event inputs elsewhere.
- **Study notes**:
  - Inspect sibling test data/scripts for repeated login attempts against one account (likely `foo`).

### `config/etc/shadow`
- **Purpose**: Password-aging and lock-state fixture corresponding to `passwd` users.
- **Important symbols/config**:
  - Format: `user:hash_or_marker:lastchg:min:max:warn:inactive:expire:reserved`.
  - Lock/disabled markers: `*` (non-login), `!` (`bar`, `Debian-exim`).
  - Test passwords appear deliberately simple for fixture use: `foo:a`, `baz:b`.
  - `root` has an actual hash; aging fields mostly uniform (`0:99999:7` pattern).
- **Dependencies**:
  - Must map 1:1 by username with `passwd`.
- **Integration role**:
  - Determines authentication acceptance/denial states that can produce faillog updates.
- **Risks**:
  - Extremely weak/plain fixture passwords are test-only; unsafe outside isolated test contexts.
  - Uniform aging values may hide bugs tied to expiry edge cases unless other tests cover them.
- **Study notes**:
  - To understand `multiple_same_user`, correlate these credentials with test login sequence files (failed/successful attempts).

