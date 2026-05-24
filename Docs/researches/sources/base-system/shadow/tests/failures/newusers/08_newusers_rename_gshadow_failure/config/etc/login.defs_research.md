# Research: sources/base-system/shadow/tests/failures/newusers/08_newusers_rename_gshadow_failure/config/etc/login.defs

Source group: `group-005398-ca11e2ebf398`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/failures/newusers/08_newusers_rename_gshadow_failure/config/etc/group`
- **Purpose**: Seed `/etc/group` state for a failure-oriented `newusers` test case.
- **Important symbols/configuration**: Standard system groups plus `crontab` (GID 101), `Debian-exim` (GID 102), and test-specific `foo:x:1000:`.
- **Dependencies**: Must align with `/etc/gshadow` entries by group name; GID space expectations come from `login.defs` (`GID_MIN 100`, `GID_MAX 60000`).
- **Integration role**: Provides the primary group database that `newusers` and group-management code mutate; `foo` is likely the target/trigger identity in this scenario.
- **Risks**: Any name/ordering/update mismatch against `/etc/gshadow` can trigger shadow-group update/rename failures; malformed membership fields would also destabilize parser behavior.
- **Study notes**: `foo` exists here while no `foo` user exists in provided `passwd`, suggesting group-centric edge-case setup rather than normal account provisioning.

## `sources/base-system/shadow/tests/failures/newusers/08_newusers_rename_gshadow_failure/config/etc/gshadow`
- **Purpose**: Seed secure group database paired with `group` for the same failure fixture.
- **Important symbols/configuration**: Mostly `*` locked group passwords; `crontab:x::`, `Debian-exim:x::`; includes `foo:*::`.
- **Dependencies**: Name-level 1:1 coupling with `/etc/group`; file replacement/rename semantics are critical because this test is explicitly about `rename_gshadow_failure`.
- **Integration role**: `newusers` updates this file when group definitions change; correctness depends on synchronized writes with `/etc/group`.
- **Risks**: If temp-file rename fails after partial updates, `/etc/group` and `/etc/gshadow` may diverge; lock/permission issues can leave inconsistent auth metadata.
- **Study notes**: Presence of `foo` in both group stores indicates fixture starts consistent, so failure is likely injected at write/rename phase rather than parse phase.

## `sources/base-system/shadow/tests/failures/newusers/08_newusers_rename_gshadow_failure/config/etc/login.defs`
- **Purpose**: Policy/config baseline used by shadow tools during account/group operations in the test environment.
- **Important symbols/configuration**: `UID_MIN 1000`, `UID_MAX 60000`, `GID_MIN 100`, `GID_MAX 60000`, `USERGROUPS_ENAB yes`, plus standard logging/auth defaults.
- **Dependencies**: Consumed by shadow utilities (`newusers`, `useradd`-family behavior); interacts indirectly with seeded UID/GID values in other fixture files.
- **Integration role**: Defines allocation and behavioral defaults so test execution is deterministic and close to Debian-like defaults.
- **Risks**: Policy drift versus fixture data can invalidate assumptions (e.g., auto-ID allocation ranges, user-group creation behavior).
- **Study notes**: Config is broad and mostly stock; for this specific failure case, ID-range and group behavior flags are the most relevant knobs.

## `sources/base-system/shadow/tests/failures/newusers/08_newusers_rename_gshadow_failure/config/etc/passwd`
- **Purpose**: Base account database for test execution context.
- **Important symbols/configuration**: Standard system users and `Debian-exim`; no `foo` user entry; service shells mostly `/bin/sh`, with `Debian-exim` on `/bin/false`.
- **Dependencies**: Paired with `/etc/shadow` by username; primary GIDs should map to `/etc/group`.
- **Integration role**: Supplies existing users that `newusers` may merge against; absence/presence of identities determines create vs update paths.
- **Risks**: User-shadow mismatches can confound test signals; missing expected user for an existing test group (`foo`) may intentionally stress edge logic.
- **Study notes**: `foo` appears only in group files, reinforcing that this fixture likely targets group/gshadow transaction behavior more than passwd/shadow mutation.

## `sources/base-system/shadow/tests/failures/newusers/08_newusers_rename_gshadow_failure/config/etc/shadow`
- **Purpose**: Secure password/aging companion to `passwd` for seeded accounts.
- **Important symbols/configuration**: Locked/system-style hashes (`*`), root has a hash, `Debian-exim` uses `!`; aging fields mostly `12977:0:99999:7`.
- **Dependencies**: Must stay username-synchronized with `/etc/passwd`; parsed by shadow-aware auth/account tools.
- **Integration role**: Establishes valid shadow-side baseline so test failures can be attributed to gshadow rename path instead of unrelated auth file corruption.
- **Risks**: Any username mismatch with `passwd` would introduce side failures; stale aging/hash formats could alter tool behavior in older/newer parsers.
- **Study notes**: No `foo` entry here, consistent with lack of `foo` in `passwd`; this isolates the fixture’s special-case pressure to group/gshadow handling.

