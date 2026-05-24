# Research: sources/base-system/shadow/tests/usertools/usermod/21_usermod_rename_user_no_gshadow_file/config/etc/default/useradd

Source group: `group-008096-20ae39dbba59`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/21_usermod_rename_user_no_gshadow_file/config/etc/default/useradd`

### Purpose
Test fixture for `useradd` defaults used in the `usermod` test case `21_usermod_rename_user_no_gshadow_file`. It provides a controlled `/etc/default/useradd` so behavior is deterministic during account operations in the test environment.

### Important symbols / configuration
- `SHELL=/bin/foobar`: nonstandard shell path, likely intentional to verify defaults are read as data (not validated here) and to avoid relying on host defaults.
- `GROUP=10`: default primary group id when `-n` behavior applies.
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: account disable grace days after password expiration.
- `EXPIRE=2007-12-02`: fixed default account expiration date (historical/expired value, useful for deterministic assertions).
- Commented options:
  - `SKEL` (skeleton directory)
  - `CREATE_MAIL_SPOOL` (mail spool creation behavior)

### Dependencies
- Parsed by shadow `useradd(8)` logic (and any test helper invoking it).
- Semantics depend on shadow config parsing and date handling.
- Interacts with the test’s synthetic `/etc` tree rather than system-global config.

### Integration role
- Part of a per-test config bundle under `tests/usertools/usermod/.../config/etc/default/`.
- Supports repository test isolation: user/group/account attribute defaults are pinned so `usermod` rename behavior can be tested without host-specific drift (especially in a scenario where `gshadow` is absent).

### Risks
- Expired `EXPIRE` date could cause surprising account state if reused outside intended test context.
- Nonexistent shell (`/bin/foobar`) could break login-related checks if a test unexpectedly executes shell-dependent flows.
- `GROUP=10` assumes group-id meaning in the fixture environment; unsafe if treated as production-like config.

### Study notes
- Confirm in adjacent test scripts whether `useradd` is actually invoked before `usermod`, and which fields are asserted.
- Check whether parser acceptance vs. semantic validation is what this case is targeting (especially `SHELL` and `EXPIRE`).
- Compare with sibling test fixtures to identify which defaults are intentionally varied for edge-case coverage.

