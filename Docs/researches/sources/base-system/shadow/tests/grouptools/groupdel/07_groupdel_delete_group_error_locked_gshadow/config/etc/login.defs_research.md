# Research: sources/base-system/shadow/tests/grouptools/groupdel/07_groupdel_delete_group_error_locked_gshadow/config/etc/login.defs

Source group: `group-006142-495ba6f99e31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/groupdel/07_groupdel_delete_group_error_locked_gshadow/config/etc/group`
- **Purpose**: Primary group database fixture for a `groupdel` failure-path test (`locked gshadow` scenario).
- **Important symbols/config**:
  - Standard system groups plus `foo:x:1000:`.
  - `foo` has no members listed.
- **Dependencies**:
  - Must stay consistent with `gshadow` entries (same group names).
  - `groupdel` also cross-checks `passwd` for users with primary GID `1000`.
- **Integration role**: Supplies deletable target group (`foo`) so failure, if any, should come from lock handling rather than “group in use.”
- **Risks**:
  - If a user with GID `1000` is added in `passwd`, test semantics change.
  - Any mismatch with `gshadow` can shift failure cause away from lock behavior.
- **Study notes**: Confirm post-test that `foo` remains unchanged when deletion fails.

### `sources/base-system/shadow/tests/grouptools/groupdel/07_groupdel_delete_group_error_locked_gshadow/config/etc/gshadow`
- **Purpose**: Secure group database fixture paired with `/etc/group`.
- **Important symbols/config**:
  - Most entries use `*` in password field.
  - `crontab` and `Debian-exim` use `x` (non-uniform markers, useful for parser/update coverage).
  - `foo:*::` exists, matching `/etc/group`.
- **Dependencies**:
  - Must be name-aligned with `/etc/group`.
  - This scenario’s behavior depends on gshadow file locking in test harness/runtime.
- **Integration role**: Core file for this case; test name indicates `groupdel` should hit a gshadow lock error path.
- **Risks**:
  - Missing `foo` here would produce different error class.
  - Format drift (field count/order) could cause parse failures unrelated to lock logic.
- **Study notes**: Verify lock-failure handling preserves file content and returns expected error status/message.

### `sources/base-system/shadow/tests/grouptools/groupdel/07_groupdel_delete_group_error_locked_gshadow/config/etc/login.defs`
- **Purpose**: Baseline shadow-utils configuration for deterministic tool behavior in test environment.
- **Important symbols/config**:
  - `GID_MIN 100`, `GID_MAX 60000`.
  - `USERGROUPS_ENAB yes`.
  - Standard Debian-like defaults for logging, PATH, password aging.
- **Dependencies**:
  - Parsed by shadow tools at runtime; may influence some defaults though not central to deletion-lock failure.
- **Integration role**: Stabilizes environment so `groupdel` behavior is not affected by host machine config.
- **Risks**:
  - Non-minimal file includes many legacy/obsoleted keys/comments; less risk functionally, more maintenance noise.
- **Study notes**: For this case, treat as environment scaffold, not primary assertion surface.

### `sources/base-system/shadow/tests/grouptools/groupdel/07_groupdel_delete_group_error_locked_gshadow/config/etc/passwd`
- **Purpose**: User account fixture used for group ownership/in-use checks.
- **Important symbols/config**:
  - No user with primary GID `1000`.
  - Contains typical system users and `Debian-exim`.
- **Dependencies**:
  - Must align with `/etc/shadow` usernames.
  - Interacts with `/etc/group` checks during group deletion.
- **Integration role**: Ensures `foo` is not blocked by primary-group usage, isolating lock-related failure.
- **Risks**:
  - Adding/changing users to GID `1000` would invalidate intended test precondition.
- **Study notes**: Confirm fixture remains free of `*:1000:` user mappings.

### `sources/base-system/shadow/tests/grouptools/groupdel/07_groupdel_delete_group_error_locked_gshadow/config/etc/shadow`
- **Purpose**: Password aging/auth fixture corresponding to `/etc/passwd`.
- **Important symbols/config**:
  - Standard locked/disabled markers (`*`, `!`) for system accounts.
  - Includes a concrete hash for `root` (test data).
- **Dependencies**:
  - Username set should match `/etc/passwd`.
  - Mostly orthogonal to `groupdel` lock scenario but required for realistic account DB completeness.
- **Integration role**: Completes NSS-like account state for isolated test root.
- **Risks**:
  - Any passwd/shadow user mismatch can trigger unrelated account-tool errors in broader test setup.
- **Study notes**: Not a primary assertion target for this case; consistency checks are sufficient.

