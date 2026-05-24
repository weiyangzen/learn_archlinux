# Research: sources/base-system/shadow/tests/grouptools/groupmod/24_groupmod_change_gid_and_name_error_locked_gshadow/config/etc/login.defs

Source group: `group-006251-a481e2674581`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/24_groupmod_change_gid_and_name_error_locked_gshadow/config/etc/group`
- **Purpose:** Base group database for a `groupmod` test focused on changing both group name and GID under a gshadow-lock error scenario.
- **Important symbols/config:** Target looks like `foo:x:1000:` (custom group likely being modified). Standard system groups are present for realistic fixture density.
- **Dependencies:** Must stay in sync with `/etc/gshadow` by group name; `groupmod` also cross-checks `/etc/passwd` when GIDs change.
- **Integration role:** Primary input file for `groupmod` mutation logic; fixture likely verifies failure handling does not partially rewrite this file.
- **Risks:** If update partially applies here while gshadow update fails/locks, group/gshadow divergence can occur.
- **Study notes:** `foo` has no listed members, keeping test focused on metadata change (name/GID) rather than membership edits.

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/24_groupmod_change_gid_and_name_error_locked_gshadow/config/etc/gshadow`
- **Purpose:** Shadow group database paired to `/etc/group`, used to validate lock/error behavior during group rename/GID change.
- **Important symbols/config:** `foo:*::` exists and mirrors group name from `/etc/group`; most entries use `*`, while `crontab`/`Debian-exim` use `x`.
- **Dependencies:** Must maintain one-to-one name alignment with `/etc/group`; `groupmod` typically updates both files atomically.
- **Integration role:** Central to this case: test name indicates gshadow locking error path, so this file is the likely failure trigger/consistency checkpoint.
- **Risks:** Any non-atomic write behavior would leave `/etc/group` updated and `/etc/gshadow` stale.
- **Study notes:** Presence of target entry (`foo`) confirms rename path is exercised against both public and shadow group stores.

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/24_groupmod_change_gid_and_name_error_locked_gshadow/config/etc/login.defs`
- **Purpose:** Global shadow-tool defaults loaded by account/group utilities in test environment.
- **Important symbols/config:** `GID_MIN 100`, `GID_MAX 60000`, `UID_MIN 1000`, `UID_MAX 60000`, `USERGROUPS_ENAB yes`.
- **Dependencies:** Parsed by shadow utilities for policy/default behavior; not the primary state file for direct group rename/GID rewrite.
- **Integration role:** Provides realistic distro-like config so `groupmod` runs under normal policy context instead of minimal mocks.
- **Risks:** If tests rely on implicit defaults, distro-specific `login.defs` differences may alter behavior.
- **Study notes:** For explicit `groupmod` GID/name changes, these limits are mostly contextual rather than the main assertion surface.

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/24_groupmod_change_gid_and_name_error_locked_gshadow/config/etc/passwd`
- **Purpose:** User account database used to validate side effects when group IDs are changed.
- **Important symbols/config:** No user appears to use GID `1000` as primary group; typical system users only.
- **Dependencies:** `groupmod -g` may need to rewrite users whose primary GID matches old group GID.
- **Integration role:** Acts as “no affected primary users” fixture so the test isolates group/gshadow lock-error handling.
- **Risks:** Because no primary-GID consumers of `foo` are present, this case will not catch regressions in passwd primary-GID rewrite logic.
- **Study notes:** Good isolation fixture for atomicity/error path, but incomplete for full end-to-end GID migration behavior.

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/24_groupmod_change_gid_and_name_error_locked_gshadow/config/etc/shadow`
- **Purpose:** Password-aging/auth shadow database for users; baseline realism for the chroot-like test config.
- **Important symbols/config:** Mostly locked/system-style entries (`*`), root has hash, `Debian-exim` has `!`.
- **Dependencies:** Coupled to `/etc/passwd` by username; not directly mutated by `groupmod`.
- **Integration role:** Environmental completeness so NSS/account tooling reads a coherent `/etc` set during test execution.
- **Risks:** Minimal direct risk for this testcase; inconsistencies with `/etc/passwd` could still destabilize test harness behavior.
- **Study notes:** Not the assertion target here; included to make fixture representative and avoid unrelated lookup failures.

