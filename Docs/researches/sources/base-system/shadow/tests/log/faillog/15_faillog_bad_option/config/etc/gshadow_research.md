# Research: sources/base-system/shadow/tests/log/faillog/15_faillog_bad_option/config/etc/gshadow

Source group: `group-006353-76420845f960`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/faillog/15_faillog_bad_option/config/etc/group`
- **Purpose**: Test fixture for group database used by the `faillog` bad-option test case.
- **Important symbols/config**:
  - Standard `/etc/group` format: `group_name:password_placeholder:GID:members`.
  - Mostly system groups with low GIDs; includes `users` (100), `nogroup` (65534), and service groups like `crontab` (101), `Debian-exim` (102).
  - Member lists are empty for all entries.
- **Dependencies**:
  - GIDs must align with `/etc/passwd` primary GID field.
  - Group names should align with `/etc/gshadow`.
- **Integration role**:
  - Provides deterministic group-resolution behavior during `faillog` execution in isolated test config.
- **Risks**:
  - If passwd/gshadow drift from this file, tests may fail for the wrong reason (identity DB mismatch vs option parsing).
- **Study notes**:
  - Check consistency of every referenced GID/name across `group`, `gshadow`, and `passwd`.

### FILE: `sources/base-system/shadow/tests/log/faillog/15_faillog_bad_option/config/etc/gshadow`
- **Purpose**: Secure group database fixture paired with `group` for the same test environment.
- **Important symbols/config**:
  - `/etc/gshadow` format: `group_name:encrypted_or_lock:admins:members`.
  - Most entries use `*` (locked/no usable group password); `crontab` and `Debian-exim` use `x`.
  - Admin/member lists are empty.
- **Dependencies**:
  - One-to-one name alignment with `/etc/group`.
- **Integration role**:
  - Ensures NSS/group tools see a complete secure-group dataset while testing `faillog` CLI behavior.
- **Risks**:
  - Mixed lock markers (`*` vs `x`) can affect auth/group-password semantics in other tests if reused.
- **Study notes**:
  - Confirm intended meaning of `x` vs `*` in this test suite conventions.

### FILE: `sources/base-system/shadow/tests/log/faillog/15_faillog_bad_option/config/etc/passwd`
- **Purpose**: User account fixture for the `faillog` bad-option scenario.
- **Important symbols/config**:
  - `/etc/passwd` format: `user:x:UID:GID:gecos:home:shell`.
  - Includes `root` and common Debian-style system/service accounts (`daemon`, `www-data`, `Debian-exim`, etc.).
  - Non-login/service shells present (`/bin/false` for `Debian-exim`).
- **Dependencies**:
  - UID/GID mapping must match `group`.
  - Account names must exist in `shadow`.
- **Integration role**:
  - Supplies account namespace for faillog lookup/iteration paths even when testing invalid options.
- **Risks**:
  - Missing users often seen in modern systems may hide behavior tied to unknown-account handling.
- **Study notes**:
  - Validate every passwd user has a corresponding shadow entry; check service account shell choices if behavior differs by login capability.

### FILE: `sources/base-system/shadow/tests/log/faillog/15_faillog_bad_option/config/etc/shadow`
- **Purpose**: Password-aging/authentication fixture backing `passwd` entries for the same test case.
- **Important symbols/config**:
  - `/etc/shadow` format: `user:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an MD5-style hash (`$1$...`), most system users are locked with `*`, `Debian-exim` is `!`.
  - Aging fields are set (`min=0`, `max=99999`, `warn=7`) for all listed accounts.
- **Dependencies**:
  - Username alignment with `/etc/passwd`.
- **Integration role**:
  - Provides complete auth metadata so `faillog` runs in a realistic account DB context while option parsing/error paths are tested.
- **Risks**:
  - Legacy hash style for `root` may be intentional but can become a portability/security concern if copied outside tests.
  - Different lock markers (`*` vs `!`) may trigger different semantics in some tools.
- **Study notes**:
  - Confirm this case is parser-focused (bad CLI option), not credential-policy-focused, so these values are fixture realism rather than assertion targets.

