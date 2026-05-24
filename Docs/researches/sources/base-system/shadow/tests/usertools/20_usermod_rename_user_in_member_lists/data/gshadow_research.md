# Research: sources/base-system/shadow/tests/usertools/20_usermod_rename_user_in_member_lists/data/gshadow

Source group: `group-007389-96b3e82ec68e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/shadow/tests/usertools/20_usermod_rename_user_in_member_lists/data/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/20_usermod_rename_user_in_member_lists/data/group)
- Purpose: Baseline `/etc/group` fixture for a `usermod` rename test focused on supplemental member lists.
- Important symbols/configuration: 4-field `group:passwd:gid:members` format; target user `foo2` appears in member lists (`adm`, `lp`, `fax`, `floppy`, `users`); group `foo:x:1000:` exists with no listed members.
- Dependencies: Must align on group names/GIDs with `gshadow`; `foo2` identity ties to `passwd`/`shadow`.
- Integration role: Provides the plain group membership side of rename propagation (string replacement in comma-delimited member lists).
- Risks: Rename-to-existing-token scenarios can cause duplicate/incorrect list edits; ordering and comma handling bugs are common; mismatch with `gshadow` can hide partial updates.
- Study notes: Check post-state for exact token replacement (`foo2` only), no accidental edits to group names or GIDs.

### [sources/base-system/shadow/tests/usertools/20_usermod_rename_user_in_member_lists/data/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/20_usermod_rename_user_in_member_lists/data/gshadow)
- Purpose: Baseline `/etc/gshadow` fixture to validate rename behavior in shadow-group admins and members.
- Important symbols/configuration: 4-field `group:passwd:admins:members`; `foo2` appears in both admin and member positions (for example `disk` admin-only, `tty` member-only, `fax`/`cdrom` both).
- Dependencies: Mirrors group namespace from `group` file, but member/admin content is intentionally not identical to `group`.
- Integration role: Exercises code paths that update `sg_adm` and `sg_mem`, not just `/etc/group` members.
- Risks: Tooling that only updates `/etc/group` will leave stale `gshadow`; admin-list and member-list updates can diverge.
- Study notes: Verify rename logic touches both admin and member fields and preserves unrelated password markers (`*`, `x`).

### [sources/base-system/shadow/tests/usertools/20_usermod_rename_user_in_member_lists/data/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/20_usermod_rename_user_in_member_lists/data/passwd)
- Purpose: Baseline `/etc/passwd` account database with one non-system test account (`foo2`).
- Important symbols/configuration: `foo2:x:1000:1000::/home/foo:/bin/false`; login name is `foo2`, UID/GID are `1000`, shell disabled.
- Dependencies: Username key must correspond to `shadow`; GID `1000` ties to group entry `foo` in `group`.
- Integration role: Source of truth for the user record being renamed; verifies login-name change without unrelated field drift.
- Risks: Rename implementation might incorrectly modify home/shell/GID; preexisting `foo` group name can confuse naive assumptions about user-private-group naming.
- Study notes: In expected output, only the account name should change unless test explicitly includes other `usermod` flags.

### [sources/base-system/shadow/tests/usertools/20_usermod_rename_user_in_member_lists/data/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/20_usermod_rename_user_in_member_lists/data/shadow)
- Purpose: Baseline `/etc/shadow` secure account database paired with `passwd`.
- Important symbols/configuration: `foo2:!:12977:0:99999:7:::` (locked password), standard aging fields present for all accounts.
- Dependencies: Username key must match `passwd`; aging/hash fields should remain stable across rename.
- Integration role: Confirms the account-key rename is propagated to shadow storage, not just passwd/group metadata.
- Risks: Partial rename leaves orphaned old name; accidental rewrite can alter lock state (`!`) or aging numbers.
- Study notes: Validate strict preservation of fields 2+ for target account, with only field 1 (login name) changed.

