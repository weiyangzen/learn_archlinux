# Research: sources/base-system/shadow/tests/failures/usermod/02_usermod_change_uid_passwd_rename_failure/config/etc/login.defs

Source group: `group-005589-00a993a38dbe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/usermod/02_usermod_change_uid_passwd_rename_failure/config/etc/group`

- **Purpose**: Baseline group database fixture for a `usermod` failure test scenario.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `sudo`, etc.) with fixed low GIDs.
  - Test principal group: `foo:x:1000:` (no explicit members listed).
  - `nogroup:x:65534:` present, matching Debian-style layouts.
- **Dependencies**:
  - Must stay consistent with `/etc/passwd` primary GID assignments (notably `foo` user using GID `1000`).
  - Paired with `/etc/gshadow` for secure group metadata.
- **Integration role**:
  - Provides group-side state during the `usermod` UID-change failure path.
  - Lets the test verify whether account/group linkage remains coherent after a partial operation.
- **Risks**:
  - If `foo` GID or group name drifts from `passwd`, test results may reflect fixture corruption rather than `usermod` behavior.
  - Sparse membership fields may hide bugs tied to supplementary group updates.
- **Study notes**:
  - Confirm whether the test expects any group-file mutation when only UID is changed.
  - Check rollback assertions for unchanged `foo` group entry on failure.

## FILE: `sources/base-system/shadow/tests/failures/usermod/02_usermod_change_uid_passwd_rename_failure/config/etc/gshadow`

- **Purpose**: Secure group database companion fixture for the same failure scenario.
- **Important symbols/config**:
  - Most entries use `*` (no usable group password).
  - `crontab:x::` and `Debian-exim:x::` explicitly use `x`.
  - `foo:*::` exists and aligns with `/etc/group`.
- **Dependencies**:
  - 1:1 name alignment with `/etc/group` is required.
  - Parsed by shadow tools that may update both group files atomically.
- **Integration role**:
  - Ensures tests cover not only visible group metadata but secure group backend consistency under failure.
- **Risks**:
  - Name mismatch with `/etc/group` can trigger unrelated errors and mask intended passwd-rename failure behavior.
  - Differences in lock/password markers (`*`, `x`) may affect edge-case code paths.
- **Study notes**:
  - Verify whether this test should leave `gshadow` untouched when passwd-file rename fails.
  - Compare before/after snapshots for strict no-op behavior.

## FILE: `sources/base-system/shadow/tests/failures/usermod/02_usermod_change_uid_passwd_rename_failure/config/etc/login.defs`

- **Purpose**: Global shadow/login configuration fixture used by account-management tools in the test environment.
- **Important symbols/config**:
  - `UID_MIN 1000`, `UID_MAX 60000`; `GID_MIN 100`, `GID_MAX 60000`.
  - Password aging defaults: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`.
  - `USERGROUPS_ENAB yes`, `DEFAULT_HOME yes`, standard `ENV_PATH`/`ENV_SUPATH`.
- **Dependencies**:
  - Read by `usermod`/related shadow utilities for policy defaults and behavior flags.
  - Interacts with PAM-era behavior (many options marked obsolete-by-PAM).
- **Integration role**:
  - Stabilizes policy knobs so the failure test isolates file-operation behavior (passwd rename failure) rather than policy variability.
- **Risks**:
  - Environment-dependent parsing differences (obsolete keys, distro patches) can change tool behavior.
  - If test harness overrides `login.defs`, observed outcomes may diverge from fixture intent.
- **Study notes**:
  - Determine which `login.defs` keys are actually consulted in the specific `usermod` code path under test.
  - Focus on whether any key affects UID change validation versus file commit/rename flow.

## FILE: `sources/base-system/shadow/tests/failures/usermod/02_usermod_change_uid_passwd_rename_failure/config/etc/passwd`

- **Purpose**: Primary account database fixture; likely the main mutation target in this failure case.
- **Important symbols/config**:
  - Test user: `foo:x:1000:1000:::/bin/false`.
  - System/service users mirror Debian-like defaults (`daemon`, `www-data`, `Debian-exim`, etc.).
  - `foo` has empty GECOS/home and non-login shell.
- **Dependencies**:
  - Must align with `/etc/shadow` by username.
  - Primary GID values should resolve in `/etc/group`.
- **Integration role**:
  - Central artifact for “change UID + passwd rename failure” behavior; rename/write rollback correctness is likely validated here.
- **Risks**:
  - Any unintended pre-test edit to `foo` UID/GID breaks determinism.
  - Missing home/GECOS may bypass code paths that would run for fully populated users.
- **Study notes**:
  - Inspect expected output fixture (or assertions) to see whether `foo` UID remains `1000` after induced failure.
  - Verify whether file ordering/content preservation is part of the assertion (not just field values).

## FILE: `sources/base-system/shadow/tests/failures/usermod/02_usermod_change_uid_passwd_rename_failure/config/etc/shadow`

- **Purpose**: Secure password-aging database fixture paired with `/etc/passwd`.
- **Important symbols/config**:
  - `foo:!:12977:0:99999:7:::` (locked password, standard aging fields).
  - `Debian-exim:!` also locked; many system users use `*`.
  - Root has hashed password entry; others mostly disabled.
- **Dependencies**:
  - Username parity with `/etc/passwd` is mandatory.
  - Shadow tools may update passwd/shadow together; failure in one path should not desync the pair.
- **Integration role**:
  - Enables validation that a passwd rename failure does not accidentally mutate shadow state.
- **Risks**:
  - If test harness mutates shadow timestamps automatically, false positives/negatives can occur.
  - Marker semantics (`!` vs `*`) can alter code branches in lock-state handling.
- **Study notes**:
  - Check whether this specific failure test asserts strict immutability of `shadow`.
  - When debugging, diff both passwd and shadow to confirm atomic rollback expectations.

