# Research: sources/base-system/shadow/tests/newusers/31_create_user_error_invalid_GID/config/etc/gshadow

Source group: `group-006712-ea17443d1b5a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newusers/31_create_user_error_invalid_GID/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for `newusers` test case `31_create_user_error_invalid_GID`; defines valid group-name/GID space before the failing operation.
- **Important symbols/configuration:** Standard `name:x:GID:members` records; includes system groups plus `users:100`, `crontab:101`, `Debian-exim:102`, and `nogroup:65534`.
- **Dependencies:** Must stay aligned with `gshadow` (same group names) and with `passwd` primary GIDs for existing users.
- **Integration role:** `newusers` resolves requested primary/supplementary groups against this file; invalid GID behavior is evaluated relative to this known set.
- **Risks:** Any accidental GID/name drift from paired fixtures can turn an “invalid GID” test into a different failure mode; distro-specific group catalog may hide portability assumptions.
- **Study notes:** Verify test input uses a GID intentionally absent/invalid relative to this table; check whether failure is “unknown group,” parse error, or range error.

### FILE: `sources/base-system/shadow/tests/newusers/31_create_user_error_invalid_GID/config/etc/gshadow`
- **Purpose:** Secure-group companion fixture to `/etc/group`, used so group metadata is internally consistent during test execution.
- **Important symbols/configuration:** `name:password:admins:members` format; mostly `*` (locked/no password), with `x` for `crontab` and `Debian-exim`.
- **Dependencies:** Must contain same group names as `group`; consumed by shadow-utils group handling paths.
- **Integration role:** Prevents failures caused by missing secure-group entries, isolating the test to invalid-GID handling in `newusers`.
- **Risks:** Mismatch with `group` can trigger unrelated validation/sync errors and mask target behavior.
- **Study notes:** Confirm harness updates both group files atomically (or not at all) when simulating user creation failure.

### FILE: `sources/base-system/shadow/tests/newusers/31_create_user_error_invalid_GID/config/etc/passwd`
- **Purpose:** Baseline account database fixture for existing users before invoking `newusers`.
- **Important symbols/configuration:** `name:x:UID:GID:gecos:home:shell`; includes core system accounts and `Debian-exim` (`UID/GID 102`), `nobody` (`65534`).
- **Dependencies:** Primary GIDs should exist in `/etc/group`; each username should have corresponding `shadow` entry.
- **Integration role:** Defines pre-existing identities so test can assert no unintended account additions/changes when invalid GID is processed.
- **Risks:** If UID/GID mappings diverge from `group`, test may fail for consistency reasons unrelated to invalid GID; shell/home choices could affect side effects in broader harness logic.
- **Study notes:** Key post-condition to verify: failed `newusers` run should not append partial passwd entries.

### FILE: `sources/base-system/shadow/tests/newusers/31_create_user_error_invalid_GID/config/etc/shadow`
- **Purpose:** Password-aging/authentication fixture paired with `/etc/passwd`.
- **Important symbols/configuration:** `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; mostly locked `*`, `Debian-exim` set to `!`, root has empty hash in fixture.
- **Dependencies:** Username set should match `passwd` exactly.
- **Integration role:** Ensures account backend is complete so `newusers` error-path testing focuses on GID validation, not missing shadow records.
- **Risks:** `passwd`/`shadow` mismatch can cause account-management errors that obscure target assertion; empty root hash is test-only and unsafe outside isolated fixtures.
- **Study notes:** Validate rollback/atomicity expectations include no shadow entry creation when passwd creation is rejected for invalid GID.

