# Research: sources/base-system/shadow/tests/failures/chage/04_chage_openRO_shadow_failure/config/etc/login.defs

Source group: `group-005182-5191b69881aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/chage/04_chage_openRO_shadow_failure/config/etc/group`
- **Purpose**: Group database fixture for a `chage` failure test scenario (`openRO_shadow_failure`), providing deterministic GID mappings and group names.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `tty`, `sudo`, etc.) with fixed low GIDs.
  - Test-relevant regular account group: `foo:x:1000:`.
  - `nogroup:x:65534:` present for unmapped/none semantics.
- **Dependencies**:
  - Must align with [`passwd`] users’ primary GIDs and with [`gshadow`] group names.
- **Integration role**:
  - Supports identity/group resolution while `chage` operates on account aging data in `shadow`.
- **Risks**:
  - Any group-name/GID drift from `passwd`/`gshadow` can cause fixture noise unrelated to the intended read-only `shadow` failure path.
- **Study notes**:
  - This file is mostly completeness scaffolding; `chage` core behavior is expected to hinge more on `passwd` + `shadow`.

### FILE: `sources/base-system/shadow/tests/failures/chage/04_chage_openRO_shadow_failure/config/etc/gshadow`
- **Purpose**: Secure group database fixture paired with `group`.
- **Important symbols/config**:
  - Most entries locked with `*` (no group password use).
  - `crontab` and `Debian-exim` use `x` placeholder.
  - `foo:*::` included for test user consistency.
- **Dependencies**:
  - Name parity with [`group`] is required.
- **Integration role**:
  - Ensures complete `/etc` auth/group state for shadow-utils tests, even if `chage` does not directly manipulate group secrets.
- **Risks**:
  - Mismatch with `group` may trigger unrelated parser/consistency failures.
- **Study notes**:
  - Presence suggests the harness models a realistic system image, not only minimum files.

### FILE: `sources/base-system/shadow/tests/failures/chage/04_chage_openRO_shadow_failure/config/etc/login.defs`
- **Purpose**: Global shadow/login policy fixture controlling defaults for password aging and account tools.
- **Important symbols/config**:
  - Aging defaults: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`.
  - ID ranges: `UID_MIN 1000`, `GID_MIN 100`.
  - Environment/path: `ENV_SUPATH`, `ENV_PATH`.
  - Other operational toggles: `FAILLOG_ENAB yes`, `USERGROUPS_ENAB yes`, `DEFAULT_HOME yes`.
- **Dependencies**:
  - Read by shadow-utils components (including `chage` behavior/default handling paths).
  - Interacts conceptually with values in [`shadow`] entries.
- **Integration role**:
  - Provides policy context so test behavior is reproducible across environments.
- **Risks**:
  - If test assumes explicit CLI values, defaults here may be irrelevant; if not, default-aging values can affect expected output.
- **Study notes**:
  - Large comments are upstream-style guidance; active directives are the key test surface.

### FILE: `sources/base-system/shadow/tests/failures/chage/04_chage_openRO_shadow_failure/config/etc/passwd`
- **Purpose**: User account database fixture with shells, homes, UID/GID mappings.
- **Important symbols/config**:
  - System users plus test account: `foo:x:1000:1000::/nonexistent:/bin/sh`.
  - `Debian-exim` uses `/bin/false`; many service users use `/bin/sh`.
  - `nobody` maps to UID/GID `65534`.
- **Dependencies**:
  - Must align with [`group`] for primary GID mapping and with [`shadow`] for per-user aging/password fields.
- **Integration role**:
  - Supplies account lookup target(s) for `chage`; `foo` is likely the primary mutable/non-root test subject.
- **Risks**:
  - Missing user in `shadow` would cause failure mode changes.
  - Nonexistent home for `foo` is intentional-looking but could affect unrelated commands (not typically `chage` core path).
- **Study notes**:
  - `foo` being UID 1000 matches `login.defs` user-range defaults, useful for “regular user” semantics.

### FILE: `sources/base-system/shadow/tests/failures/chage/04_chage_openRO_shadow_failure/config/etc/shadow`
- **Purpose**: Secure password/aging database fixture central to this failure case.
- **Important symbols/config**:
  - `foo:!:12977:0:99999:7:::` and `Debian-exim:!` indicate locked password entries.
  - Root has hashed password; many system accounts use `*` locked form.
  - Aging fields are populated and consistent with `login.defs` defaults (`0/99999/7` pattern).
- **Dependencies**:
  - Tied to [`passwd`] usernames one-to-one.
  - `chage` reads/modifies this file; test name indicates an expected failure when opening it read-only (inference from path).
- **Integration role**:
  - Primary mutation target in the `chage` test; permissions/open mode behavior on this file likely defines pass/fail.
- **Risks**:
  - Any accidental writeability or mismatched ownership/permissions in harness setup can invalidate the intended failure condition.
  - Username drift from `passwd` can produce different errors than read-only-open failure.
- **Study notes**:
  - For this fixture set, this is the highest-priority file to inspect alongside test harness setup that enforces read-only access.

