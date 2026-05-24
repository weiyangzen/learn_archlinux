# Research: sources/base-system/shadow/tests/grouptools/groupdel/06_groupdel_delete_group_error_locked_group/config/etc/login.defs

Source group: `group-006138-96495a9297ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/groupdel/06_groupdel_delete_group_error_locked_group/config/etc/group`
- **Purpose:** Primary group database fixture for a `groupdel` negative test (`error_locked_group` case).
- **Important symbols/config:**
  - Standard system groups (`root`, `daemon`, `sudo`, etc.) with expected low GIDs.
  - Test target group: `foo:x:1000:`.
  - `nogroup:x:65534:` and Debian-like service groups (`Debian-exim`, `crontab`) provide realistic baseline.
- **Dependencies:** Must stay consistent with matching entries in `gshadow`; deletion behavior is typically validated across both files.
- **Integration role:** Gives `groupdel` a realistic `/etc/group` state so test logic can isolate lock/error behavior rather than parser edge cases.
- **Risks:** If `foo` is removed/renamed or GID overlap is introduced, test intent can silently shift from lock-error coverage to “group not found” or conflict scenarios.
- **Study notes:** Track `foo` as the likely deletion subject and compare pre/post expectations across `group` + `gshadow` in this test case.

### `sources/base-system/shadow/tests/grouptools/groupdel/06_groupdel_delete_group_error_locked_group/config/etc/gshadow`
- **Purpose:** Shadow group database fixture paired with `group` for the same `groupdel` test.
- **Important symbols/config:**
  - Most groups use `*` in password field (non-usable/locked group password form).
  - `foo:*::` mirrors the `foo` group in `/etc/group`.
  - `crontab:x::` and `Debian-exim:x::` differ from `*`, useful for parser realism.
- **Dependencies:** Must be name-synchronized with `/etc/group`; `groupdel` normally updates/removes both entries atomically.
- **Integration role:** Enables validation that failure paths (lock/error) avoid partial updates between visible and shadow group stores.
- **Risks:** Mismatch with `/etc/group` can cause failures unrelated to lock handling, reducing test specificity.
- **Study notes:** In this fixture alone, `foo` is not uniquely “locked”; test name likely refers to runtime locking behavior, not just `gshadow` password marker.

### `sources/base-system/shadow/tests/grouptools/groupdel/06_groupdel_delete_group_error_locked_group/config/etc/login.defs`
- **Purpose:** Global shadow-suite configuration fixture to keep tool behavior deterministic in test environment.
- **Important symbols/config:**
  - ID policy: `UID_MIN 1000`, `GID_MIN 100`, `GID_MAX 60000`.
  - Group/user behavior toggles like `USERGROUPS_ENAB yes`.
  - Logging and auth-related defaults (`FAILLOG_ENAB`, `LOGIN_RETRIES`, `PASS_*`).
- **Dependencies:** Parsed by shadow utilities/library code; values may affect side behavior even when testing `groupdel`.
- **Integration role:** Provides realistic distro-style defaults so tests run under expected policy context rather than minimal/null config.
- **Risks:** Policy changes here can alter unrelated command behavior and create cross-test coupling.
- **Study notes:** For this specific case, no obvious lock-specific knob appears; this file mainly stabilizes ambient execution policy.

### `sources/base-system/shadow/tests/grouptools/groupdel/06_groupdel_delete_group_error_locked_group/config/etc/passwd`
- **Purpose:** User account fixture backing group-tool operations with realistic principal set.
- **Important symbols/config:**
  - System users and service accounts (`www-data`, `Debian-exim`, etc.).
  - No user with primary GID `1000` (the `foo` group), which helps isolate group deletion logic from primary-group-in-use constraints.
- **Dependencies:** Cross-referenced with `/etc/group` GIDs during account/group integrity checks.
- **Integration role:** Prevents false positives from missing core accounts and supports expected libc/shadow lookup paths.
- **Risks:** Introducing a user tied to `foo` GID could change failure reason away from lock-error condition.
- **Study notes:** Verify in harness whether test intentionally relies on “group exists but not primary group of any listed user.”

### `sources/base-system/shadow/tests/grouptools/groupdel/06_groupdel_delete_group_error_locked_group/config/etc/shadow`
- **Purpose:** Password shadow fixture completing the account database set for the test rootfs/config sandbox.
- **Important symbols/config:**
  - Root has a hash; most service users have `*`; `Debian-exim` has `!` (locked login).
  - Standard aging fields populated (`PASS_MAX_DAYS`-compatible style values).
- **Dependencies:** Consistent with `/etc/passwd` usernames; consumed by account-management utilities during environment setup.
- **Integration role:** Ensures user DB is structurally complete so `groupdel` test failures are attributable to group-lock logic, not broken account state.
- **Risks:** Username drift between `passwd` and `shadow` can trigger integrity/parsing errors that mask intended test behavior.
- **Study notes:** This file is mostly environmental scaffolding for the group test, not the direct test vector.

