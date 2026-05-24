# Research: sources/base-system/shadow/tests/grouptools/groupmod/29_groupmod_-g_same_gid_new_name/data/gshadow

Source group: `group-006270-6ec667d00db8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/29_groupmod_-g_same_gid_new_name/data/group`

- **Purpose**: Test fixture for `/etc/group` used by a `groupmod` test case (`-g same gid` with a new group name). It provides a realistic baseline plus one target custom group.
- **Important symbols/configuration**:
  - Standard system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`, etc.) with fixed GIDs.
  - Target-like custom entry: `bar:x:1000:`.
  - Group format is canonical: `name:passwd:GID:members`.
- **Dependencies**:
  - Must align with paired `gshadow` fixture (same group names present, including `bar`).
  - Consumed by test harness/scripts that simulate group database operations for `groupmod`.
- **Integration role**:
  - Acts as input state before running the `groupmod` command.
  - Lets the test verify behavior when requested GID is unchanged while group name changes.
- **Risks**:
  - If `group`/`gshadow` drift (missing or mismatched group names), test may fail for fixture consistency rather than `groupmod` logic.
  - Reordering or changing well-known system groups could affect assumptions in shared test utilities.
- **Study notes**:
  - Focus on `bar` (GID `1000`) as the likely mutation target.
  - Verify post-test expectations: renamed group should retain GID and preserve database integrity.

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/29_groupmod_-g_same_gid_new_name/data/gshadow`

- **Purpose**: Companion fixture for `/etc/gshadow` corresponding to the same `groupmod` scenario.
- **Important symbols/configuration**:
  - Entries mirror `group` names, including `bar:*::`.
  - Mostly locked passwords (`*`), with a few `x` placeholders (`crontab`, `Debian-exim`), matching typical shadow-group conventions.
  - Format: `name:passwd:admins:members`.
- **Dependencies**:
  - Must stay synchronized with `data/group` for every group name.
  - Used by shadow-utils test paths that validate secure-group metadata updates during rename operations.
- **Integration role**:
  - Ensures `groupmod` rename updates both `group` and `gshadow` datasets consistently.
  - Supports checks that non-target entries remain unchanged.
- **Risks**:
  - Any missing `bar` or name mismatch can invalidate rename-path assertions.
  - Password-field convention changes (`*` vs `x`) may create noise in tests not targeting auth semantics.
- **Study notes**:
  - For this case, key invariant is name synchronization with unchanged effective group identity (GID comes from `group` file).
  - Compare before/after snapshots of both files to isolate true rename behavior from fixture-format differences.

