# Research: sources/base-system/shadow/tests/newusers/05_create_user_pid/config/etc/gshadow

Source group: `group-006615-1995b1638957`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newusers/05_create_user_pid/config/etc/group`

- **Purpose**: Baseline `/etc/group` fixture for the `newusers` test case `05_create_user_pid`; seeds deterministic GID namespace before user/group creation logic runs.
- **Important symbols/configuration**:
  - Standard system groups (`root`, `daemon`, `bin`, etc.) with fixed low GIDs.
  - `users:x:100:` and `nogroup:x:65534:` provide regular/shared and fallback group anchors.
  - Service groups (`www-data`, `Debian-exim`, `crontab`) model real distro state.
- **Dependencies**:
  - Must stay consistent with `passwd` primary GIDs and `gshadow` group name set.
  - Consumed by shadow utilities under test (`newusers` + group DB parsing/writing paths).
- **Integration role**: Acts as authoritative pre-state for group resolution/allocation; test likely validates that process/PID behavior does not corrupt group DB updates.
- **Risks**:
  - Any mismatch with `passwd`/`gshadow` can cause false failures unrelated to PID logic.
  - Hardcoded distro-flavored IDs reduce portability if test assumptions change across environments.
- **Study notes**:
  - Check whether test asserts exact file output or semantic account existence.
  - Track whether newly created users/groups are expected to allocate next free IDs after this baseline.

---

### FILE: `sources/base-system/shadow/tests/newusers/05_create_user_pid/config/etc/gshadow`

- **Purpose**: Companion secure group DB fixture (`/etc/gshadow`) aligned with `group` for the same test.
- **Important symbols/configuration**:
  - Most groups use `*` (no usable group password).
  - `crontab` and `Debian-exim` use `x`, indicating password data expected elsewhere/locked placeholder behavior in this fixture style.
  - Empty admin/member lists (`::`) across entries.
- **Dependencies**:
  - Name-for-name parity with `/etc/group` is required by shadow tooling consistency checks.
  - Parser/writer behavior depends on valid four-field `gshadow` format.
- **Integration role**: Ensures `newusers` operations run with both public and shadow group databases present, mirroring real system constraints.
- **Risks**:
  - Divergent password marker conventions (`*` vs `x`) may be intentional; changing them can alter tool behavior.
  - Missing/extra group entries vs `group` can trigger sync errors.
- **Study notes**:
  - Verify whether test covers gshadow rewrite/synchronization or only requires parseability.
  - Compare expected post-run `gshadow` mutations to confirm whether membership updates are in scope.

---

### FILE: `sources/base-system/shadow/tests/newusers/05_create_user_pid/config/etc/passwd`

- **Purpose**: Baseline `/etc/passwd` fixture containing core system/service accounts before `newusers` input is applied.
- **Important symbols/configuration**:
  - Fixed UID/GID mappings for system users (e.g., `root 0:0`, `www-data 33:33`).
  - Non-login/service shells (`/bin/false`, `/bin/sh`) and service home paths model realistic distro defaults.
  - `nobody:x:65534:65534` pairs with `nogroup` in `group`.
- **Dependencies**:
  - Primary GIDs must exist in `/etc/group`.
  - Account lock/auth state is delegated to `/etc/shadow` entries with matching usernames.
- **Integration role**: Provides deterministic account namespace and next-UID context for `newusers`; likely used to verify creation behavior under preexisting IDs.
- **Risks**:
  - Inconsistency with `shadow` (missing user or stale entry) can fail auth DB validation paths.
  - Distribution-specific account set could mask assumptions if reused outside this fixture family.
- **Study notes**:
  - Check whether test validates UID/GID allocation order when adding users.
  - Note accounts with atypical shells (`sync`, `Debian-exim`) in case shell policy is part of validation.

---

### FILE: `sources/base-system/shadow/tests/newusers/05_create_user_pid/config/etc/shadow`

- **Purpose**: Baseline `/etc/shadow` fixture for password-aging/auth state corresponding to `passwd` users.
- **Important symbols/configuration**:
  - `root::...` has empty password field (no hash present in fixture).
  - Most system users use `*` (locked/non-login).
  - `Debian-exim:!` explicitly locked account marker.
  - Common aging tuple pattern: `lastchg:(12977/12991), min=0, max=99999, warn=7`.
- **Dependencies**:
  - One-to-one username alignment with `/etc/passwd` is required.
  - Shadow-aware tools in `newusers` path rely on valid colon-field structure.
- **Integration role**: Supplies auth metadata so `newusers` can operate in a realistic shadow-enabled environment rather than passwd-only mode.
- **Risks**:
  - Empty root password field is test-fixture-specific and security-abnormal; accidental reuse outside tests is dangerous.
  - Marker differences (`*` vs `!` vs empty) affect lock semantics and may impact expected behavior.
- **Study notes**:
  - Confirm whether the test inspects password field transformations for newly created users.
  - If PID-related race handling is being tested, verify file locking/atomic rewrite expectations on `shadow` specifically.

