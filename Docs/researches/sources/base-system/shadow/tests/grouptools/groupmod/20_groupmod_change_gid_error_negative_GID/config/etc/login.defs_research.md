# Research: sources/base-system/shadow/tests/grouptools/groupmod/20_groupmod_change_gid_error_negative_GID/config/etc/login.defs

Source group: `group-006237-57f638cfd63f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/groupmod/20_groupmod_change_gid_error_negative_GID/config/etc/group`
- **Purpose:** Baseline group database for a `groupmod` negative-GID error test case.
- **Important symbols/configuration:**  
  - `foo:x:1000:` is the likely mutation target.  
  - System groups span low GIDs (`0..102`) plus `nogroup:65534`, giving realistic collision/validation context.
- **Dependencies:** Parsed by shadow `grouptools` via `/etc/group` semantics (`name:passwd:gid:members`).
- **Integration role:** Provides initial state so a command like `groupmod -g -1 foo` can fail validation and leave files unchanged.
- **Risks:**  
  - If parser behavior around signed integers changes, expected failure mode may shift (parse error vs range error).  
  - Test may be brittle if harness assumes exact distro-like group set.
- **Study notes:** Presence of `foo` only in group files (not as a user) isolates group-level behavior from user primary-group rewrites.

### `sources/base-system/shadow/tests/grouptools/groupmod/20_groupmod_change_gid_error_negative_GID/config/etc/gshadow`
- **Purpose:** Companion secure group database aligned with the `/etc/group` fixture.
- **Important symbols/configuration:**  
  - `foo:*::` mirrors `foo` group entry.  
  - Most entries use `*`; `crontab:x::` and `Debian-exim:x::` add format variety.
- **Dependencies:** Shadow group tools maintain `/etc/group` and `/etc/gshadow` consistency.
- **Integration role:** Ensures failed `groupmod` does not desynchronize secure and public group records.
- **Risks:** Any partial-write bug on failure path would appear as group/gshadow mismatch.
- **Study notes:** Useful for asserting transactional behavior: invalid GID should cause no edits in either file.

### `sources/base-system/shadow/tests/grouptools/groupmod/20_groupmod_change_gid_error_negative_GID/config/etc/login.defs`
- **Purpose:** Global policy config available to shadow utilities during test execution.
- **Important symbols/configuration:**  
  - `GID_MIN 100`, `GID_MAX 60000` define normal allocation range.  
  - `UID_MIN/UID_MAX`, password-aging, and PAM-obsoleted knobs are mostly background noise here.
- **Dependencies:** Read by shadow utilities for defaults/policy; exact use depends on code path.
- **Integration role:** Stabilizes environment to avoid host-dependent defaults affecting test behavior.
- **Risks:**  
  - Ambiguity whether explicit `-g` path uses only numeric validity or also range policy could affect expected diagnostics.  
  - Future changes in how `login.defs` is consulted may alter failure text/order.
- **Study notes:** For this test, negative numeric validation should fail before allocation-range policy matters.

### `sources/base-system/shadow/tests/grouptools/groupmod/20_groupmod_change_gid_error_negative_GID/config/etc/passwd`
- **Purpose:** User account fixture for NSS/account context during group tool operations.
- **Important symbols/configuration:**  
  - No user has primary GID `1000` (the `foo` group’s GID), reducing side effects from primary-group updates.
  - Typical system users and `Debian-exim` account included.
- **Dependencies:** Standard `/etc/passwd` parser; may be consulted if group changes require user updates.
- **Integration role:** Confirms negative-GID rejection happens before any user/group propagation logic.
- **Risks:** If tool behavior changes to eagerly scan/update users before validating input, this file would expose unintended mutations.
- **Study notes:** Good isolation fixture: group target exists without dependent user principals.

### `sources/base-system/shadow/tests/grouptools/groupmod/20_groupmod_change_gid_error_negative_GID/config/etc/shadow`
- **Purpose:** Secure password database fixture paired with `/etc/passwd`.
- **Important symbols/configuration:** Locked/system-style entries (`*`, `!`) and one hashed root password.
- **Dependencies:** Standard shadow file handling; generally orthogonal to `groupmod` GID change logic.
- **Integration role:** Completes a realistic `/etc` snapshot so tools run in a normal account-db environment.
- **Risks:** Low direct risk for this case; main concern is accidental unrelated writes in failure paths.
- **Study notes:** Included primarily for environment completeness and regression detection, not for group-ID semantics.

