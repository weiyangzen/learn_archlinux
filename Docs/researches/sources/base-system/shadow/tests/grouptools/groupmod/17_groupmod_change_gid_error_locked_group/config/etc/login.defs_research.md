# Research: sources/base-system/shadow/tests/grouptools/groupmod/17_groupmod_change_gid_error_locked_group/config/etc/login.defs

Source group: `group-006225-5c1d236abae9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/17_groupmod_change_gid_error_locked_group/config/etc/group`

- **Purpose:** Baseline group database fixture for a `groupmod` negative-path test (`change_gid_error_locked_group`).
- **Important symbols/config:**
  - Canonical system groups (`root`, `daemon`, `sudo`, etc.) with expected low GIDs.
  - `foo:x:1000:` is the likely test target group (non-system-range GID).
  - `nogroup:x:65534:` preserves common Debian semantics for “no group.”
- **Dependencies:** Must stay coherent with `gshadow` (same group names) and with `passwd` primary GIDs for users.
- **Integration role:** Input state loaded by the shadow test harness before invoking `groupmod`; used to validate behavior when attempting GID changes.
- **Risks:** Inconsistent edits (e.g., renaming/removing `foo`, conflicting GIDs) can turn this from a targeted failure test into a generic parse/conflict failure.
- **Study notes:** Confirm in the associated test driver which group is mutated and expected exit/error message.

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/17_groupmod_change_gid_error_locked_group/config/etc/gshadow`

- **Purpose:** Shadow-group companion fixture to `/etc/group`.
- **Important symbols/config:**
  - Most entries use `*` in password field (`group:*::`), indicating non-usable/locked-style group password state.
  - `foo:*::` exists and mirrors `/etc/group`.
  - Some entries (`crontab:x::`, `Debian-exim:x::`) differ, useful for parser/behavior coverage.
- **Dependencies:** Must contain all groups present in `/etc/group`; `groupmod` updates are expected to preserve cross-file consistency.
- **Integration role:** Enables tests to exercise code paths that require gshadow handling, not just group file mutation.
- **Risks:** If `foo` is missing/mismatched here, failures may reflect sync errors rather than the intended “locked group” error path.
- **Study notes:** Verify whether this test treats `*` as “locked group” or if “locked” refers to another mechanism in the test script.

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/17_groupmod_change_gid_error_locked_group/config/etc/login.defs`

- **Purpose:** Deterministic policy/config fixture for shadow tools during test execution.
- **Important symbols/config:**
  - `GID_MIN 100`, `GID_MAX 60000` define valid auto-allocation range.
  - `UID_MIN 1000`, `UID_MAX 60000` set user ranges.
  - Auth/log defaults (`FAILLOG_ENAB`, `SYSLOG_SU_ENAB`, `PASS_*`) reflect Debian-like baseline.
- **Dependencies:** Parsed by shadow utilities (`groupadd/groupmod/user*`) to determine defaults and policy checks.
- **Integration role:** Prevents host-dependent behavior by pinning config values inside test sandbox.
- **Risks:** Changing range/policy values can silently alter command validation branches and expected stderr/exit codes.
- **Study notes:** For GID-change tests, `GID_*` bounds are the highest-impact settings to inspect first.

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/17_groupmod_change_gid_error_locked_group/config/etc/passwd`

- **Purpose:** User account fixture providing primary-group references and normal system account population.
- **Important symbols/config:**
  - Standard service users mapped to expected GIDs.
  - No user appears to use GID `1000` (the `foo` group GID), reducing side effects when testing `foo`.
  - `Debian-exim` uses `/bin/false`, typical non-login service account.
- **Dependencies:** Must align with `/etc/group` for primary GID resolution.
- **Integration role:** Supports integrity checks during group operations (e.g., whether changing a group GID impacts user mappings).
- **Risks:** Introducing a user with primary GID `1000` could change expected behavior for `groupmod` GID transitions.
- **Study notes:** If test expectations involve “group in use,” check whether passwd is intentionally excluding that condition here.

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/17_groupmod_change_gid_error_locked_group/config/etc/shadow`

- **Purpose:** Shadow password fixture for account completeness in test chroot/sandbox.
- **Important symbols/config:**
  - `root` has a legacy MD5 hash-style entry; most system users are locked with `*`.
  - `Debian-exim:!` explicitly disabled.
  - Standard aging fields (`:0:99999:7`) are present for deterministic parsing.
- **Dependencies:** Companion to `passwd`; required by tools that validate account database consistency.
- **Integration role:** Ensures account/auth files are present so group tests run in a realistic NSS/shadow environment.
- **Risks:** Auth-field format changes can trigger parser/auth warnings unrelated to `groupmod` and obscure intended failures.
- **Study notes:** This file likely has low direct impact on GID-change logic, but high impact on fixture validity checks.

