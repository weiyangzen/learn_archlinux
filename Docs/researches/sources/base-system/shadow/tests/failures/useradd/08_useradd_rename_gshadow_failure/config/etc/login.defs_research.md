# Research: sources/base-system/shadow/tests/failures/useradd/08_useradd_rename_gshadow_failure/config/etc/login.defs

Source group: `group-005491-3cecc6ed8b2c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/useradd/08_useradd_rename_gshadow_failure/config/etc/group`

- **Purpose**: Baseline `/etc/group` fixture for a `useradd` failure-path test (`rename_gshadow_failure`), representing pre-operation group state.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`) with fixed low GIDs.
  - `GID_MIN`-relevant boundary context is visible indirectly: regular groups near/above 100 (`users:100`, `crontab:101`, `Debian-exim:102`).
  - No explicit member lists (all trailing fields empty), so primary focus is name/GID mapping.
- **Dependencies**:
  - Must stay consistent with `/etc/gshadow` group names.
  - Interacts with `useradd` logic governed by `login.defs` (GID allocation behavior).
- **Integration role**: Input database for test harness before invoking account/group mutation; used to validate transactional consistency when gshadow rename fails.
- **Risks**:
  - Any group-name drift vs `gshadow` can mask or alter failure behavior.
  - Editing IDs can accidentally change code path (e.g., allocation collisions).
- **Study notes**:
  - Compare line-by-line with `gshadow` for strict name parity.
  - Check whether test asserts rollback/no-partial-write on this file.

### FILE: `sources/base-system/shadow/tests/failures/useradd/08_useradd_rename_gshadow_failure/config/etc/gshadow`

- **Purpose**: Baseline `/etc/gshadow` fixture paired with `group` for failure injection around gshadow rename/update.
- **Important symbols/config**:
  - Format `group:passwd:admins:members`, mostly `*` (locked/no usable group password).
  - `crontab` and `Debian-exim` use `x` instead of `*`, matching classic “shadowed/placeholder” style.
  - Empty admins/members fields throughout.
- **Dependencies**:
  - Must align 1:1 with group names in `/etc/group`.
  - Used by shadow tools (`useradd`/group management internals) during atomic file replacement/rename flows.
- **Integration role**: Primary artifact for this specific failure scenario (rename failure target implied by test name).
- **Risks**:
  - Non-matching entries vs `/etc/group` can trigger different validation failures than intended.
  - Small formatting changes (`*` vs `x`, missing colons) may alter parser/behavior.
- **Study notes**:
  - Verify whether test intentionally relies on `x` entries for specific groups.
  - Confirm expected post-failure state is byte-identical or semantically unchanged.

### FILE: `sources/base-system/shadow/tests/failures/useradd/08_useradd_rename_gshadow_failure/config/etc/login.defs`

- **Purpose**: Defines policy knobs that `useradd` and related tools consult during the test.
- **Important symbols/config**:
  - `UID_MIN 1000`, `UID_MAX 60000`; `GID_MIN 100`, `GID_MAX 60000`.
  - `USERGROUPS_ENAB yes` (can affect creation/removal behavior of user-private groups).
  - Password aging defaults (`PASS_MAX_DAYS`, etc.) and environment defaults (`ENV_PATH`, `ENV_SUPATH`).
  - `MAIL_DIR /var/mail` present (required in many shadow workflows).
- **Dependencies**:
  - Read by `useradd` during account/group ID selection and defaults.
  - Works with passwd/group/shadow/gshadow fixtures as policy + data inputs.
- **Integration role**: Stabilizes deterministic behavior in test environment, preventing host-specific defaults from changing outcome.
- **Risks**:
  - Changing UID/GID ranges can alter chosen IDs and break expected assertions.
  - Enabling/disabling flags like `USERGROUPS_ENAB` can change write set across files.
- **Study notes**:
  - For this failure test, prioritize options that influence whether group files are touched at all.
  - Track any test harness overrides (`-K key=value`) that may supersede these settings.

### FILE: `sources/base-system/shadow/tests/failures/useradd/08_useradd_rename_gshadow_failure/config/etc/passwd`

- **Purpose**: Baseline `/etc/passwd` user database for pre-test system account state.
- **Important symbols/config**:
  - Only system/service accounts plus `nobody`; no regular UID>=1000 users.
  - Shells vary (`/bin/sh`, `/bin/bash`, `/bin/false`, `/bin/sync`) showing realistic service account mix.
  - `Debian-exim` entry aligns with group/shadow fixtures (`uid/gid 102`).
- **Dependencies**:
  - Must align with `/etc/shadow` usernames.
  - `useradd` appends/modifies this file as part of account creation transaction.
- **Integration role**: Baseline for verifying whether failure in gshadow path causes rollback or partial user record creation.
- **Risks**:
  - Username mismatch with `shadow` can trigger early validation errors unrelated to target failure.
  - UID/GID edits can unintentionally impact allocation path.
- **Study notes**:
  - Diff-before/after should confirm whether passwd write is reverted on gshadow rename failure.
  - Check if test expects absence of newly added user entry after failure.

### FILE: `sources/base-system/shadow/tests/failures/useradd/08_useradd_rename_gshadow_failure/config/etc/shadow`

- **Purpose**: Baseline `/etc/shadow` password-aging/auth metadata paired to passwd fixture.
- **Important symbols/config**:
  - Service accounts mostly locked with `*`; `Debian-exim` uses `!`.
  - Common aging tuple pattern `:12977:0:99999:7:::` for non-root accounts.
  - `root` has hashed password entry (`$1$...`), others non-login/locked.
- **Dependencies**:
  - Username parity required with `/etc/passwd`.
  - Read/written by `useradd` when creating account shadow entry.
- **Integration role**: Enables verification of cross-file transactional integrity when group-side failure occurs.
- **Risks**:
  - Parser-sensitive colon field count; malformed lines can short-circuit test path.
  - Inconsistent lock markers (`*` vs `!`) may affect auth semantics but usually not rename-path logic.
- **Study notes**:
  - Validate whether failure test checks that no new shadow entry is persisted.
  - Keep this fixture synchronized with passwd usernames to isolate the intended gshadow failure behavior.

