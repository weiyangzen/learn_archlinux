# Research: sources/base-system/shadow/tests/failures/groupmod/06_groupmod_-g_no_gshadow_open_failure/config/etc/login.defs

Source group: `group-005309-795023711bd7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/groupmod/06_groupmod_-g_no_gshadow_open_failure/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for a `groupmod -g` failure test case (`no_gshadow_open_failure`).
- **Important symbols/config**: Standard Debian-like system groups plus `foo:x:1000:` as the likely mutation target. GID range includes system (<100) and regular (>=100) IDs.
- **Dependencies**: Must stay name-aligned with `/etc/gshadow`; GIDs may be referenced by `/etc/passwd` primary group fields.
- **Integration role**: Primary group database input for `groupmod` in this test sandbox.
- **Risks**: If test mutates `group` but cannot open `gshadow`, consistency/rollback behavior is critical; partial writes would corrupt fixture semantics.
- **Study notes**: `foo` exists only here/gshadow, and no user in provided `passwd` uses GID 1000, so side effects on user primary groups should be minimal in this scenario.

### `sources/base-system/shadow/tests/failures/groupmod/06_groupmod_-g_no_gshadow_open_failure/config/etc/gshadow`
- **Purpose**: Shadow-group companion fixture to `/etc/group`, used to validate failure handling when `gshadow` cannot be opened.
- **Important symbols/config**: Entries mirror group names; password/admin/member fields mostly empty (`*::`). `crontab` and `Debian-exim` use `x`.
- **Dependencies**: 1:1 name correspondence with `/etc/group` is expected by shadow tools.
- **Integration role**: Secondary database that must be updated in lockstep with `/etc/group` for safe group metadata changes.
- **Risks**: This file is the explicit failure point per test name; behavior under open failure should avoid divergent state between group and gshadow.
- **Study notes**: Presence of `foo:*::` confirms `foo` is included in both DBs before mutation attempt.

### `sources/base-system/shadow/tests/failures/groupmod/06_groupmod_-g_no_gshadow_open_failure/config/etc/login.defs`
- **Purpose**: Global shadow/login utility configuration fixture providing deterministic defaults.
- **Important symbols/config**: `GID_MIN 100`, `GID_MAX 60000`, `UID_MIN 1000`, logging flags, `USERGROUPS_ENAB yes`, password aging defaults.
- **Dependencies**: Parsed by shadow utilities; may influence validation bounds and defaults.
- **Integration role**: Environmental control file for tool behavior in test runs, even when not the direct failure trigger.
- **Risks**: If test assumptions depend on GID policy, changing `GID_MIN/GID_MAX` can alter acceptance paths for `groupmod -g`.
- **Study notes**: For this case, the key relevance is likely numeric GID policy and deterministic behavior, not auth/login runtime features.

### `sources/base-system/shadow/tests/failures/groupmod/06_groupmod_-g_no_gshadow_open_failure/config/etc/passwd`
- **Purpose**: User account fixture for cross-file consistency during group operations.
- **Important symbols/config**: System/service accounts only; no explicit `foo` user; primary GIDs map to existing groups (`root:0`, `games:60`, `Debian-exim:102`, etc.).
- **Dependencies**: Primary GID fields should map to `/etc/group` IDs.
- **Integration role**: Provides potential downstream impact surface if a group GID changes.
- **Risks**: If any primary GID matched the mutated group, `groupmod -g` might require coordinated updates; here that risk appears low for `foo` (based on provided lines).
- **Study notes**: Useful as a control: failure behavior can focus on group/gshadow transaction integrity without broad passwd rewrites.

### `sources/base-system/shadow/tests/failures/groupmod/06_groupmod_-g_no_gshadow_open_failure/config/etc/shadow`
- **Purpose**: Password-shadow fixture for account completeness in the test root.
- **Important symbols/config**: Standard shadow fields; `root` has a hash, most service accounts locked (`*`/`!`), consistent aging defaults.
- **Dependencies**: Pairs with `/etc/passwd` by username.
- **Integration role**: Mostly ancillary for `groupmod` tests; ensures realistic account DB presence.
- **Risks**: Real-looking hash material in fixtures can be sensitive in some pipelines; also stale fixture semantics can hide regressions if tooling starts touching shadow unexpectedly.
- **Study notes**: No direct group metadata here; mainly establishes a complete NSS/auth-like environment for test isolation.

