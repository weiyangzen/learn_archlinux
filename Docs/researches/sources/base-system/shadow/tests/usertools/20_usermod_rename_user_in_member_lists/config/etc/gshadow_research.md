# Research: sources/base-system/shadow/tests/usertools/20_usermod_rename_user_in_member_lists/config/etc/gshadow

Source group: `group-007387-e4aa2f1181da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/20_usermod_rename_user_in_member_lists/config/etc/group`

- **Purpose**: Fixture for validating `usermod` rename behavior in `/etc/group` member lists (likely renaming `foo` and ensuring all supplementary group memberships are rewritten).
- **Important symbols/config**:
  - Standard `group` format: `name:x:GID:member1,member2`.
  - Target user appears in many member lists: `adm`, `lp`, `fax`, `floppy`, `users`.
  - User-private group exists: `foo:x:1000:`.
- **Dependencies**:
  - Must stay consistent with `passwd` (`foo` user), and partially with `gshadow` for group metadata.
  - Consumed by shadow-utils test harness using file-backed account DB under `config/etc`.
- **Integration role**:
  - Primary assertion surface for “rename in member lists” on classic group memberships.
  - Works with companion files to test full account DB rewrite, not just one file.
- **Risks/edge cases**:
  - Multiple-member groups (`lp:foo,root`) test token replacement without disturbing other members/order.
  - If rename logic does naive substring matching, unrelated names could be corrupted (this fixture helps catch that).
- **Study notes**:
  - `foo` is both a user and a group name (common Linux pattern), useful for disambiguation checks.

## FILE: `sources/base-system/shadow/tests/usertools/20_usermod_rename_user_in_member_lists/config/etc/gshadow`

- **Purpose**: Companion fixture to verify rename propagation in `/etc/gshadow` member/admin fields.
- **Important symbols/config**:
  - `gshadow` format: `group:passwd:admins:members`.
  - `foo` appears in both admin/member positions in some entries (e.g., `fax:*:foo:foo`, `cdrom:*:foo:foo`) and as member in others.
- **Dependencies**:
  - Semantically linked to `/etc/group`; both should remain coherent after rename.
  - Processed by shadow tools that update secure group metadata.
- **Integration role**:
  - Ensures rename logic handles both group membership and group administration fields, not just `/etc/group`.
- **Risks/edge cases**:
  - Field-position-specific updates are required; missing one field creates silent privilege drift.
  - Fixture contains intentional asymmetries vs `/etc/group` (e.g., `tty`, `users`), useful to catch simplistic “mirror” assumptions.
- **Study notes**:
  - Presence of `x` entries (`crontab`, `Debian-exim`) and `*` lock values exercises parser tolerance for mixed conventions.

## FILE: `sources/base-system/shadow/tests/usertools/20_usermod_rename_user_in_member_lists/config/etc/passwd`

- **Purpose**: Base user database including the rename target account `foo`.
- **Important symbols/config**:
  - `foo:x:1000:1000::/home/foo:/bin/false`.
  - Confirms UID/GID identity for user-private-group model.
  - Mix of system users and service accounts provides realistic baseline.
- **Dependencies**:
  - Must align with `shadow` for password-aging/auth entry presence.
  - Interacts with `group`/`gshadow` via username and primary GID references.
- **Integration role**:
  - Source of truth for login name being renamed; other files are rewritten relative to this identity.
- **Risks/edge cases**:
  - Rename must preserve UID/GID/home/shell fields while changing only login name.
  - Tools that couple name and home path might accidentally mutate unrelated fields; fixture allows detection.
- **Study notes**:
  - `foo` has `/bin/false`, indicating account is non-login; test is about metadata consistency, not interactive login.

## FILE: `sources/base-system/shadow/tests/usertools/20_usermod_rename_user_in_member_lists/config/etc/shadow`

- **Purpose**: Authentication/aging companion for `passwd`, including the `foo` shadow entry.
- **Important symbols/config**:
  - `foo:!:12977:0:99999:7:::` (locked password marker `!`).
  - Standard aging fields present across accounts.
- **Dependencies**:
  - Must remain name-synchronized with `passwd` after rename.
  - Parsed by shadow-utils account update flow.
- **Integration role**:
  - Validates that rename updates secure auth DB entry names in addition to group membership files.
- **Risks/edge cases**:
  - Missing rename in `shadow` would orphan password metadata under old username.
  - Locked/service accounts (`*`, `!`) ensure parser/update logic is not limited to active-password users.
- **Study notes**:
  - This file is mostly control data here; key check is identity key rewrite, not password policy transformation.

