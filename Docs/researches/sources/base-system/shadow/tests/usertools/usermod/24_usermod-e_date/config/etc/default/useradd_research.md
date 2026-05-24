# Research: sources/base-system/shadow/tests/usertools/usermod/24_usermod-e_date/config/etc/default/useradd

Source group: `group-008108-1a5d9767c4c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/24_usermod-e_date/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s user tools: a synthetic `/etc/default/useradd` used by the `usermod` test case `24_usermod-e_date`. It defines deterministic account defaults so date/expiry behavior can be validated reproducibly.

### Important symbols / configuration
- `SHELL=/bin/foobar`: nonstandard shell value to verify tooling reads config literally.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default home base directory for new users.
- `INACTIVE=12`: disables account 12 days after password expiry.
- `EXPIRE=2007-12-02`: default account expiration date in `YYYY-MM-DD` format.
- Commented optional knobs:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

### Dependencies
- Parsed by Shadow utilities (`useradd`, and indirectly relevant to `usermod` test setup).
- Semantics tied to `useradd(8)` defaults behavior and account aging fields.

### Integration role
- Lives under a test-local `config/etc/default/` tree, implying isolated test environment rather than host config.
- Provides baseline user/account defaults likely used when creating a test user before `usermod -e` operations are asserted.

### Risks / edge cases
- Hardcoded historical `EXPIRE` date can produce immediately expired accounts; useful for tests but fragile if assertions assume “future” expiry.
- Nonexistent shell path (`/bin/foobar`) is intentional for parser/behavior testing but could break tests if execution/login is attempted.
- Behavior may vary if tests rely on distro-specific group conventions beyond this explicit override.

### Study notes
- In this test family, distinguish defaults coming from `/etc/default/useradd` vs explicit CLI flags to avoid misattributing outcomes.
- Track which tool invocation (`useradd` setup vs `usermod -e` mutation) is responsible for final expiry fields.

