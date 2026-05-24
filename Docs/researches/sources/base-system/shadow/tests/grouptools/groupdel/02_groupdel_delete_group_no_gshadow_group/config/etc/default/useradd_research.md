# Research: sources/base-system/shadow/tests/grouptools/groupdel/02_groupdel_delete_group_no_gshadow_group/config/etc/default/useradd

Source group: `group-006123-00ae044363a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupdel/02_groupdel_delete_group_no_gshadow_group/config/etc/default/useradd`

### Purpose
Test fixture for `useradd(8)` defaults inside a Shadow `groupdel` test scenario. It provides deterministic account-creation defaults so the test environment behavior is controlled and reproducible.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally non-standard shell path; useful to verify tools read config values without assuming valid system defaults.
- `GROUP=10`: default primary group ID when `useradd -n` is used.
- `HOME=/tmp`: default base home directory for created users.
- `INACTIVE=12`: password-expiry grace period before account disable.
- `EXPIRE=2007-12-02`: default account expiration date (fixed historic date).
- Commented knobs:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

### Dependencies
- Consumed by Shadow `useradd` behavior in the test environment (`/etc/default/useradd` semantics).
- Depends on test harness placing this file at the expected path within the fixture root.
- Indirectly depends on group/user database fixtures in the same test case.

### Integration role
- Supports a `groupdel` test case by stabilizing how users/groups are created before deletion logic is exercised.
- Helps isolate group-deletion behavior from host machine defaults by overriding system-level `useradd` defaults in test config.

### Risks / edge cases
- `SHELL=/bin/foobar` may trigger failures if any test step validates shell executability rather than config parsing.
- `EXPIRE=2007-12-02` can cause accounts to be immediately expired in time-sensitive logic, potentially affecting unrelated assertions.
- `GROUP=10` assumes that GID mapping in fixture data matches expectations; mismatch can create brittle tests.
- `HOME=/tmp` may create collisions or cleanup issues if multiple tests share state.

### Study notes
- In this test family, distinguish values used for functional setup vs. intentionally “odd” values used to catch assumptions.
- Track where `useradd -n` is invoked; `GROUP=10` matters specifically for that path.
- Verify whether test assertions involve account aging/expiration, since `INACTIVE` and `EXPIRE` can silently influence outcomes.

