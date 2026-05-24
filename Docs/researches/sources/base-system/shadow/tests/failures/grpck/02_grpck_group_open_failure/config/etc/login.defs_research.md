# Research: sources/base-system/shadow/tests/failures/grpck/02_grpck_group_open_failure/config/etc/login.defs

Source group: `group-005328-0b4ad7d5b25e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/grpck/02_grpck_group_open_failure/config/etc/group`
- **Purpose**: Primary group database fixture for a `grpck` failure test case.
- **Important symbols/config**: Standard Debian-like system groups plus `foo:x:1000:`; group format is `name:passwd:gid:members`.
- **Dependencies**: Must align with `gshadow` by group name; referenced indirectly by `passwd` GIDs and by `login.defs` `GID_MIN/GID_MAX`.
- **Integration role**: Core input to `grpck`; in this specific case, content appears structurally valid, so the “group open failure” is likely triggered by test harness/file access conditions rather than malformed entries.
- **Risks**: If this fixture drifts from `gshadow` or `passwd`, test intent could shift from open-failure to consistency-check failure.
- **Study notes**: Presence of `foo` here and in `gshadow`, but not in `passwd`, is acceptable (group can exist without users).

### `sources/base-system/shadow/tests/failures/grpck/02_grpck_group_open_failure/config/etc/gshadow`
- **Purpose**: Shadow group database companion fixture for the same test scenario.
- **Important symbols/config**: Entries mirror `group` names; mostly `*` locked group passwords; `crontab` and `Debian-exim` use `x`.
- **Dependencies**: Must stay name-synchronized with `/etc/group`; parsed by shadow tools when validating group metadata.
- **Integration role**: Secondary validation input for `grpck`; helps ensure failures are not due to missing shadow-group records.
- **Risks**: Any missing/extra group vs `group` can trigger mismatch errors unrelated to open-failure behavior.
- **Study notes**: Empty admin/member fields (`::`) are normal in minimal fixtures.

### `sources/base-system/shadow/tests/failures/grpck/02_grpck_group_open_failure/config/etc/login.defs`
- **Purpose**: Global shadow/login policy fixture to provide realistic runtime defaults.
- **Important symbols/config**: `GID_MIN 100`, `GID_MAX 60000`, `UID_MIN 1000`, `UID_MAX 60000`, `USERGROUPS_ENAB yes`, `ENV_PATH`, `ENV_SUPATH`, password aging defaults.
- **Dependencies**: Consumed by shadow utilities broadly; not the direct data source for `grpck` group-file parsing, but part of shared test environment.
- **Integration role**: Stabilizes behavior across tools in tests by providing expected Debian-style defaults.
- **Risks**: Policy changes here can alter unrelated tool behavior and cause cross-test side effects if fixtures are reused.
- **Study notes**: File is heavily commented; effective settings are relatively small subset of active key-value lines.

### `sources/base-system/shadow/tests/failures/grpck/02_grpck_group_open_failure/config/etc/passwd`
- **Purpose**: User account database fixture supporting group consistency context.
- **Important symbols/config**: System users mapped to expected GIDs; includes `Debian-exim` and `nobody`; no regular user with primary GID 1000.
- **Dependencies**: Cross-references `/etc/group` GIDs; shadow password data in `/etc/shadow`.
- **Integration role**: Provides account-side context so `grpck`/related checks run against a coherent account database.
- **Risks**: GID mismatches or missing groups could redirect failure mode away from intended open-failure path.
- **Study notes**: Absence of user `foo` is intentional/acceptable given `foo` exists as a group-only fixture entry.

### `sources/base-system/shadow/tests/failures/grpck/02_grpck_group_open_failure/config/etc/shadow`
- **Purpose**: Secure password-aging fixture matching `/etc/passwd` users.
- **Important symbols/config**: `root` has hashed password; most system accounts locked with `*`; `Debian-exim` locked with `!`; aging fields populated.
- **Dependencies**: Must stay user-name synchronized with `/etc/passwd`; parsed by shadow libraries.
- **Integration role**: Completes realistic NSS/shadow environment for tests that invoke account/group checking utilities.
- **Risks**: User list divergence from `/etc/passwd` can introduce unrelated account consistency failures.
- **Study notes**: This file is likely not the direct trigger surface for `grpck` open-failure, but keeps environment representative and valid.

