# Research: sources/base-system/shadow/tests/usertools/useradd/36_useradd_default_GROUP_invalid_GID/config/etc/gshadow

Source group: `group-007838-9fe4ff3727d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/36_useradd_default_GROUP_invalid_GID/config/etc/group`
- **Purpose**: Fixture `group` database for test case `36_useradd_default_GROUP_invalid_GID`; provides a realistic baseline of system groups and GID allocations.
- **Important symbols/configuration**:
  - Standard `/etc/group` format: `group_name:passwd_field:GID:members`.
  - Broad low-ID system groups (`0..102`) plus `nogroup` at `65534`.
  - `users:x:100:` exists, which is often a candidate default primary group in user-management flows.
- **Dependencies**:
  - Parsed by `useradd`/shadow group lookup logic (typically via libc/NSS + shadow helpers).
  - Must stay aligned with `gshadow` names for group metadata consistency.
- **Integration role**:
  - Defines valid existing group namespace so the test can isolate behavior when configured default `GROUP` is invalid (configured elsewhere).
- **Risks**:
  - If this file and `gshadow` diverge, failures may reflect fixture corruption instead of `useradd` logic.
  - Presence/absence of specific GIDs can change which error path is exercised.
- **Study notes**:
  - Verify whether the invalid `GROUP` in this test is “non-numeric”, “nonexistent numeric”, or “out-of-range”; this fixture mainly supplies lookup context.

### `sources/base-system/shadow/tests/usertools/useradd/36_useradd_default_GROUP_invalid_GID/config/etc/gshadow`
- **Purpose**: Companion secure group database fixture for the same test environment.
- **Important symbols/configuration**:
  - `/etc/gshadow` format: `group_name:passwd_field:admins:members`.
  - Most entries use `*` (locked/unused group password); `crontab` and `Debian-exim` use `x`.
- **Dependencies**:
  - Consumed by shadow tools when manipulating group security fields.
  - Coupled 1:1 by group name with `/etc/group`.
- **Integration role**:
  - Ensures group operations run in a realistic shadow-enabled environment during `useradd` execution.
- **Risks**:
  - Name mismatch with `/etc/group` can produce misleading test failures unrelated to default-group validation.
- **Study notes**:
  - No explicit admins/members set; this keeps fixture focused on existence/identity of groups, not membership edge cases.

### `sources/base-system/shadow/tests/usertools/useradd/36_useradd_default_GROUP_invalid_GID/config/etc/passwd`
- **Purpose**: Baseline account database fixture used during `useradd` test execution.
- **Important symbols/configuration**:
  - Standard `/etc/passwd` format: `user:passwd:UID:GID:GECOS:home:shell`.
  - Contains only system/service accounts plus `nobody`; no regular human users.
  - UID/GID values mirror Debian-like defaults (e.g., `www-data 33`, `Debian-exim 102`).
- **Dependencies**:
  - Read by `useradd` for UID allocation and collision checks.
  - GID references depend on entries in `/etc/group`.
  - Paired with `/etc/shadow` for password-aging/security fields.
- **Integration role**:
  - Provides stable starting state so test outcomes center on default-group validation logic.
- **Risks**:
  - If UID/GID pools differ from expectations in test code, allocator behavior (next UID/GID) may vary.
- **Study notes**:
  - Good fixture for deterministic “new user creation from system-only baseline” scenarios.

### `sources/base-system/shadow/tests/usertools/useradd/36_useradd_default_GROUP_invalid_GID/config/etc/shadow`
- **Purpose**: Secure password/aging fixture paired with `passwd` for the test chroot/config root.
- **Important symbols/configuration**:
  - `/etc/shadow` format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - Most accounts are locked (`*`), `Debian-exim` disabled (`!`), `root` has an actual hash.
  - Common aging values (`12977`, `99999`, `7`) keep account-age behavior stable.
- **Dependencies**:
  - Used by shadow utilities for account validity and password state when `useradd` updates account records.
  - Must align username set with `/etc/passwd`.
- **Integration role**:
  - Completes a realistic auth/account backend so test failures trace to group-default logic, not missing shadow state.
- **Risks**:
  - Username mismatch with `/etc/passwd` would break account operations before the targeted validation path.
  - Root hash is legacy-style fixture data; fine for tests, unsafe as real config.
- **Study notes**:
  - Password policy behavior is largely neutralized (locked service users), reducing non-target noise in this test.

