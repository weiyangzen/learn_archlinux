# Research: sources/base-system/shadow/tests/grouptools/groupmod/15_groupmod_change_group_name_error_invalid_name/config/etc/login.defs

Source group: `group-006218-f9694b1dc6ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Primary group database fixture for a `groupmod` negative test where renaming to an invalid group name should fail.
- **Important symbols/configuration:** Standard system groups plus test groups `foo:x:1000:` and `bar:x:1001:`; canonical `name:x:gid:members` format.
- **Dependencies:** Must stay consistent with `gshadow` entries for the same group names; GID policy context comes from `login.defs` (`GID_MIN/GID_MAX`) though this case is name-validation focused.
- **Integration role:** Baseline input read/updated by `groupmod`; test likely asserts this file is unchanged after invalid rename attempt.
- **Risks:** Any mismatch with `gshadow` or accidental edit of `foo`/`bar` lines can invalidate test intent; broad system-group content increases maintenance noise.
- **Study notes:** No members listed for `foo`/`bar`, isolating rename-path behavior from membership side effects.

### `config/etc/gshadow`
- **Purpose:** Shadow group database fixture paired with `group` for consistency checks during group operations.
- **Important symbols/configuration:** Entries for all groups including `foo:*::` and `bar:*::`; locked or placeholder passwords (`*`/`x`) and empty admin/member fields.
- **Dependencies:** One-to-one name alignment with `group`; consumed by shadow utilities during group metadata validation/update flows.
- **Integration role:** Ensures rename failure path can be validated across both public and shadow group databases (no partial rename).
- **Risks:** Divergence from `group` can trigger failures unrelated to invalid-name logic; password marker differences (`*` vs `x`) may affect behavior in stricter parsers.
- **Study notes:** Presence of test groups here confirms fixture is built for full dual-file group handling, not just `/etc/group`.

### `config/etc/login.defs`
- **Purpose:** Global shadow-tools configuration fixture used by test environment defaults.
- **Important symbols/configuration:** `GID_MIN 100`, `GID_MAX 60000`, `UID_MIN 1000`, logging and auth-related defaults, `USERGROUPS_ENAB yes`.
- **Dependencies:** Parsed by shadow utilities (including group tools) for policy defaults and behavior flags.
- **Integration role:** Provides deterministic policy context while test focuses on invalid group-name rejection.
- **Risks:** Large, generic config can introduce unrelated behavioral variation if defaults change across versions; not all options are relevant to this test.
- **Study notes:** This file appears mostly stock Debian-style content; for this case, name syntax validation should dominate over numeric allocation settings.

### `config/etc/passwd`
- **Purpose:** User account fixture to complete NSS-like local account state for the test sandbox.
- **Important symbols/configuration:** System users and `Debian-exim`; no user with primary/supplementary group explicitly tied to test groups `foo`/`bar`.
- **Dependencies:** Cross-file consistency with `shadow` (same usernames) and group IDs referenced in field 4.
- **Integration role:** Supports realistic environment for group-tool execution even if rename-invalid-name path does not require user mutation.
- **Risks:** If future edits add users bound to `foo`/`bar`, rename tests could start exercising additional constraints unexpectedly.
- **Study notes:** Absence of custom users keeps this case narrowly scoped to group name validation.

### `config/etc/shadow`
- **Purpose:** Password-aging/auth shadow fixture paired with `passwd`.
- **Important symbols/configuration:** Standard `name:passwd:lastchg:min:max:warn:...` records; locked system accounts (`*`/`!`), root hash present.
- **Dependencies:** Username parity with `passwd`; consulted by account-management tooling and auth paths in test runs.
- **Integration role:** Completes expected `/etc` state for shadow suite execution, reducing environmental gaps.
- **Risks:** Stale hash/aging values are usually harmless here but can cause noise if tests unintentionally touch auth/login behavior.
- **Study notes:** No direct group data here; relevance is environmental completeness rather than groupmod-specific logic.

