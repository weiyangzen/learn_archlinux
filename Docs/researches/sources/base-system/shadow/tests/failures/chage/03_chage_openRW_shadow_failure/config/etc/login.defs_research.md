# Research: sources/base-system/shadow/tests/failures/chage/03_chage_openRW_shadow_failure/config/etc/login.defs

Source group: `group-005179-cac2036ef95d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/chage/03_chage_openRW_shadow_failure/config/etc/group`
- **Purpose:** Fixture `/etc/group` for a failure-mode `chage` test case; provides deterministic group namespace and GID mapping.
- **Important symbols/configuration:** Standard system groups (`root`, `daemon`, `shadow`, `tty`, etc.), `nogroup` at GID `65534`, service groups (`www-data`, `Debian-exim`), and test user group `foo:x:1000:`.
- **Dependencies:** Must stay aligned with `gshadow` group names and with `passwd` primary GIDs (notably `foo` UID/GID `1000`).
- **Integration role:** Used by shadow test harness as input state for account/group lookups while reproducing `chage` behavior under controlled config.
- **Risks:** Any name/GID drift versus `passwd`/`gshadow` can cause lookup failures unrelated to the intended `/etc/shadow` RW-open failure.
- **Study notes:** `x` in field 2 indicates group password info is expected in `gshadow`; member lists are mostly empty to minimize side effects.

### `sources/base-system/shadow/tests/failures/chage/03_chage_openRW_shadow_failure/config/etc/gshadow`
- **Purpose:** Fixture `/etc/gshadow` paired with `group`, supplying secure group-password/admin/member fields.
- **Important symbols/configuration:** Most groups use `*` (disabled/locked group password); `crontab` and `Debian-exim` use `x`; empty admin/member fields throughout; includes `foo`.
- **Dependencies:** One-to-one group-name consistency with `group`; parser behavior depends on valid four-field `name:passwd:admins:members` format.
- **Integration role:** Ensures shadow utilities see coherent group-shadow metadata during test execution.
- **Risks:** Mismatch with `group` entries can trigger parse/consistency errors and mask the target `chage` failure path.
- **Study notes:** Sparse admin/member data keeps fixture focused on file-access behavior rather than group membership logic.

### `sources/base-system/shadow/tests/failures/chage/03_chage_openRW_shadow_failure/config/etc/login.defs`
- **Purpose:** Baseline shadow suite config for account/password policy defaults and utility behavior.
- **Important symbols/configuration:**  
  `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`;  
  `UID_MIN 1000`, `GID_MIN 100`;  
  `ENV_SUPATH`, `ENV_PATH`;  
  `LOGIN_RETRIES 5`, `LOGIN_TIMEOUT 60`;  
  `USERGROUPS_ENAB yes`, `DEFAULT_HOME yes`.
- **Dependencies:** Parsed by shadow tools; some options are PAM-overridden in real systems, but still relevant in isolated tests for deterministic defaults.
- **Integration role:** Stabilizes policy/config inputs so this failure test isolates RW-open handling of `/etc/shadow`.
- **Risks:** Deprecated/obsolete keys are present (commented/documented); if parser expectations change upstream, fixture compatibility may degrade.
- **Study notes:** Heavy Debian-style commentary documents why some knobs are legacy; in this test tree it mainly serves reproducibility, not production hardening.

### `sources/base-system/shadow/tests/failures/chage/03_chage_openRW_shadow_failure/config/etc/passwd`
- **Purpose:** Fixture `/etc/passwd` account database for test identity resolution.
- **Important symbols/configuration:** System accounts plus `foo:x:1000:1000::/nonexistent:/bin/sh`; `Debian-exim` uses `/bin/false`; many service users use `/bin/sh`.
- **Dependencies:** Usernames must match `shadow`; primary GIDs must exist in `group`; `foo` is the likely mutable test subject for `chage`.
- **Integration role:** Provides non-secret account metadata while password/aging state is delegated to `shadow`.
- **Risks:** Inconsistency with `shadow` (missing user, UID/GID mismatch) can fail tests before the intended open-RW error path.
- **Study notes:** `/nonexistent` homes reduce filesystem coupling during tests.

### `sources/base-system/shadow/tests/failures/chage/03_chage_openRW_shadow_failure/config/etc/shadow`
- **Purpose:** Fixture `/etc/shadow` with password hashes/locks and aging fields; central file for `chage` operations.
- **Important symbols/configuration:** Root has an MD5-style hash (`$1$...`); most service accounts are `*`; `Debian-exim` and `foo` are `!` (locked). Aging fields are populated (`lastchg`, `min`, `max`, `warn`), commonly `12977:0:99999:7`.
- **Dependencies:** Username parity with `passwd` is mandatory; `chage` reads/writes this file, making it the direct dependency for `openRW_shadow_failure`.
- **Integration role:** Primary artifact the failure test is designed around: simulate inability to open `/etc/shadow` read-write and verify correct failure handling.
- **Risks:** Any unintended write permissions/ownership in harness setup can invalidate the negative test; malformed aging fields can redirect execution into parse errors.
- **Study notes:** `foo:!` indicates account locked but still valid for aging metadata manipulation attempts, which is useful for failure-path testing.

