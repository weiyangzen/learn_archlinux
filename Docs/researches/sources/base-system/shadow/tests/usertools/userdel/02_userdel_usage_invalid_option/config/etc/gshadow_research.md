# Research: sources/base-system/shadow/tests/usertools/userdel/02_userdel_usage_invalid_option/config/etc/gshadow

Source group: `group-007982-cc15573b57a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/userdel/02_userdel_usage_invalid_option/config/etc/group`

- **Purpose**: Static `/etc/group` fixture for a `userdel` usage-error test (`invalid option` path), providing a realistic baseline group database.
- **Important symbols/configuration**:
  - Standard Debian-like system groups (`root`, `daemon`, `sudo`, `nogroup`, etc.).
  - Group format: `name:x:GID:members`.
  - Mostly empty member lists, so no user-specific cleanup is expected.
- **Dependencies**:
  - Must align with `passwd` primary GIDs and `gshadow` group names.
  - Consumed by test harness/tools that read NSS-style flat files.
- **Integration role**:
  - Helps ensure invalid CLI option handling is tested against a normal system-like account/group context.
- **Risks**:
  - If group names/GIDs drift from `passwd`/`gshadow`, tests may fail for consistency reasons unrelated to option parsing.
- **Study notes**:
  - Useful for checking cross-file invariants: same group set in `group` and `gshadow`, matching numeric IDs used in `passwd`.

## FILE: `sources/base-system/shadow/tests/usertools/userdel/02_userdel_usage_invalid_option/config/etc/gshadow`

- **Purpose**: Companion `/etc/gshadow` fixture for group security metadata during the same `userdel` invalid-option scenario.
- **Important symbols/configuration**:
  - Format: `group:password:admins:members`.
  - Most entries use `*` (locked/unused group password).
  - `crontab` and `Debian-exim` use `x`, indicating shadowed/managed group password marker style in this fixture.
- **Dependencies**:
  - Group names must mirror `/etc/group`.
- **Integration role**:
  - Ensures tools touching group shadow data can parse a realistic file even when the command should exit at usage validation.
- **Risks**:
  - Any mismatch with `/etc/group` can introduce false negatives/positives in tests.
- **Study notes**:
  - Compare semantic markers (`*`, `x`) when auditing parser behavior in shadow utilities.

## FILE: `sources/base-system/shadow/tests/usertools/userdel/02_userdel_usage_invalid_option/config/etc/passwd`

- **Purpose**: `/etc/passwd` fixture defining system users for the test environment.
- **Important symbols/configuration**:
  - Format: `user:x:UID:GID:gecos:home:shell`.
  - Contains only system/service users plus `nobody`; no obvious regular login user target.
  - `Debian-exim` has `/bin/false`, reinforcing service-account realism.
- **Dependencies**:
  - UIDs/GIDs should match `/etc/group`; account names should exist in `/etc/shadow`.
- **Integration role**:
  - Provides canonical user records that `userdel` would normally inspect; in invalid-option testing, these act as stable background data.
- **Risks**:
  - Inconsistencies with `/etc/shadow` or group IDs can mask the intended “usage error” assertion.
- **Study notes**:
  - Good baseline for verifying whether the tested code path exits before any passwd/shadow mutation logic.

## FILE: `sources/base-system/shadow/tests/usertools/userdel/02_userdel_usage_invalid_option/config/etc/shadow`

- **Purpose**: `/etc/shadow` fixture for password-aging/auth state in the same test sandbox.
- **Important symbols/configuration**:
  - Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has a hashed password; most service users have `*` (disabled login); `Debian-exim` has `!` (locked).
  - Aging fields are populated uniformly (`0:99999:7` pattern for many entries).
- **Dependencies**:
  - Usernames must align with `/etc/passwd`.
- **Integration role**:
  - Completes the account database set so user-management code can run in a realistic environment, even when expected to fail at option parsing.
- **Risks**:
  - Divergence from `/etc/passwd` causes structural test failures unrelated to invalid-option behavior.
- **Study notes**:
  - Marker differences (`*` vs `!` vs hash) are relevant if future tests branch into auth/lock-state logic.

