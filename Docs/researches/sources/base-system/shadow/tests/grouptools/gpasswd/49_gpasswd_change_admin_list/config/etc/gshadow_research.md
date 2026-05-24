# Research: sources/base-system/shadow/tests/grouptools/gpasswd/49_gpasswd_change_admin_list/config/etc/gshadow

Source group: `group-005931-1bec8feefec3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for a `gpasswd` test case that targets admin-list changes.
- **Important symbols/config:** Group entry format is `name:passwd:GID:members`. Key line is `users:x:100:foo`, which sets `foo` as a regular member of `users`. `foo:x:1000:` defines a private group for user `foo`.
- **Dependencies:** Must stay consistent with `/etc/passwd` (user names/GIDs) and `/etc/gshadow` (same group names, admin/member metadata).
- **Integration role:** Provides the non-secret group database that `gpasswd` mutates in coordination with `gshadow`.
- **Risks:** If group names/order diverge from `gshadow`, test behavior becomes invalid or parser-dependent. Reusing distro-like IDs in a synthetic fixture can hide collisions if tests assume uniqueness beyond this file.
- **Study notes:** In this case, visible membership (`foo` in `users`) is separate from admin authority (tracked in `gshadow`).

### `config/etc/gshadow`
- **Purpose:** Shadow-group fixture used by `gpasswd` for secure group password/admin/member control.
- **Important symbols/config:** Format is `group:passwd:admins:members`. Critical line: `users:*:foo,bin:` meaning admins are `foo` and `bin`, with no explicit member list here. Most groups use `*` (locked/no usable group password); a few use `x` placeholders.
- **Dependencies:** Admin names (`foo`, `bin`) must exist in `/etc/passwd`. Group names must mirror `/etc/group`.
- **Integration role:** Primary source for admin-list operations in `gpasswd`; this file is the direct target for “change admin list” semantics.
- **Risks:** `bin` is a system account, so tests validate behavior with mixed system+regular admins; if account presence changes, expected results may shift. Empty member field can expose edge-case handling differences.
- **Study notes:** The split between `group` member field and `gshadow` member/admin fields is central to understanding `gpasswd` updates.

### `config/etc/passwd`
- **Purpose:** User account fixture backing name resolution for group/admin entries.
- **Important symbols/config:** Format `user:passwd:UID:GID:gecos:home:shell`. Relevant users: `foo` (UID/GID 1000, shell `/bin/false`), `bin` (UID/GID 2), and standard system identities.
- **Dependencies:** Referenced by `/etc/group` members and `/etc/gshadow` admins. `foo`’s primary GID links to group `foo` in `/etc/group`.
- **Integration role:** Supplies authoritative account existence for `gpasswd` validation of admin/member names.
- **Risks:** Missing referenced users would make admin/member updates fail or produce different errors. Non-login shells don’t matter for parsing but can mislead if test readers assume interactive accounts.
- **Study notes:** This fixture intentionally mixes service/system users with one test user (`foo`) to exercise real-world naming conditions.

### `config/etc/shadow`
- **Purpose:** Password-aging/auth fixture for completeness of a chroot-like account database used in tests.
- **Important symbols/config:** Format `user:hash:lastchg:min:max:warn:inactive:expire:reserved`. Many accounts are locked (`*` or `!`), including `foo:!`.
- **Dependencies:** Usernames must match `/etc/passwd`.
- **Integration role:** Likely not directly mutated by `gpasswd` admin-list logic, but required by tooling/utilities expecting a coherent `/etc` account set.
- **Risks:** Inconsistent passwd/shadow user sets can cause account-management tools to abort early, masking the intended group-admin test path.
- **Study notes:** Presence of realistic aging fields suggests fixtures are designed to emulate a full system state, not minimal mock records.

