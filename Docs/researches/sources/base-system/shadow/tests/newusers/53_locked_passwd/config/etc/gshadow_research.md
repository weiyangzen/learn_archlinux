# Research: sources/base-system/shadow/tests/newusers/53_locked_passwd/config/etc/gshadow

Source group: `group-006802-296a44aaa36a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/53_locked_passwd/config/etc/group`
- **Purpose**: Fixture `group` database for the `shadow` `newusers` test case `53_locked_passwd`.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `sudo`, etc.) with expected low GIDs.
  - Custom test group: `myuser:x:424242:`.
  - Member list for `myuser` is empty; users can still belong via primary GID in `passwd`.
- **Dependencies**:
  - Must align with `/etc/passwd` primary GIDs.
  - Password shadowing relationship with `/etc/gshadow` (same group names).
- **Integration role**:
  - Provides group namespace and GID mapping used when `newusers` creates/updates accounts.
- **Risks/edge cases**:
  - Potential mismatch risk if a group exists here but not in `gshadow`.
  - Empty member lists can be misread if a tool ignores primary-group semantics.
- **Study notes**:
  - Format: `name:passwd_placeholder:gid:members`.
  - `x` indicates group password data is expected in `gshadow`.

---

### `sources/base-system/shadow/tests/newusers/53_locked_passwd/config/etc/gshadow`
- **Purpose**: Secure group-password/admin companion fixture for the same test.
- **Important symbols/config**:
  - Most groups use `*` (non-usable/locked group password).
  - Some entries (`crontab`, `Debian-exim`, `myuser`) use `x`, intentionally differing from `*`.
  - Admin/member fields are empty throughout (`::`).
- **Dependencies**:
  - One-to-one group-name correspondence with `/etc/group`.
- **Integration role**:
  - Exercises how tooling handles mixed `gshadow` password markers while processing users/groups.
- **Risks/edge cases**:
  - Mixed `*` vs `x` markers may trigger behavior differences across parsers/implementations.
- **Study notes**:
  - Format: `name:passwd:admins:members`.
  - In tests, these markers are often used to drive lock-state/path handling rather than real auth.

---

### `sources/base-system/shadow/tests/newusers/53_locked_passwd/config/etc/passwd`
- **Purpose**: Account identity fixture for system users plus test users `myuser1`–`myuser7`.
- **Important symbols/config**:
  - Test users:
    - UIDs `424242`..`424248`.
    - Shared primary GID `424242` (maps to group `myuser`).
    - Shell `/bin/bash`, home `/home`.
  - Service/system accounts mostly use `/bin/sh`; `Debian-exim` uses `/bin/false`.
- **Dependencies**:
  - Password placeholder `x` defers actual password data to `/etc/shadow`.
  - GID references depend on `/etc/group` existence.
- **Integration role**:
  - Defines account rows that `newusers` and related test logic will reconcile against `shadow`.
- **Risks/edge cases**:
  - Shared group for multiple users tests primary-group handling.
  - Non-unique home path (`/home` for all test users) is acceptable for fixture logic but nonstandard operationally.
- **Study notes**:
  - Format: `name:x:uid:gid:gecos:home:shell`.
  - `nobody`/system accounts provide baseline noise so tests verify selective updates.

---

### `sources/base-system/shadow/tests/newusers/53_locked_passwd/config/etc/shadow`
- **Purpose**: Password-aging and lock-state fixture backing `/etc/passwd`.
- **Important symbols/config**:
  - System/service accounts mostly use `*` (no password login).
  - `Debian-exim` uses `!` (explicitly locked).
  - `root` and `myuser*` have hash values (`$1$...`, MD5-style).
  - Test variation across `myuser1`–`myuser7`:
    - Different last-change/min/max/warn values (`myuser2` differs).
    - Expire/inactive permutations (`myuser3`/`myuser4`/`myuser5`/`myuser6`/`myuser7`).
- **Dependencies**:
  - Usernames must match `/etc/passwd` exactly.
  - Semantics consumed by `newusers`, `passwd`, `chage`, and login stack.
- **Integration role**:
  - Core fixture for validating lock/aging behavior in `53_locked_passwd`.
- **Risks/edge cases**:
  - Legacy MD5 hash format is weak in real systems, but valid for deterministic tests.
  - Distinguishing `*` vs `!` lock markers is implementation-sensitive and likely central to this test.
- **Study notes**:
  - Format: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - The `myuser*` matrix appears designed to force code paths around password/aging boundary values.

