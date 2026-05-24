# Research: sources/base-system/shadow/tests/failures/newusers/06_newusers_rename_shadow_failure/config/etc/login.defs

Source group: `group-005392-792281d08ba0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/newusers/06_newusers_rename_shadow_failure/config/etc/group`
- **Purpose:** Fixture `/etc/group` for a failure-path `newusers` test case (inferred from directory name).
- **Important symbols/config:** Standard system groups (`root`, `daemon`, `sudo`, etc.), plus `foo:x:1000:` as a non-system group at the `UID/GID_MIN` boundary region.
- **Dependencies:** Must stay name-aligned with [`gshadow`](sources/base-system/shadow/tests/failures/newusers/06_newusers_rename_shadow_failure/config/etc/gshadow); GIDs are referenced by primary/supplementary memberships from [`passwd`](sources/base-system/shadow/tests/failures/newusers/06_newusers_rename_shadow_failure/config/etc/passwd).
- **Integration role:** Baseline group DB used while exercising `newusers` update/rollback behavior when another account DB write step fails.
- **Risks:** Group/gshadow divergence, duplicate GID introduction, or unintended edits to `foo` can change test semantics.
- **Study notes:** Pay attention to whether test assertions require strict preservation of preexisting groups after failure.

### FILE: `sources/base-system/shadow/tests/failures/newusers/06_newusers_rename_shadow_failure/config/etc/gshadow`
- **Purpose:** Fixture `/etc/gshadow` companion to `group`.
- **Important symbols/config:** One entry per group; most passwords locked with `*`; `crontab` and `Debian-exim` use `x`; empty admin/member fields throughout.
- **Dependencies:** Must remain 1:1 with [`group`](sources/base-system/shadow/tests/failures/newusers/06_newusers_rename_shadow_failure/config/etc/group) group names.
- **Integration role:** Lets test verify shadow-group side effects are consistent (or rolled back) around `newusers` failure handling.
- **Risks:** Missing/extra entries vs `group` can trigger parse/consistency errors unrelated to target failure path.
- **Study notes:** In this fixture, membership logic is intentionally simple (mostly empty), so failures are likely focused on file operation atomicity, not group membership parsing.

### FILE: `sources/base-system/shadow/tests/failures/newusers/06_newusers_rename_shadow_failure/config/etc/login.defs`
- **Purpose:** Shadow suite runtime policy file controlling defaults for account tools.
- **Important symbols/config:**  
  - ID ranges: `UID_MIN 1000`, `UID_MAX 60000`, `GID_MIN 100`, `GID_MAX 60000`  
  - Password aging: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`  
  - Behavior toggles: `USERGROUPS_ENAB yes`, `DEFAULT_HOME yes`, logging/TTY defaults.
- **Dependencies:** Read by `newusers`/`useradd`-family tools; interacts with PAM behavior (many settings noted as PAM-obsoleted in comments).
- **Integration role:** Stabilizes deterministic account creation defaults for this test environment.
- **Risks:** Distro-specific defaults and PAM-overridden knobs can make expectations drift if tests assume direct `login.defs` control.
- **Study notes:** For failure tests, ID allocation and user-group auto-creation knobs are the most relevant controls.

### FILE: `sources/base-system/shadow/tests/failures/newusers/06_newusers_rename_shadow_failure/config/etc/passwd`
- **Purpose:** Fixture `/etc/passwd` baseline before `newusers` operations.
- **Important symbols/config:** System/service accounts only; no regular user entry at UID ≥1000; `Debian-exim` present with `/bin/false`; `nobody` uses UID/GID 65534.
- **Dependencies:** Username parity with [`shadow`](sources/base-system/shadow/tests/failures/newusers/06_newusers_rename_shadow_failure/config/etc/shadow); GID references must exist in [`group`](sources/base-system/shadow/tests/failures/newusers/06_newusers_rename_shadow_failure/config/etc/group).
- **Integration role:** Starting identity set used to detect whether failed `newusers` run leaves `passwd` untouched or partially modified.
- **Risks:** Any pre-test mismatch with `shadow`/`group` could fail early and mask the intended rename-failure behavior.
- **Study notes:** Absence of normal users simplifies diffing post-failure side effects.

### FILE: `sources/base-system/shadow/tests/failures/newusers/06_newusers_rename_shadow_failure/config/etc/shadow`
- **Purpose:** Fixture `/etc/shadow` password metadata for accounts in `passwd`.
- **Important symbols/config:** `root` has an MD5-style hash (`$1$...`); most accounts locked with `*`; `Debian-exim` locked with `!`; shared aging fields (`:0:99999:7` pattern).
- **Dependencies:** Must match usernames in [`passwd`](sources/base-system/shadow/tests/failures/newusers/06_newusers_rename_shadow_failure/config/etc/passwd) exactly.
- **Integration role:** Central file for this scenario (directory indicates **rename shadow failure**), likely used to validate transactional behavior when shadow rename/write fails.
- **Risks:** Username mismatch or malformed fields can cause parser errors instead of rename-path failure; old hash format is test-fixture-specific and not security guidance.
- **Study notes:** Focus review on atomic temp-file/rename logic and rollback guarantees across all four account DB files when `shadow` update fails.

