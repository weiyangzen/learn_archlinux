# Research: sources/base-system/shadow/tests/usertools/49_userdel_delete_users_group/config/etc/gshadow

Source group: `group-007503-bb0dedd589d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/49_userdel_delete_users_group/config/etc/group`
- **Purpose**: Group database fixture for a `userdel` test focused on deleting a user and handling that user’s groups/memberships.
- **Important symbols/config**:
  - `users:x:100:foo` gives `foo` a supplementary membership in shared group `users`.
  - `foo:x:1000:` and `foo2:x:1001:` create per-user groups (typical user-private-group layout).
  - System groups are mostly Debian-like baseline entries, providing realistic background noise.
- **Dependencies**:
  - Must stay consistent with `passwd` GIDs (`foo` -> GID 1000, `foo2` -> GID 1001).
  - Paired with `gshadow` entries of same group names.
- **Integration role**: Primary input for checking whether `userdel` removes the user from supplementary groups and whether a same-name primary group is deleted or retained per policy/options.
- **Risks**:
  - Numeric IDs are hardcoded; accidental edits can invalidate cross-file consistency.
  - Large baseline list can hide fixture-specific intent (`foo`, `foo2`, `users`).
- **Study notes**: Track expected post-delete state for `users` membership and existence of group `foo`.

### FILE: `sources/base-system/shadow/tests/usertools/49_userdel_delete_users_group/config/etc/gshadow`
- **Purpose**: Secure group database companion fixture for the same `userdel` scenario.
- **Important symbols/config**:
  - Entries for `foo` and `foo2` exist and mirror `group`.
  - Most lines use `*` as locked password; `crontab`/`Debian-exim` use `x`.
- **Dependencies**:
  - One-to-one name alignment with `group` is required.
  - Parsed by shadow tools when mutating group membership/deletion.
- **Integration role**: Ensures group-side metadata updates are validated in both `group` and `gshadow`, not just one file.
- **Risks**:
  - Divergence from `group` (missing/extra entries) can cause failures unrelated to userdel core logic.
- **Study notes**: Verify whether test expects deletion or rewriting of `foo`/member lists in `gshadow` after user removal.

### FILE: `sources/base-system/shadow/tests/usertools/49_userdel_delete_users_group/config/etc/passwd`
- **Purpose**: User account fixture defining target users and their primary groups.
- **Important symbols/config**:
  - Targets: `foo:x:1000:1000:::/bin/false`, `foo2:x:1001:1001:::/bin/false`.
  - `foo` and `foo2` each point to matching private primary groups.
  - `/bin/false` shells indicate non-login/service-style test users.
- **Dependencies**:
  - Must match `shadow` entries for same usernames.
  - GID links must resolve in `group`.
- **Integration role**: Source of account existence and primary-group mapping used by `userdel` logic.
- **Risks**:
  - Empty GECOS/home fields for test users may interact with code paths that assume populated fields.
- **Study notes**: Compare behavior between deleting `foo` (has supplementary membership) and `foo2` (appears isolated).

### FILE: `sources/base-system/shadow/tests/usertools/49_userdel_delete_users_group/config/etc/shadow`
- **Purpose**: Secure password-aging fixture for all users in this test environment.
- **Important symbols/config**:
  - `foo` and `foo2` are locked (`!`) and have standard aging fields.
  - System users mostly `*`; `root` has a real hash value.
- **Dependencies**:
  - Username set must match `passwd`.
  - Shadow tools update/remove entries here during `userdel`.
- **Integration role**: Confirms that deleting a user removes the corresponding secure account record in addition to `passwd` changes.
- **Risks**:
  - Inconsistent user lists between `passwd`/`shadow` can produce misleading failures.
- **Study notes**: Validate that `foo`/`foo2` entries are removed from `shadow` in expected deletion path, alongside group-side effects.

