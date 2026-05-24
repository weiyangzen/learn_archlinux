# Research: sources/base-system/shadow/tests/grouptools/gpasswd/65_gpasswd_usage_no_groups/config/etc/gshadow

Source group: `group-005991-aa3a41f00464`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/gpasswd/65_gpasswd_usage_no_groups/config/etc/group`
- **Purpose:** Static `/etc/group` fixture for a `gpasswd` test scenario (`65_gpasswd_usage_no_groups`) where no explicit target group is likely provided.
- **Important symbols/configuration:** Standard `name:x:GID:members` format; all member lists are empty (`...:`). Includes many low-ID system groups plus `crontab` (101) and `Debian-exim` (102).
- **Dependencies:** Must stay consistent with `/etc/gshadow` (same group names) and `/etc/passwd` primary GIDs.
- **Integration role:** Baseline group database used by the test harness to validate `gpasswd` behavior against a realistic but controlled group set.
- **Risks:** Any drift vs `gshadow` or mismatched GIDs can cause test failures unrelated to the target behavior; empty membership everywhere may hide member-list edge cases.
- **Study notes:** Useful fixture for testing argument/usage handling rather than membership mutation logic.

### `sources/base-system/shadow/tests/grouptools/gpasswd/65_gpasswd_usage_no_groups/config/etc/gshadow`
- **Purpose:** Companion secure group database fixture for the same `gpasswd` test.
- **Important symbols/configuration:** `name:passwd:admins:members` format. Most entries use `*` (locked/no group password), while `crontab` and `Debian-exim` use `x`; admin/member fields are empty for all groups.
- **Dependencies:** Must align 1:1 with `/etc/group` group names; behavior may depend on how `gpasswd` interprets `*` vs `x`.
- **Integration role:** Provides the authoritative shadow-group state that `gpasswd` reads/writes during test execution.
- **Risks:** Inconsistent password markers (`*` vs `x`) may be intentional but can confuse maintenance if undocumented; missing group entries relative to `/etc/group` would break expectations.
- **Study notes:** This file is central for testing code paths that touch group passwords/admins, even when no group argument is given.

### `sources/base-system/shadow/tests/grouptools/gpasswd/65_gpasswd_usage_no_groups/config/etc/passwd`
- **Purpose:** Minimal system-style `/etc/passwd` fixture supporting identity/group resolution during the test.
- **Important symbols/configuration:** Mostly service accounts, with `root` and system users; each record uses `name:x:UID:GID:gecos:home:shell`. `Debian-exim` has `/bin/false`.
- **Dependencies:** GIDs should correspond to entries in `/etc/group`; usernames should match `/etc/shadow`.
- **Integration role:** Enables NSS/account lookups that `gpasswd` and related tools may perform while validating inputs and permissions.
- **Risks:** If UID/GID mappings diverge from group/shadow fixtures, failures may appear as auth/account errors instead of intended usage errors.
- **Study notes:** No normal interactive users besides `root`; this keeps tests focused on system-account semantics.

### `sources/base-system/shadow/tests/grouptools/gpasswd/65_gpasswd_usage_no_groups/config/etc/shadow`
- **Purpose:** Password-aging/authentication fixture paired with `/etc/passwd`.
- **Important symbols/configuration:** `root` has a hashed password (`$1$...`, MD5-style prefix), most others are `*` (locked), `Debian-exim` is `!` (disabled). Common aging fields: `12977/12991:0:99999:7`.
- **Dependencies:** Must contain same usernames as `/etc/passwd`; lock markers influence account usability during tool execution.
- **Integration role:** Supplies credential/aging state for auth-sensitive checks in the test environment.
- **Risks:** Real-looking root hash in test data can be flagged by security scanners; legacy hash prefix may imply old-format assumptions.
- **Study notes:** Account lock-state diversity (`*`, `!`, hashed) is useful for robustness, even if this specific case targets `gpasswd` usage handling.

