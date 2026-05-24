# Research: sources/base-system/shadow/tests/usertools/50_userdel_delete_users_group_no_gshadow_group/data/shadow

Source group: `group-007509-5d1e557b31b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/50_userdel_delete_users_group_no_gshadow_group/data/group`

- **Purpose**: Fixture `group` database for a `userdel` test case where a user-private group exists (`foo2`) and (per test name) no `gshadow` companion file is used.
- **Important symbols/config**:
  - `foo2:x:1001:` is the key record (group name matches test user, GID 1001, no explicit members list).
  - System/default groups (`root`, `daemon`, `users`, `nogroup`, etc.) provide realistic baseline noise.
- **Dependencies**:
  - Must align with `passwd` GID mappings (notably `foo2` user with primary GID `1001`).
  - Consumed by shadow-utils test tooling reading NSS-style flat files.
- **Integration role**:
  - Enables validation of group cleanup behavior during `userdel` when `gshadow` is absent.
- **Risks**:
  - Fixture assumes deterministic group semantics from flat files; environment/NSS differences could mask issues.
  - No supplementary members in `foo2` means this only covers the simple group-owned-by-user case.
- **Study notes**:
  - Focus on expected post-delete state of `foo2` group entry vs retained system groups.

### FILE: `sources/base-system/shadow/tests/usertools/50_userdel_delete_users_group_no_gshadow_group/data/passwd`

- **Purpose**: Fixture `passwd` database defining accounts present before deletion.
- **Important symbols/config**:
  - `foo2:x:1001:1001:::/bin/false` is the target user (UID/GID 1001, locked-down shell, empty GECOS/home fields).
  - Standard service/system users establish realistic baseline.
- **Dependencies**:
  - `foo2` primary GID `1001` must match `group` entry `foo2:x:1001:`.
  - Corresponding auth record exists in `shadow` (`foo2`).
- **Integration role**:
  - Provides account identity for `userdel` operation and links user-to-group mapping under test.
- **Risks**:
  - Sparse fields (`:::`) may hide behaviors tied to home directory handling in other scenarios.
  - No additional non-primary group memberships for `foo2`; does not exercise multi-group cleanup.
- **Study notes**:
  - Verify whether test asserts only account removal or also indirect effects from missing home/shell constraints.

### FILE: `sources/base-system/shadow/tests/usertools/50_userdel_delete_users_group_no_gshadow_group/data/shadow`

- **Purpose**: Fixture `shadow` database for password/lock state during deletion test.
- **Important symbols/config**:
  - `foo2:!:12977:0:99999:7:::` indicates locked password (`!`) for target user.
  - Most service users use `*`; root has a hashed password string.
- **Dependencies**:
  - Entry names must correspond to `passwd` users (including `foo2`).
  - Used alongside `passwd`/`group`; notably **without** `gshadow` (per case name).
- **Integration role**:
  - Ensures `userdel` path handles shadow entry cleanup while operating in a no-`gshadow` setup.
- **Risks**:
  - Password aging fields are static fixture values; they do not test aging-edge logic.
  - Mixed lock/hash styles (`!`, `*`, hash) may be incidental noise unless explicitly asserted.
- **Study notes**:
  - Key check is removal/consistency for `foo2` across account DBs when `gshadow` is missing.

