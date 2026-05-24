# Research: sources/base-system/shadow/tests/failures/userdel/04_userdel_passwd_rename_failure/config/etc/login.defs

Source group: `group-005536-be5f457c6324`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/userdel/04_userdel_passwd_rename_failure/config/etc/group`
- **Purpose**: Group database fixture for a `userdel` failure-path test (`passwd` rename failure scenario).
- **Important symbols/config**: Standard system groups plus `foo:x:1000:foo`; `foo` is both group name and sole member.
- **Dependencies**: Must align with `passwd` (`foo` primary GID 1000) and `gshadow` (`foo:*::foo`).
- **Integration role**: Lets the test verify whether group membership/primary-group state remains consistent when `userdel` cannot complete account file updates.
- **Risks**: If `foo` group entry or membership diverges from other fixtures, failure behavior may be misattributed to fixture inconsistency instead of rename error handling.
- **Study notes**: Presence of many baseline Debian-like groups helps mimic realistic `/etc/group` parsing paths, not just minimal test data.

### `sources/base-system/shadow/tests/failures/userdel/04_userdel_passwd_rename_failure/config/etc/gshadow`
- **Purpose**: Secure group database counterpart for the same failure test.
- **Important symbols/config**: Mostly locked group passwords (`*`), with `crontab` and `Debian-exim` using `x`; `foo:*::foo` keeps `foo` as listed member.
- **Dependencies**: Must remain synchronized with `/etc/group` group names and memberships.
- **Integration role**: Exercises `userdel` behavior across both public and shadowed group records during partial-failure conditions.
- **Risks**: Group list mismatch between `group` and `gshadow` can trigger unrelated validation/update errors that mask the target rename-failure path.
- **Study notes**: Empty admin/member fields on most entries indicate fixture emphasis is on existence/consistency, not privileged group administration.

### `sources/base-system/shadow/tests/failures/userdel/04_userdel_passwd_rename_failure/config/etc/login.defs`
- **Purpose**: Policy/config fixture consumed by shadow tools during account operations.
- **Important symbols/config**:
  - `MAIL_DIR /var/mail`
  - `UID_MIN 1000`, `GID_MIN 100`
  - `USERGROUPS_ENAB yes` (notable for user-private-group handling on deletion)
  - Password-aging defaults (`PASS_MAX_DAYS 99999`, etc.)
- **Dependencies**: Parsed by shadow utilities (`useradd/usermod/userdel` family); behavior may vary if parser defaults differ.
- **Integration role**: Provides deterministic defaults so failure-case assertions isolate rename failure, not missing config behavior.
- **Risks**: Changes to `USERGROUPS_ENAB` or deletion hooks (`USERDEL_CMD`, currently commented) can alter cleanup behavior and invalidate expected test outcomes.
- **Study notes**: File includes many PAM-obsoleted options comments; active test-relevant knobs are comparatively few.

### `sources/base-system/shadow/tests/failures/userdel/04_userdel_passwd_rename_failure/config/etc/passwd`
- **Purpose**: Primary account database fixture containing target user for deletion.
- **Important symbols/config**: `foo:x:1000:1000::/home/foo:/bin/false`; system/service users plus `nobody`.
- **Dependencies**: Must match `/etc/shadow` entry for `foo` and `/etc/group` primary group `1000`.
- **Integration role**: Central file expected to be rewritten/renamed by `userdel`; this test targets failure when that rename step fails.
- **Risks**: Any UID/GID/name mismatch with companion files can produce side effects unrelated to rename failure; shell/home choices may affect auxiliary cleanup paths if enabled.
- **Study notes**: `foo` uses non-login shell and empty gecos, keeping fixture minimal while still a valid local account record.

### `sources/base-system/shadow/tests/failures/userdel/04_userdel_passwd_rename_failure/config/etc/shadow`
- **Purpose**: Secure password-aging/authentication fixture paired with `/etc/passwd`.
- **Important symbols/config**: `foo:!:12977:0:99999:7:::` (locked password); root has a hash; service accounts mostly `*`.
- **Dependencies**: Account names must match `/etc/passwd` exactly.
- **Integration role**: Ensures deletion path includes shadow entry handling, allowing test to detect partial-update rollback/consistency when primary rename fails.
- **Risks**: If `foo` missing here, code may take a different branch (or tolerate missing shadow entry), weakening failure-path coverage.
- **Study notes**: Locked `foo` account indicates authentication state is not the subject; existence and synchronized identity records are.

