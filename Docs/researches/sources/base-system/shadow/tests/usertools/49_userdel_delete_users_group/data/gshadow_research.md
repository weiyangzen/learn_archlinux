# Research: sources/base-system/shadow/tests/usertools/49_userdel_delete_users_group/data/gshadow

Source group: `group-007505-2f57f05959eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/49_userdel_delete_users_group/data/group`

- **Purpose**: Fixture for `/etc/group` used by `userdel` test `49_userdel_delete_users_group`; defines group namespace before deletion.
- **Important symbols/config**:
  - `foo2:x:1001:` is the key test group (same numeric ID as test user).
  - `users:x:100:` and `nogroup:x:65534:` provide common baseline groups.
  - Mostly empty member lists (`...:` at end), so membership is driven by primary GID in `passwd`, not supplemental members.
- **Dependencies**: Must stay aligned with `passwd` primary GIDs and with matching entries in `gshadow`.
- **Integration role**: Lets test verify whether deleting user `foo2` should also remove private group `foo2` (or keep it, depending on test expectations).
- **Risks**:
  - Any UID/GID drift across fixtures can cause false failures unrelated to `userdel`.
  - Debian-flavored baseline may hide distro-specific assumptions in test logic.
- **Study notes**: Focus on `foo2` and `1001` linkage; most other entries are noise to simulate realistic system state.

## `sources/base-system/shadow/tests/usertools/49_userdel_delete_users_group/data/gshadow`

- **Purpose**: Companion `/etc/gshadow` fixture for secure group metadata in the same test.
- **Important symbols/config**:
  - `foo2:*::` mirrors group `foo2`.
  - Most groups use `*` (no valid group password); `crontab:x::` and `Debian-exim:x::` are notable exceptions.
- **Dependencies**: One-to-one name mapping with `group`; parser depends on 4-field colon format.
- **Integration role**: Ensures `userdel` group-deletion behavior updates both `group` and `gshadow`, not just one file.
- **Risks**:
  - Desynchronization with `group` can produce integrity-check failures that mask actual `userdel` behavior.
  - Password marker differences (`*` vs `x`) may affect code paths if test checks strict content.
- **Study notes**: Verify post-action presence/absence of `foo2` in both `group` and `gshadow`.

## `sources/base-system/shadow/tests/usertools/49_userdel_delete_users_group/data/passwd`

- **Purpose**: `/etc/passwd` fixture defining users, UIDs, primary GIDs, homes, and shells for test setup.
- **Important symbols/config**:
  - `foo2:x:1001:1001:::/bin/false` is the target account; primary GID points to group `foo2`.
  - `nobody:x:65534:65534:...` aligns with `nogroup`.
  - Service/system users populate realistic background state.
- **Dependencies**: Primary GIDs must exist in `group`; usernames must have matching `shadow` entries.
- **Integration role**: Drives `userdel` target selection and determines whether associated group is considered a user-private group.
- **Risks**:
  - Empty GECOS/home for `foo2` may hit edge paths in tooling that assume non-empty fields.
  - If `foo2` entry changes (UID/GID/name), test intent shifts.
- **Study notes**: Track only `foo2` identity tuple `(name=foo2, uid=1001, gid=1001)` plus cross-file consistency.

## `sources/base-system/shadow/tests/usertools/49_userdel_delete_users_group/data/shadow`

- **Purpose**: `/etc/shadow` fixture with password aging/lock state for users in `passwd`.
- **Important symbols/config**:
  - `foo2:!:...` and `Debian-exim:!:...` are locked accounts.
  - Most system users have `*` (non-login/disabled password), root has a hash.
  - Aging fields are populated (`lastchg:min:max:warn` pattern).
- **Dependencies**: Must contain same usernames as `passwd`; field count and ordering are parser-sensitive.
- **Integration role**: Keeps account database complete so `userdel` operates in a realistic, internally consistent user store.
- **Risks**:
  - Real-looking root hash in test data can be mistaken for production-like credential material.
  - Missing or extra user lines relative to `passwd` can trigger failures unrelated to group deletion.
- **Study notes**: For this test, `foo2` lock state is secondary; key value is that `foo2` exists and can be deleted cleanly across account files.

