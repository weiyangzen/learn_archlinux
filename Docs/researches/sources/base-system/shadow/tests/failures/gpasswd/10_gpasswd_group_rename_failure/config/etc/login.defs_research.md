# Research: sources/base-system/shadow/tests/failures/gpasswd/10_gpasswd_group_rename_failure/config/etc/login.defs

Source group: `group-005251-f0461800e248`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/gpasswd/10_gpasswd_group_rename_failure/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for a `gpasswd` failure test around group rename behavior.
- **Important symbols/configuration**:
  - Standard system groups plus `foo:x:1000:`.
  - `foo` exists in group DB with GID `1000`, no listed members.
  - Mix of low system GIDs and regular-range GIDs (`100+`), aligned with typical Debian-like layout.
- **Dependencies**:
  - Must stay consistent with fixture [`gshadow`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/gpasswd/10_gpasswd_group_rename_failure/config/etc/gshadow) (same group names expected).
  - Interacts with `gpasswd`/`groupio` parsing and locking behavior.
- **Integration role**: Primary source-of-truth for group-name existence during rename attempt.
- **Risks**:
  - Any drift between `group` and `gshadow` can change failure mode (rename failure vs DB inconsistency failure).
  - `foo` being present is likely critical for reproducing this specific negative path.
- **Study notes**: Check test harness command to confirm whether failure is due to missing target, duplicate target, permission, or sync constraint.

### `sources/base-system/shadow/tests/failures/gpasswd/10_gpasswd_group_rename_failure/config/etc/gshadow`
- **Purpose**: Secure-group fixture paired with `/etc/group` for the same rename-failure scenario.
- **Important symbols/configuration**:
  - Mirrors group names from `/etc/group`, including `foo:*::`.
  - Most groups use `*` (locked/no usable password); `crontab` and `Debian-exim` use `x`.
  - Empty admin/member lists for all entries.
- **Dependencies**:
  - Must remain name-synchronized with fixture [`group`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/gpasswd/10_gpasswd_group_rename_failure/config/etc/group).
  - Used by `gpasswd` logic when updating secure group metadata.
- **Integration role**: Ensures rename path must coordinate both group DBs, enabling failure-path verification when update cannot be completed consistently.
- **Risks**:
  - Password marker differences (`*` vs `x`) may affect unrelated code paths if test broadens.
  - Name/order mismatch with `/etc/group` can trigger different errors than intended.
- **Study notes**: Verify whether expected failure asserts no partial write across `group` and `gshadow`.

### `sources/base-system/shadow/tests/failures/gpasswd/10_gpasswd_group_rename_failure/config/etc/login.defs`
- **Purpose**: Full `login.defs` fixture to provide deterministic policy defaults for shadow tools during test execution.
- **Important symbols/configuration**:
  - `GID_MIN 100`, `GID_MAX 60000`, `UID_MIN 1000`, `UID_MAX 60000`.
  - Logging/security toggles: `SYSLOG_SU_ENAB yes`, `SYSLOG_SG_ENAB yes`, `FAILLOG_ENAB yes`.
  - Environment/path defaults: `ENV_SUPATH`, `ENV_PATH`.
  - Password-aging defaults (`PASS_MAX_DAYS 99999`, etc.).
- **Dependencies**:
  - Read by shadow utilities; may influence behavior/messages even if rename test is narrow.
  - Consistency with Debian-style account files in fixture.
- **Integration role**: Provides stable runtime config context so failures are attributable to rename scenario, not missing defaults.
- **Risks**:
  - Non-minimal config increases noise; changed defaults can alter diagnostics or side effects.
  - Some options are PAM-obsoleted; harmless here but can confuse root-cause analysis.
- **Study notes**: For this specific case, prioritize options affecting group/shadow tool behavior and logging (`SYSLOG_SG_ENAB`, ID ranges).

### `sources/base-system/shadow/tests/failures/gpasswd/10_gpasswd_group_rename_failure/config/etc/passwd`
- **Purpose**: User-account fixture to complete NSS-style local DB context for the test.
- **Important symbols/configuration**:
  - System users plus `Debian-exim`; no `foo` user.
  - Shells mostly `/bin/sh`; service account `/bin/false` for `Debian-exim`.
  - UID/GID mappings align with groups for common accounts.
- **Dependencies**:
  - Parsed alongside `/etc/shadow` by shadow suite tools.
  - Indirectly relevant if `gpasswd` enforces caller/group ownership checks in harness.
- **Integration role**: Supplies realistic account namespace; avoids failures caused by missing core users.
- **Risks**:
  - Missing test-executor user in fixture could affect permission-path tests depending on harness user mapping.
  - UID/GID mismatches with `/etc/group` could produce unrelated validation errors.
- **Study notes**: Confirm whether test runs as root inside fixture; if not, identify required caller identity constraints.

### `sources/base-system/shadow/tests/failures/gpasswd/10_gpasswd_group_rename_failure/config/etc/shadow`
- **Purpose**: Password-aging/auth fixture paired with `/etc/passwd` for complete shadow environment.
- **Important symbols/configuration**:
  - `root` has hashed password; most service accounts are locked (`*`), `Debian-exim` uses `!`.
  - Uniform aging fields (`12977/12991`, min `0`, max `99999`, warn `7`).
- **Dependencies**:
  - Must stay account-name synchronized with fixture [`passwd`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/gpasswd/10_gpasswd_group_rename_failure/config/etc/passwd).
  - Used by PAM/shadow-aware tool paths if authentication checks occur.
- **Integration role**: Prevents missing-shadow-entry issues from masking the intended `gpasswd` rename-failure behavior.
- **Risks**:
  - Any name mismatch with `/etc/passwd` can cause early hard failure unrelated to rename logic.
  - Real hash material in fixture may be sensitive in other contexts (even if test-only).
- **Study notes**: This file appears mostly contextual; rename-failure core likely hinges on `group`/`gshadow` synchronization and write semantics.

