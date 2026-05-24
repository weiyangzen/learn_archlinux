# Research: sources/base-system/shadow/tests/failures/userdel/08_userdel_open_passwd_failure/config/etc/login.defs

Source group: `group-005553-8808381c2494`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/userdel/08_userdel_open_passwd_failure/config/etc/group`
- **Purpose**: Group database fixture for a `userdel` failure test case; defines baseline system groups plus target user group.
- **Important symbols/config**:
  - `foo:x:1000:` creates a primary group for the test user.
  - `x` in 2nd field indicates passwords are in `gshadow`.
  - Standard Debian-like system GIDs (`root:0`, `users:100`, `nogroup:65534`) establish realistic environment.
- **Dependencies**:
  - Must align with `passwd` (`foo` has GID `1000`) and `gshadow` (`foo` group entry).
  - Parsed by shadow tools (`userdel`, `groupdel` behavior when `USERGROUPS_ENAB` is set).
- **Integration role**: Supports checks for whether user/group cleanup is attempted or skipped when `passwd` handling fails.
- **Risks**:
  - Any UID/GID mismatch with `passwd` can turn this into a different failure mode.
  - Extra membership lists are empty, so supplementary-group cleanup paths are not exercised.
- **Study notes**: Compare expected post-failure state to ensure no unintended mutation of group files when `/etc/passwd` open fails.

### `sources/base-system/shadow/tests/failures/userdel/08_userdel_open_passwd_failure/config/etc/gshadow`
- **Purpose**: Shadow group fixture paired with `group`.
- **Important symbols/config**:
  - Most entries are `*` (locked/no usable group password).
  - `foo:!::` indicates locked group password for `foo`.
  - `crontab:x::`, `Debian-exim:x::` keep mixed realistic values.
- **Dependencies**:
  - Must be name-aligned with `group` entries.
  - Used when tools update both group databases transactionally.
- **Integration role**: Validates failure-path safety across both `group` and `gshadow`.
- **Risks**:
  - Divergence from `group` entry list may cause parser/update errors unrelated to target test.
- **Study notes**: In this failure test, confirm `gshadow` remains unchanged if `userdel` aborts early on passwd open failure.

### `sources/base-system/shadow/tests/failures/userdel/08_userdel_open_passwd_failure/config/etc/login.defs`
- **Purpose**: Global shadow-suite behavior config for the fixture runtime.
- **Important symbols/config**:
  - `MAIL_DIR /var/mail` (affects mailbox cleanup paths).
  - `USERGROUPS_ENAB yes` (can trigger user-private-group deletion logic in `userdel`).
  - `UID_MIN 1000`, `GID_MIN 100` make `foo` a normal user/group.
- **Dependencies**:
  - Read by `userdel` and related tools for policy decisions.
  - Interacts with presence/absence of user group entries in `group`/`gshadow`.
- **Integration role**: Ensures test runs under deterministic policy, especially around user-group removal.
- **Risks**:
  - If test intent is strictly passwd-open failure, policy options like `USERGROUPS_ENAB` can add side effects unless code aborts early enough.
- **Study notes**: Verify test assertions distinguish “early abort before policy actions” vs “abort after partial policy evaluation.”

### `sources/base-system/shadow/tests/failures/userdel/08_userdel_open_passwd_failure/config/etc/passwd`
- **Purpose**: Primary passwd database fixture and likely the file whose open operation is forced to fail by test harness.
- **Important symbols/config**:
  - Target account: `foo:x:1000:1000:foo:/home/foo:/bin/sh`.
  - Realistic system/service accounts included to mimic production-like file.
  - `x` in password field delegates password hash to `shadow`.
- **Dependencies**:
  - Must map to `shadow` (`foo` entry) and `group` (GID `1000`).
  - Central input for `userdel`; failure to open this file is the scenario trigger.
- **Integration role**: Core object under failure injection; determines whether `userdel` can even resolve target user.
- **Risks**:
  - If harness fails to enforce open failure, test may pass through normal deletion path.
  - Inconsistent newline/format could cause parse errors instead of open errors.
- **Study notes**: Check harness mechanics (permissions, bind-mount, fault injection) to ensure failure is specifically `open passwd` and not parse/lock failure.

### `sources/base-system/shadow/tests/failures/userdel/08_userdel_open_passwd_failure/config/etc/shadow`
- **Purpose**: Password-aging/auth database fixture corresponding to `passwd`.
- **Important symbols/config**:
  - `foo:!:...` and `Debian-exim:!` indicate locked accounts.
  - System accounts mostly `*` (non-login/service style).
  - Aging fields (`:12977:0:99999:7:::`) are uniform baseline values.
- **Dependencies**:
  - One-to-one account name consistency with `passwd`.
  - Used by `userdel` for account removal cleanup if operation proceeds.
- **Integration role**: Helps verify no `shadow` mutation occurs when passwd open fails early.
- **Risks**:
  - Missing or extra entries vs `passwd` can shift failure to consistency/lookup issues.
- **Study notes**: For this specific failure test, expected behavior is typically atomic no-op on `shadow`/`group` files when `passwd` cannot be opened.

