# Research: sources/base-system/shadow/tests/grouptools/groupmod/29_groupmod_-g_same_gid_new_name/config/etc/login.defs

Source group: `group-006268-01dedcc6cd66`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/groupmod/29_groupmod_-g_same_gid_new_name/config/etc/group`
- **Purpose**: Seed `/etc/group` fixture for a `groupmod` test case focused on `-g` with “same GID” plus a new name.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, etc.) plus `foo:x:1000:`.
  - `foo` is the key test target: existing group name with explicit GID `1000`.
- **Dependencies**:
  - Must stay consistent with matching group name in `gshadow` (`foo:*::`).
  - GID landscape should not conflict with test assumptions in `passwd` primary GIDs.
- **Integration role**: Primary authoritative group database input that `groupmod` mutates during test execution.
- **Risks**:
  - If `foo` missing/mismatched, test intent collapses.
  - Extra unintended group name/GID collisions can alter error/success path.
- **Study notes**: Focus on how test harness expects `foo` rename behavior while keeping/changing GID semantics.

### `sources/base-system/shadow/tests/grouptools/groupmod/29_groupmod_-g_same_gid_new_name/config/etc/gshadow`
- **Purpose**: Shadow-group companion fixture to keep secure group metadata aligned with `/etc/group`.
- **Important symbols/config**:
  - Parallel entries for system groups and `foo`.
  - Mostly locked group passwords (`*`), with some `x` entries (`crontab`, `Debian-exim`).
- **Dependencies**:
  - Name parity with `/etc/group` is critical (`foo` must exist in both).
- **Integration role**: `groupmod`/shadow tools often update both files atomically; test validates consistency-sensitive operations.
- **Risks**:
  - Divergence from `/etc/group` can cause tool rejection or different code paths.
- **Study notes**: Watch for rename propagation rules in both files.

### `sources/base-system/shadow/tests/grouptools/groupmod/29_groupmod_-g_same_gid_new_name/config/etc/login.defs`
- **Purpose**: Global shadow-suite config fixture used by account/group tools in test environment.
- **Important symbols/config**:
  - `GID_MIN 100`, `GID_MAX 60000` (allocation bounds).
  - `UID_MIN 1000`, `UID_MAX 60000`.
  - Misc auth/logging defaults (`FAILLOG_ENAB`, `SYSLOG_SU_ENAB`, password aging).
- **Dependencies**:
  - Read by shadow utilities; behavior can vary if options are parsed/consulted.
- **Integration role**: Provides deterministic policy backdrop for tool execution, even if this specific `groupmod -g` path may not need most fields.
- **Risks**:
  - Fixture contains many distro-era defaults; unrelated option parsing changes can make tests brittle.
- **Study notes**: For this case, prioritize whether explicit `-g` bypasses allocation-range logic.

### `sources/base-system/shadow/tests/grouptools/groupmod/29_groupmod_-g_same_gid_new_name/config/etc/passwd`
- **Purpose**: User account fixture for UID/GID context during group operations.
- **Important symbols/config**:
  - Standard system/service users; no `foo` user entry.
  - Primary GID mappings reference existing system groups (e.g., `games` -> `60`).
- **Dependencies**:
  - Must align with `/etc/group` numeric GIDs for referenced primary groups.
  - Paired with `/etc/shadow` by username.
- **Integration role**: Guards against side effects/regressions where group changes could impact user primary group resolution.
- **Risks**:
  - Missing user for test group `foo` means this case likely avoids user-primary-group migration paths.
- **Study notes**: Useful to confirm this test isolates group metadata behavior, not user remapping.

### `sources/base-system/shadow/tests/grouptools/groupmod/29_groupmod_-g_same_gid_new_name/config/etc/shadow`
- **Purpose**: Password-aging/auth fixture corresponding to `/etc/passwd`.
- **Important symbols/config**:
  - Locked/service accounts (`*`/`!`) and one hashed root password.
  - Aging fields present (`lastchg`, `max`, `warn` style values).
- **Dependencies**:
  - Username parity with `/etc/passwd` is required.
- **Integration role**: Completes a realistic NSS/auth dataset so shadow tools run in a consistent environment.
- **Risks**:
  - Any passwd/shadow name mismatch can break tool startup before target `groupmod` logic is exercised.
- **Study notes**: Not central to `groupmod` semantics, but essential for stable fixture completeness.

