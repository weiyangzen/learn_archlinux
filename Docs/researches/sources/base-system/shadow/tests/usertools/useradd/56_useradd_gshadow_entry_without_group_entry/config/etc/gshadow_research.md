# Research: sources/base-system/shadow/tests/usertools/useradd/56_useradd_gshadow_entry_without_group_entry/config/etc/gshadow

Source group: `group-007918-6982e7a5278b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/56_useradd_gshadow_entry_without_group_entry/config/etc/group`

- **Purpose**: Baseline `/etc/group` fixture for test case `56_useradd_gshadow_entry_without_group_entry`.
- **Important symbols/config**:
  - Standard system groups with `name:x:GID:members`.
  - Includes `crontab` (GID 101) and `Debian-exim` (GID 102).
  - **Notably missing**: no `test` group entry.
- **Dependencies**: Paired with fixture `gshadow`, `passwd`, and `shadow`; consumed by `useradd` test harness expecting file-backed account DB behavior.
- **Integration role**: Provides the “group side” of an intentionally inconsistent state (group missing while gshadow has extra entry).
- **Risks**:
  - Tooling that auto-syncs group/gshadow could erase the intended mismatch and invalidate the test.
  - Assumes parser tolerates distro-style system group set and ordering.
- **Study notes**: The key condition is absence of `test` here while present in `gshadow`; this drives the regression scenario.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/56_useradd_gshadow_entry_without_group_entry/config/etc/gshadow`

- **Purpose**: `/etc/gshadow` fixture that deliberately contains an entry without a matching `/etc/group` record.
- **Important symbols/config**:
  - Format `group:password:admins:members`.
  - Most entries use `*`; `crontab`/`Debian-exim` use `x`.
  - **Critical line**: `test:x::` exists even though `test` is absent from `/etc/group`.
- **Dependencies**: Semantically coupled to `/etc/group`; this file is what introduces the inconsistency under test.
- **Integration role**: Core trigger for the test name: “gshadow entry without group entry”.
- **Risks**:
  - Different shadow-utils versions may normalize/repair this inconsistency differently, affecting expected outcomes.
  - Password marker differences (`*` vs `x`) may have side effects in stricter validation paths.
- **Study notes**: This is the primary anomaly fixture; inspect assertions around how `useradd` handles orphaned gshadow groups.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/56_useradd_gshadow_entry_without_group_entry/config/etc/passwd`

- **Purpose**: Minimal realistic `/etc/passwd` baseline for running `useradd` in a controlled environment.
- **Important symbols/config**:
  - Standard system users and IDs; `Debian-exim` user present with UID/GID 102.
  - No `test` user pre-exists.
  - Shells/home paths are distro-like and mostly non-login service accounts.
- **Dependencies**: Must align with `/etc/group` and `/etc/shadow` user names/UID-GID relationships.
- **Integration role**: Ensures account namespace is populated enough to test `useradd` behavior without unrelated missing-user failures.
- **Risks**:
  - UID/GID collisions or edits can change code path (system vs regular user allocation behavior).
  - If parser/locale expectations differ, descriptive gecos fields could introduce noise.
- **Study notes**: Not the anomaly source; mainly structural support so failure/success maps to group/gshadow handling.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/56_useradd_gshadow_entry_without_group_entry/config/etc/shadow`

- **Purpose**: Companion `/etc/shadow` fixture matching passwd users for authentication metadata completeness.
- **Important symbols/config**:
  - Typical `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - Service accounts mostly locked (`*`), `Debian-exim` uses `!`.
  - Root has an actual hash; others mostly disabled.
- **Dependencies**: Must stay synchronized with `/etc/passwd` usernames; consumed by shadow-aware account tools during `useradd`.
- **Integration role**: Prevents missing-shadow edge cases from obscuring the targeted gshadow/group inconsistency behavior.
- **Risks**:
  - If username sets diverge from `/etc/passwd`, test may fail for the wrong reason.
  - Aging fields could affect behavior in tools that enforce stricter shadow validation.
- **Study notes**: This file is stability scaffolding; main investigative focus remains the orphan `gshadow` entry versus `/etc/group`.

