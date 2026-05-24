# Research: sources/base-system/shadow/tests/failures/useradd/09_useradd_rename_defaults_failure/config/etc/login.defs

Source group: `group-005495-6bdb199aa5f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/useradd/09_useradd_rename_defaults_failure/config/etc/group`

- **Purpose**: Baseline group database fixture for the failure test; provides deterministic GID/name mappings before `useradd`-related operations.
- **Important symbols/config**:
  - System groups `root`..`games`, regular `users:x:100`, `nogroup:x:65534`.
  - Service groups like `crontab:x:101`, `Debian-exim:x:102`.
  - Empty member lists across entries (4th field empty), so membership logic depends on primary GIDs or later edits.
- **Dependencies**: Must stay consistent with `passwd` (primary GID field), and with `gshadow` (same group names).
- **Integration role**: Acts as one of the core NSS-style text DBs consumed by Shadow tools (`useradd`, group lookup/creation paths) in this failure scenario.
- **Risks**:
  - Name/GID drift vs `passwd`/`gshadow` can cause false failures unrelated to rename-default logic.
  - Presence of low-numbered preallocated groups may affect auto-allocation edge cases.
- **Study notes**: Compare this with post-test expected outputs to isolate whether failure comes from group rename/default handling versus plain group allocation.

## FILE: `sources/base-system/shadow/tests/failures/useradd/09_useradd_rename_defaults_failure/config/etc/gshadow`

- **Purpose**: Secure group database companion fixture; mirrors group names for shadow-group semantics.
- **Important symbols/config**:
  - Most entries use `*` (locked/no group password); `crontab` and `Debian-exim` use `x`.
  - Admin/member fields are empty (`::`), simplifying membership side effects.
- **Dependencies**: Must align 1:1 by group name with `/etc/group`; parser behavior depends on exact colon-field format.
- **Integration role**: Ensures user/group-modifying tools can validate and update both public and shadow group files during test execution.
- **Risks**:
  - Any missing/mismatched group name against `/etc/group` can trigger integrity/path errors not specific to target failure.
  - Mixed `*` vs `x` password markers may expose code paths around group password handling.
- **Study notes**: Check whether the failure under test expects synchronized edits between `group` and `gshadow` when defaults/rename behavior is invoked.

## FILE: `sources/base-system/shadow/tests/failures/useradd/09_useradd_rename_defaults_failure/config/etc/login.defs`

- **Purpose**: Main `useradd` policy fixture controlling defaults and allocation ranges in the failure test environment.
- **Important symbols/config**:
  - `UID_MIN 1000`, `UID_MAX 60000`; `GID_MIN 100`, `GID_MAX 60000`.
  - `MAIL_DIR /var/mail`, `USERGROUPS_ENAB yes`, `DEFAULT_HOME yes`.
  - Password aging defaults (`PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`).
  - PATH defaults (`ENV_SUPATH`, `ENV_PATH`) and assorted login flags (`FAILLOG_ENAB`, `SYSLOG_SU_ENAB`).
- **Dependencies**: Read by Shadow utilities; interacts with `/etc/default/useradd` behavior in many setups (not shown here).
- **Integration role**: Defines deterministic policy inputs so the test can assert failure behavior tied to default handling/rename logic.
- **Risks**:
  - If test intent is “rename defaults failure,” ambiguity between `login.defs` and `/etc/default/useradd` precedence can be the key trigger.
  - Debian-specific commentary/obsolete knobs may hide which settings are actually consumed by tested binary version.
- **Study notes**: For debugging, map exactly which keys the tested `useradd` build reads in this scenario; many listed options are informational/unused for `useradd`.

## FILE: `sources/base-system/shadow/tests/failures/useradd/09_useradd_rename_defaults_failure/config/etc/passwd`

- **Purpose**: Baseline account database fixture for pre-test state.
- **Important symbols/config**:
  - Core system users plus `Debian-exim`; no regular UID>=1000 users present.
  - Shell patterns: mostly `/bin/sh`, service account `Debian-exim` uses `/bin/false`.
  - `nobody` at UID/GID `65534`, matching common Debian conventions.
- **Dependencies**: GID field must resolve in `/etc/group`; user names must match `/etc/shadow`.
- **Integration role**: Provides existing namespace for username/UID collision checks and for validating new-user creation/rename behavior.
- **Risks**:
  - Missing high-UID users can force first allocation path (UID 1000), which may be intentional but influences failure surface.
  - Inconsistency with `shadow` entries causes authentication DB integrity errors.
- **Study notes**: Confirm whether failure is expected before or after any write to `passwd`; this file is often the first observable mutation target.

## FILE: `sources/base-system/shadow/tests/failures/useradd/09_useradd_rename_defaults_failure/config/etc/shadow`

- **Purpose**: Secure password/aging fixture paired with `/etc/passwd`.
- **Important symbols/config**:
  - `root` has a hash (`$1$...`, MD5-crypt style), most system accounts are locked (`*`), `Debian-exim` is disabled (`!`).
  - Consistent aging tuple pattern `:12977:0:99999:7:::` for non-root entries.
- **Dependencies**: Username set must match `/etc/passwd`; aging defaults conceptually align with `login.defs`.
- **Integration role**: Supports user-management code paths that create/modify shadow entries during account operations in test.
- **Risks**:
  - Legacy hash format for root may be irrelevant to `useradd` but could matter if test harness performs auth-related validation.
  - Any username mismatch with `passwd` can short-circuit expected failure mode.
- **Study notes**: Watch for whether failure leaves partial writes (e.g., `passwd` changed but `shadow` unchanged), which indicates transactional weakness in the tested path.

