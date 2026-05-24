# Research: sources/base-system/shadow/tests/usertools/32_usermod-u_new_UID/config/etc/default/useradd

Source group: `group-007436-54f6619a3702`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/32_usermod-u_new_UID/config/etc/default/useradd`

### Purpose
This is a test fixture for `useradd(8)` defaults inside the `32_usermod-u_new_UID` test environment. It provides deterministic account-creation defaults so test behavior is not influenced by host system policy.

### Important Symbols / Configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell to verify config parsing/use rather than relying on distro defaults.
- `GROUP=10`: default group ID when `useradd -n` is used.
- `HOME=/tmp`: default home base path for new users.
- `INACTIVE=12`: account disable delay after password expiry.
- `EXPIRE=2007-12-02`: default account expiry date (fixed historical date for deterministic behavior).
- Commented knobs:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation policy)

### Dependencies
- Parsed by Shadow’s `useradd` tooling in the test runtime.
- Semantics depend on `useradd(8)` option interactions (`-n`, `-g`, default user-group creation behavior).

### Integration Role
- Lives under test-local `config/etc/default/useradd`, indicating it is injected into an isolated test root.
- Supports a `usermod -u` scenario indirectly by controlling how prerequisite users/accounts are initially created.

### Risks / Edge Cases
- Historical `EXPIRE` date can force immediate-expired accounts; useful for tests but risky if reused outside isolated fixtures.
- Nonexistent shell path (`/bin/foobar`) may break login-related assumptions if tests accidentally execute login shell behavior.
- `GROUP=10` assumes expected group mapping in fixture environment; mismatch can cause environment-specific failures.

### Study Notes
- In Shadow tests, files under `config/etc/default/` are policy fixtures, not production recommendations.
- For debugging failures, check whether user creation code path actually reads this file versus command-line overrides.
- Validate interactions of default-group behavior with `-n`/`-g` when interpreting test outcomes.

