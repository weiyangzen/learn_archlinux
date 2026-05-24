# Research: sources/base-system/shadow/tests/usertools/18_usermod_change_supplementary_groups-unknown_group/config/etc/default/useradd

Source group: `group-007380-0bd055f70af1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/18_usermod_change_supplementary_groups-unknown_group/config/etc/default/useradd`

- **Purpose**: Test fixture for `/etc/default/useradd` in a Shadow `usertools` test scenario (`18_usermod_change_supplementary_groups-unknown_group`). It defines deterministic defaults used by account-management utilities during test setup.
- **Important symbols/config**:
  - `SHELL=/bin/foobar` (intentionally nonstandard shell path).
  - `GROUP=10` (default primary group when `-n` behavior applies).
  - `HOME=/tmp` (default home base).
  - `INACTIVE=12` (days after password expiry before disable).
  - `EXPIRE=2007-12-02` (fixed historical expiry date).
  - Commented options: `SKEL`, `CREATE_MAIL_SPOOL`.
- **Dependencies**:
  - Parsed by Shadow `useradd(8)` behavior (and possibly helper flows that create test users).
  - Depends on test harness mounting this file at `etc/default/useradd` inside isolated test root.
- **Integration role**:
  - Provides controlled defaults so user/group operations in this test suite run against known policy values rather than host distro defaults.
  - In this specific `usermod` unknown-group case, likely supports environment consistency for user creation/setup steps rather than the core unknown-group validation itself.
- **Risks / edge considerations**:
  - Nonexistent shell (`/bin/foobar`) can cause failures if a path check is triggered unexpectedly.
  - Historical `EXPIRE` date may force immediate-expired-account behavior in setup paths.
  - Semantics of `/etc/default/useradd` can vary slightly across distro patches, so portability assumptions in tests may drift.
- **Study notes**:
  - Verify which setup script actually consumes this file before attributing failures to `usermod`.
  - Trace whether test assertions depend on these defaults directly or only indirectly via pre-created users/groups.

