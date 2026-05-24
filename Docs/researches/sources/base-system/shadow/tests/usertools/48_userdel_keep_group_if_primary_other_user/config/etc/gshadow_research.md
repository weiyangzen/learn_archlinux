# Research: sources/base-system/shadow/tests/usertools/48_userdel_keep_group_if_primary_other_user/config/etc/gshadow

Source group: `group-007499-c1a3d660bc3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/48_userdel_keep_group_if_primary_other_user/config/etc/group`
- **Purpose**: Group database fixture for a `userdel` regression test focused on whether a group is preserved when still used as another user’s primary group.
- **Important symbols/configuration**:
  - `foo:x:1000:` defines group `foo` with GID `1000`.
  - `users:x:100:foo` lists `foo` as a supplemental member of `users`.
  - Standard system groups are present to resemble a realistic `/etc/group`.
- **Dependencies**:
  - Must align with `/etc/passwd` primary GIDs (`foo` and `foo2` both use GID `1000` there).
  - Paired with `/etc/gshadow` for secure group metadata.
- **Integration role**: Core input state that lets the test assert `userdel` behavior around group deletion/retention rules.
- **Risks/edge cases**:
  - If tooling assumes strict group<->gshadow member parity, `users` membership differences may be sensitive.
  - Incorrect fixture parsing could mis-handle primary-group vs supplemental membership semantics.
- **Study notes**:
  - Key invariant: GID `1000` is shared as a primary group by more than one account, so deleting one account should not remove group `foo`.

### `sources/base-system/shadow/tests/usertools/48_userdel_keep_group_if_primary_other_user/config/etc/gshadow`
- **Purpose**: Secure group database companion fixture for the same `userdel` scenario.
- **Important symbols/configuration**:
  - `foo:*::` exists, matching group `foo` in `/etc/group`.
  - Most entries use `*` (locked/no usable group password), some use `x` (`crontab`, `Debian-exim`), matching distro-style fixtures.
- **Dependencies**:
  - Must stay structurally consistent with `/etc/group` group names.
- **Integration role**: Ensures `userdel` updates both group files consistently when handling account/group cleanup.
- **Risks/edge cases**:
  - Divergence between `/etc/group` and `/etc/gshadow` can expose synchronization bugs in account-management tools.
- **Study notes**:
  - Test likely validates that preserving group `foo` also preserves corresponding `gshadow` entry.

### `sources/base-system/shadow/tests/usertools/48_userdel_keep_group_if_primary_other_user/config/etc/passwd`
- **Purpose**: User account fixture defining the primary-group relationships that drive the test.
- **Important symbols/configuration**:
  - `foo:x:1000:1000:::/bin/false`
  - `foo2:x:1001:1000:::/bin/false`
  - Both users share primary GID `1000` (group `foo`), while only one (`foo`) likely is deletion target implied by test name.
- **Dependencies**:
  - GID `1000` must exist in `/etc/group`.
  - Entries should have corresponding `/etc/shadow` rows.
- **Integration role**: Provides the decisive condition for “keep group if still primary for other user.”
- **Risks/edge cases**:
  - If test harness deletes `foo` and then incorrectly drops group `foo`, `foo2` would retain a dangling primary GID.
- **Study notes**:
  - This file carries the main behavioral trigger; group member lists alone are not sufficient to model primary-group usage.

### `sources/base-system/shadow/tests/usertools/48_userdel_keep_group_if_primary_other_user/config/etc/shadow`
- **Purpose**: Password-aging/auth fixture corresponding to `/etc/passwd` users for realistic account DB operations.
- **Important symbols/configuration**:
  - `foo:!:` and `foo2:!:` indicate locked password accounts.
  - System-style aging fields are populated (`lastchg`, `min`, `max`, `warn`).
- **Dependencies**:
  - Must include rows for each `/etc/passwd` user, especially `foo` and `foo2`.
- **Integration role**: Lets `userdel` exercise full account removal path (passwd + shadow + group files) under test conditions.
- **Risks/edge cases**:
  - Missing or mismatched shadow entries can cause failures unrelated to the primary-group logic under test.
- **Study notes**:
  - Not the source of group-retention logic itself, but required for end-to-end correctness of user deletion behavior.

