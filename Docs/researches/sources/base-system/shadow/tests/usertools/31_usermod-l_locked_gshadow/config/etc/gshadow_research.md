# Research: sources/base-system/shadow/tests/usertools/31_usermod-l_locked_gshadow/config/etc/gshadow

Source group: `group-007431-e53aefdc87d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/31_usermod-l_locked_gshadow/config/etc/group`
- **Purpose:** Primary group database fixture for a Shadow `usermod` test case; defines baseline GID map and supplementary memberships before/after the tested operation.
- **Important symbols/config:** Standard `name:x:GID:members` entries; key test actors include `foo:x:1000:` and `users:x:100:foo`, plus many system groups (`root`, `adm`, `lp`, `fax`, `floppy`) with explicit member lists.
- **Dependencies:** Must stay consistent with `passwd` (primary GID for each user) and `gshadow` (group names, membership/admin alignment).
- **Integration role:** Input state for tools that read/modify `/etc/group` during `usermod` behavior checks, especially around account/group rename and membership propagation.
- **Risks:** Mismatch with `gshadow` membership or missing corresponding principals can cause false test failures unrelated to `usermod -l`; duplicated or drifting memberships can hide regressions.
- **Study notes:** `foo` is present both as a user and as member of multiple supplementary groups, making it a good probe for rename/lock side effects.

### `sources/base-system/shadow/tests/usertools/31_usermod-l_locked_gshadow/config/etc/gshadow`
- **Purpose:** Secure group database fixture paired with `/etc/group`, used to validate privileged group metadata handling in the same test scenario.
- **Important symbols/config:** Format `group:passwd:admins:members`; most groups use `*` (locked/no direct group password), while `crontab` and `Debian-exim` use `x`; `foo` appears in selected member/admin fields (`tty`, `fax`, `cdrom`, `floppy`, `adm`).
- **Dependencies:** Must match group names from `/etc/group`; member/admin lists should remain semantically aligned with group memberships expected by test logic.
- **Integration role:** Ensures `usermod`-adjacent operations update/retain `gshadow` entries correctly when identity data changes.
- **Risks:** Divergence from `/etc/group` can trigger parser/update inconsistencies; admin/member placement differences may affect expected output assertions.
- **Study notes:** Presence of both admin and member slots populated for `foo` in some groups is useful for detecting partial-update bugs.

### `sources/base-system/shadow/tests/usertools/31_usermod-l_locked_gshadow/config/etc/passwd`
- **Purpose:** Account database fixture defining users, UIDs/GIDs, homes, and shells for the test environment.
- **Important symbols/config:** `foo:x:1000:1000::/home/foo:/bin/false` and `Debian-exim:x:102:102::...:/bin/false`; system/service accounts use low UIDs with non-login shells.
- **Dependencies:** Primary GIDs must exist in `/etc/group`; usernames must have corresponding entries in `/etc/shadow`; group membership effects are reflected via `/etc/group`/`gshadow`.
- **Integration role:** Canonical identity source for `usermod` operations (rename/login change) and consistency checks across authentication files.
- **Risks:** Username/GID drift against other files can make tests fail for fixture corruption rather than tool behavior.
- **Study notes:** `foo` has non-login shell and dedicated UID/GID, which isolates rename/lock behavior from interactive-login concerns.

### `sources/base-system/shadow/tests/usertools/31_usermod-l_locked_gshadow/config/etc/shadow`
- **Purpose:** Password aging/authentication fixture paired with `/etc/passwd`; critical for lock-state semantics in this test.
- **Important symbols/config:** `foo:!:` and `Debian-exim:!:` indicate locked passwords; many system accounts use `*`; `root` has a hash (`$1$...`) and aging fields (`12991:0:99999:7` pattern).
- **Dependencies:** Username set must match `/etc/passwd`; lock markers interact with `usermod` account updates and expected test assertions.
- **Integration role:** Verifies that account rename/change operations preserve or correctly move lock status and aging metadata.
- **Risks:** Losing `!` lock marker during updates is a security regression; stale username mapping after rename can orphan shadow records.
- **Study notes:** This fixture is tuned to detect lock-preservation bugs: target user (`foo`) starts explicitly locked, so post-operation state can be compared directly.

