# Research: sources/base-system/shadow/tests/grouptools/gpasswd/02_gpasswd_change_member_list/config/etc/gshadow

Source group: `group-005751-24fc9c0c0fdb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/gpasswd/02_gpasswd_change_member_list/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for a `gpasswd` test focused on changing a group member list.
- **Important symbols/config:** `users:x:100:foo,bin` is the key target entry; `foo:x:1000:` defines a real test user group; many standard system groups provide realistic noise.
- **Dependencies:** Must align with `gshadow` membership data and with usernames present in `passwd` (`foo`, `bin`).
- **Integration role:** Input state before test execution; `gpasswd` should mutate membership and keep group database coherent.
- **Risks:** If `users` membership diverges from `gshadow`, test outcomes may reflect fixture inconsistency rather than `gpasswd` behavior.
- **Study notes:** Track whether test asserts exact ordering (`foo,bin`) or set-equivalence only.

### `sources/base-system/shadow/tests/grouptools/gpasswd/02_gpasswd_change_member_list/config/etc/gshadow`
- **Purpose:** Secure group database fixture paired with `/etc/group` for the same membership-change scenario.
- **Important symbols/config:** `users:*::foo,bin` mirrors `/etc/group`; most entries use `*` (locked/no usable group password), while `crontab` and `Debian-exim` use `x`.
- **Dependencies:** Must remain synchronized with `/etc/group` group names and member lists.
- **Integration role:** Verifies `gpasswd` updates both public and shadow group records, not only `/etc/group`.
- **Risks:** Inconsistent password marker conventions (`*` vs `x`) can be parser-sensitive in older tooling.
- **Study notes:** Focus on whether test validates only membership fields or full-line exact matches.

### `sources/base-system/shadow/tests/grouptools/gpasswd/02_gpasswd_change_member_list/config/etc/passwd`
- **Purpose:** User account fixture used to validate member names referenced by group entries.
- **Important symbols/config:** Contains `foo` (UID/GID 1000, `/bin/false`) and `bin` (UID/GID 2), both referenced in `users` group membership.
- **Dependencies:** Must match usernames used in `/etc/group` and `/etc/gshadow`.
- **Integration role:** Provides identity namespace for membership operations; prevents false failures from unknown users.
- **Risks:** Absence of interactive shells for test users can affect tests that assume login-capable accounts (if any such assumption exists elsewhere).
- **Study notes:** Primary interest is username presence, not password validity or shell behavior.

### `sources/base-system/shadow/tests/grouptools/gpasswd/02_gpasswd_change_member_list/config/etc/shadow`
- **Purpose:** Shadow password fixture completing account database realism for the test environment.
- **Important symbols/config:** `foo:!:` and `Debian-exim:!:` indicate locked passwords; most system users use `*`; root has a hashed password entry.
- **Dependencies:** Must be name-consistent with `passwd`; mainly orthogonal to group membership logic.
- **Integration role:** Supports toolchains that expect full NSS-like file sets during test runs.
- **Risks:** Aging fields are static and old-style; strict validators could flag them if test harness enforces modern policy checks.
- **Study notes:** For this work item, `shadow` is likely ancillary; group membership mutation should not require changes here.

