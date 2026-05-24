# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/11_chgpasswd_usage-s_without-c/config/etc/gshadow

Source group: `group-005684-1196e7a5a0b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for the `chgpasswd` test case `11_chgpasswd_usage-s_without-c`; provides canonical group names, GIDs, and placeholder password field (`x`).
- **Important symbols/configuration:**
  - Standard system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`, etc.) with realistic Debian-style GIDs.
  - Password field is uniformly `x`, implying group password data is expected in `gshadow`.
  - Includes `crontab` and `Debian-exim`, matching the paired `gshadow` fixture.
- **Dependencies:** Must stay consistent with `config/etc/gshadow` (same group names/order not required but membership/coverage should align) and with primary GIDs referenced in `config/etc/passwd`.
- **Integration role:** Input dataset for group DB reads during `chgpasswd` option/usage-path execution; helps ensure parsing occurs on realistic group inventory.
- **Risks:** Any mismatch with `gshadow` can shift failure mode from option-validation to DB-consistency errors, masking the intended `-s without -c` behavior.
- **Study notes:** This file is mostly structural context; key test signal is likely argument handling, not group membership semantics.

### `config/etc/gshadow`
- **Purpose:** Shadow-group counterpart for the group fixture; supplies group password/admin/member fields for `chgpasswd` processing.
- **Important symbols/configuration:**
  - Most entries use `*` in password field (non-usable/locked group password).
  - `crontab` and `Debian-exim` use `x` instead of `*`, introducing controlled variance.
  - Admin/member fields are empty (`::`) across all groups.
- **Dependencies:** Must map 1:1 by group name with `config/etc/group`; `chgpasswd` updates are expected here when shadow groups are enabled.
- **Integration role:** Critical target file for group password operations; even for a usage-error test, its presence avoids early “missing shadow group database” failures.
- **Risks:** Literal `x` in gshadow password field is unusual and could produce parser/path differences across implementations; good for robustness, but may reduce portability of expected outcomes.
- **Study notes:** This fixture appears designed to keep accounts simple while still exercising mixed password-field states.

### `config/etc/passwd`
- **Purpose:** User account fixture to make the test environment look like a complete system, including UID/GID ownership context.
- **Important symbols/configuration:**
  - Standard service users plus `foo` (`uid/gid 1000`) likely as a non-system actor.
  - Primary GIDs correspond to groups defined in `config/etc/group`.
  - Shell mix includes `/bin/sh`, `/bin/false`, `/bin/sync`.
- **Dependencies:** GID references depend on `config/etc/group`; user shadow records should normally exist in `config/etc/shadow`.
- **Integration role:** Probably ancillary for this group-password test, but may be required by shared NSS/parsing routines used by test harness/setup.
- **Risks:** `foo` exists in passwd but has no entry in provided `shadow`, which is an intentional or accidental inconsistency that could affect tests if auth/account validation is invoked.
- **Study notes:** For `chgpasswd` usage-path tests, this file is likely environmental scaffolding rather than direct assertion target.

### `config/etc/shadow`
- **Purpose:** Password-aging/auth shadow fixture for users, completing the synthetic `/etc` set.
- **Important symbols/configuration:**
  - `root` has an MD5-style hash (`$1$...`), most service users are locked (`*`), `Debian-exim` is disabled (`!`).
  - Standard aging fields (`lastchg:min:max:warn`) are populated with old epoch-day values.
  - No `foo` entry despite `foo` in passwd.
- **Dependencies:** Should correspond to `config/etc/passwd` usernames; divergence may be tolerated depending on code path.
- **Integration role:** Likely indirect in this specific `chgpasswd` case; included to avoid incomplete system-file assumptions in shared library code.
- **Risks:** Missing shadow row for `foo` can trigger unexpected errors if user DB consistency checks run before option handling.
- **Study notes:** Since test name targets `chgpasswd -s` usage without `-c`, this file mostly stabilizes environment realism rather than password policy behavior under test.

