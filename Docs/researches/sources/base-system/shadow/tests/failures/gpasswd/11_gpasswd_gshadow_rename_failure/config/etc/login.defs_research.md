# Research: sources/base-system/shadow/tests/failures/gpasswd/11_gpasswd_gshadow_rename_failure/config/etc/login.defs

Source group: `group-005254-94e7ef78728d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

**FILE: `sources/base-system/shadow/tests/failures/gpasswd/11_gpasswd_gshadow_rename_failure/config/etc/group`**
- Purpose: Group database fixture for a `gpasswd` failure-path test (`gshadow` rename failure scenario).
- Important symbols/configuration: Standard system groups plus `foo:x:1000:` as a non-system target group candidate; includes `crontab` and `Debian-exim` with low non-core GIDs.
- Dependencies: Must align with `gshadow` group-name set; interacts with `passwd` primary/supplementary group expectations.
- Integration role: Seed input copied into test environment so `gpasswd` can attempt group metadata updates and trigger transactional behavior.
- Risks: If group ordering/content drifts from paired `gshadow`, test may fail for wrong reason (parsing/sync mismatch instead of rename failure logic).
- Study notes: Check whether test operation targets `foo` or another mutable entry; validate whether harness asserts rollback/no partial write to `group`.

**FILE: `sources/base-system/shadow/tests/failures/gpasswd/11_gpasswd_gshadow_rename_failure/config/etc/gshadow`**
- Purpose: Secure group database fixture paired with `group` for the same failure test.
- Important symbols/configuration: Most entries use `*` (locked/no group password); `crontab` and `Debian-exim` use `x`; `foo:*::` present and structurally mutable.
- Dependencies: One-to-one name correspondence expected with `group`; consumed by `gpasswd` write path that likely uses temp-file + rename semantics.
- Integration role: Primary file under failure injection (`gshadow` rename failure), used to verify error handling/atomicity.
- Risks: Any name mismatch with `group` can produce unrelated sync errors; password-field markers (`*`, `x`) may alter branch coverage if test assumes specific auth state.
- Study notes: Confirm whether test validates filesystem-level outcome (old file retained, temp file cleanup, error code) versus content-level diff.

**FILE: `sources/base-system/shadow/tests/failures/gpasswd/11_gpasswd_gshadow_rename_failure/config/etc/login.defs`**
- Purpose: Baseline shadow-suite runtime configuration fixture for account/group tool behavior.
- Important symbols/configuration: `MAIL_DIR`, `PASS_MAX_DAYS/PASS_MIN_DAYS/PASS_WARN_AGE`, `UID_MIN/MAX`, `GID_MIN/MAX`, `USERGROUPS_ENAB yes`, logging toggles (`SYSLOG_SU_ENAB`, `SYSLOG_SG_ENAB`), and path defaults.
- Dependencies: Parsed by shadow utilities at runtime; can influence defaults and warning paths even in tests not directly about login.
- Integration role: Stabilizes execution environment so `gpasswd` test runs with deterministic defaults from a realistic Debian-style config.
- Risks: Broad, distro-like file may introduce incidental behavior differences if parser or defaults change across shadow versions.
- Study notes: For this specific failure case, most knobs are likely non-critical; key value is environment realism and avoiding missing-config fallbacks.

**FILE: `sources/base-system/shadow/tests/failures/gpasswd/11_gpasswd_gshadow_rename_failure/config/etc/passwd`**
- Purpose: User account fixture for the test environment.
- Important symbols/configuration: System users plus `Debian-exim`; no `foo` user entry; shells mostly `/bin/sh`, with service accounts and `nobody`.
- Dependencies: Couples with `shadow` by username; group IDs should correspond to entries in `group`.
- Integration role: Provides complete NSS-like account context so group operations run in a valid baseline filesystem layout.
- Risks: Absence of a user matching target group member operations could alter `gpasswd` behavior if test tries to add/remove members rather than admins/password.
- Study notes: Verify test script actions against available usernames to ensure expected error path is rename failure, not “unknown user”.

**FILE: `sources/base-system/shadow/tests/failures/gpasswd/11_gpasswd_gshadow_rename_failure/config/etc/shadow`**
- Purpose: Secure password-aging fixture paired with `passwd`.
- Important symbols/configuration: `root` has hashed password (`$1$...` MD5-style), many service accounts locked with `*`, `Debian-exim` locked with `!`; aging fields populated.
- Dependencies: Username parity with `passwd` required; parsed by shadow tools during account-related operations.
- Integration role: Completes minimal `/etc` credential set expected by shadow utilities in integration tests.
- Risks: Legacy hash format and dated aging epochs can trigger warnings in newer builds; if parser strictness changes, failures may mask target `gshadow` rename case.
- Study notes: For this `gpasswd` test, `shadow` likely supports environment validity rather than direct mutation path; still useful to confirm no auth/parser noise in logs.

