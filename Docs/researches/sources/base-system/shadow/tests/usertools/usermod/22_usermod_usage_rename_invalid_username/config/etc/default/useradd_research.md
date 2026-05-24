# Research: sources/base-system/shadow/tests/usertools/usermod/22_usermod_usage_rename_invalid_username/config/etc/default/useradd

Source group: `group-008100-ed12a29922dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/22_usermod_usage_rename_invalid_username/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s `usermod` test case (`22_usermod_usage_rename_invalid_username`). It supplies a non-default `/etc/default/useradd` so the test environment has deterministic account-creation defaults while validating rename/invalid-username behavior.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally unusual default shell; useful to detect whether tooling reads this file and propagates values.
- `GROUP=10`: fixed default primary group when `useradd -n` is used.
- `HOME=/tmp`: default base home directory for created users.
- `INACTIVE=12`: password inactivity lock period.
- `EXPIRE=2007-12-02`: fixed account expiration date (historical/past date).
- Commented knobs:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation policy)

### Dependencies
- Consumed by Shadow user-management utilities that read `/etc/default/useradd` (primarily `useradd`; indirectly relevant when tests involve user lifecycle state before/after `usermod`).
- Depends on test harness mounting/copying this fixture into expected path (`etc/default/useradd`) inside the test root.

### Integration role
- Provides controlled baseline defaults so behavior under test (invalid rename handling in `usermod`) is isolated from host system defaults.
- Supports reproducibility across distros/environments by avoiding reliance on host `/etc/default/useradd`.

### Risks / edge cases
- `EXPIRE` set to an old date can immediately create expired accounts; may affect downstream assertions if test accidentally depends on login/account validity.
- Nonexistent shell path (`/bin/foobar`) can trigger validation failures in flows that enforce shell existence.
- `GROUP=10` assumes group ID semantics that may differ by environment unless the test root defines group 10 consistently.
- `HOME=/tmp` can cause collisions/cleanup issues if test isolation is weak.

### Study notes
- In Shadow tests, config fixtures often encode “weird” values to make implicit defaults visible in command output/state files.
- For debugging failures, check whether the test root actually uses this file versus host defaults.
- When reading test intent, separate `usermod` rename validation from side effects introduced by account defaults (expiry/shell/group).

