# Research: sources/base-system/shadow/tests/grouptools/groupmod/13_groupmod_change_gid_error_used_GID/config/etc/login.defs

Source group: `group-006210-be50ae5d7773`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/groupmod/13_groupmod_change_gid_error_used_GID/config/etc/group`
- **Purpose**: Primary fixture for `groupmod` behavior when changing a group to a GID that should be rejected as already in use.
- **Important symbols/config**:
  - Format: `group_name:x:GID:members`.
  - Test-specific groups: `foo:x:1000:` and `bar:x:1001:`.
  - Existing conflicting target candidate: `Debian-exim:x:102:` (and many standard system groups).
- **Dependencies**:
  - Must stay name-aligned with `etc/gshadow`.
  - GID relationships are validated against `etc/passwd` primary GIDs.
- **Integration role**: Core input DB that `groupmod` edits/checks; expected to trigger collision path.
- **Risks**:
  - If a “used” GID is not actually represented consistently across fixtures, test intent can become ambiguous.
  - Editing only this file (without `gshadow`) can create unrealistic state.
- **Study notes**: Focus on uniqueness checks for `-g` and whether logic rejects by existing group entry, user primary-group usage, or both.

### `sources/base-system/shadow/tests/grouptools/groupmod/13_groupmod_change_gid_error_used_GID/config/etc/gshadow`
- **Purpose**: Shadow-group companion fixture to ensure group metadata consistency during `groupmod`.
- **Important symbols/config**:
  - Format: `group:password:admins:members`.
  - `foo:*::` and `bar:*::` mirror test groups.
  - `crontab:x::` and `Debian-exim:x::` are notable non-`*` password markers.
- **Dependencies**:
  - One-to-one group name mapping with `etc/group`.
- **Integration role**: Validates that group changes are coordinated across both group databases.
- **Risks**:
  - Name drift versus `etc/group` can cause failures unrelated to GID-collision logic.
- **Study notes**: In this scenario, GID is not stored here, but mutation tooling may still require synchronized updates.

### `sources/base-system/shadow/tests/grouptools/groupmod/13_groupmod_change_gid_error_used_GID/config/etc/login.defs`
- **Purpose**: Baseline shadow-tool configuration fixture for deterministic behavior in tests.
- **Important symbols/config**:
  - `GID_MIN 100`, `GID_MAX 60000`.
  - `UID_MIN 1000`, `UID_MAX 60000`.
  - `USERGROUPS_ENAB yes`, plus standard auth/login defaults.
- **Dependencies**:
  - Read by shadow utilities for policy defaults; may affect validation paths.
- **Integration role**: Provides environment policy around ID ranges and account tooling behavior.
- **Risks**:
  - Large file can hide which settings are actually relevant to this case; many entries are PAM-obsoleted comments.
- **Study notes**: For explicit `groupmod -g` to an already-used GID, range config is likely secondary unless target is out of bounds.

### `sources/base-system/shadow/tests/grouptools/groupmod/13_groupmod_change_gid_error_used_GID/config/etc/passwd`
- **Purpose**: User account fixture used to model “GID in use” through primary group assignments.
- **Important symbols/config**:
  - Format: `user:x:UID:GID:...`.
  - `Debian-exim:x:102:102:...` ties a real user primary GID to `102`.
  - Typical system users map to corresponding low-numbered groups.
- **Dependencies**:
  - GID values should reference groups in `etc/group`.
  - User names align with `etc/shadow`.
- **Integration role**: Enables `groupmod` checks that consider active user/group ownership relationships.
- **Risks**:
  - If collision GID exists in `group` but not in `passwd` (or vice versa), test may validate only part of “used” semantics.
- **Study notes**: `102` is the clearest “in-use” marker because it is both a group ID and a primary user GID.

### `sources/base-system/shadow/tests/grouptools/groupmod/13_groupmod_change_gid_error_used_GID/config/etc/shadow`
- **Purpose**: Password-aging/auth companion for `passwd` users; mostly supports fixture completeness.
- **Important symbols/config**:
  - Format: `user:password_hash_or_lock:lastchg:min:max:warn:...`.
  - `root` has a hash; most system accounts are locked (`*`), `Debian-exim` uses `!`.
- **Dependencies**:
  - Username parity with `etc/passwd`.
- **Integration role**: Not central to GID collision itself, but required for coherent account database state in integration-style tests.
- **Risks**:
  - Username mismatch with `passwd` would cause unrelated account-DB errors.
- **Study notes**: Treat as environmental scaffolding; prioritize `group`/`passwd` when tracing this test’s core failure condition.

