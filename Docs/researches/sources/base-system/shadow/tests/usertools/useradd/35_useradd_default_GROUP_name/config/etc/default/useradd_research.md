# Research: sources/base-system/shadow/tests/usertools/useradd/35_useradd_default_GROUP_name/config/etc/default/useradd

Source group: `group-007835-018f0b791cd2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/35_useradd_default_GROUP_name/config/etc/default/useradd`

### Purpose
Test fixture for `useradd(8)` defaults, specifically in the `35_useradd_default_GROUP_name` scenario. It defines `/etc/default/useradd` values used to validate how `useradd` resolves default account attributes, with emphasis on `GROUP=nogroup` behavior when relevant flags are used.

### Important symbols / configuration
- `SHELL=/bin/foobar`: default login shell override (intentionally unusual for test determinism).
- `GROUP=nogroup`: key setting for this case; comments state it is used when `-n` is specified.
- `HOME=/tmp`: default base/home behavior override.
- `INACTIVE=12`: password-expiry grace period before disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are documented but commented out (not active).

### Dependencies
- Consumed by `useradd` from shadow-utils test runtime via `/etc/default/useradd`.
- Semantics depend on `useradd` option handling (`-n`, `-g`) and group existence (`nogroup`) in test environment.
- Indirectly tied to system/group database fixtures used by the test harness.

### Integration role
Acts as controlled input config for the usertools test suite. It isolates default-value resolution logic so the test can assert whether default group naming/selection follows documented behavior instead of per-user private group creation.

### Risks / edge cases
- `EXPIRE=2007-12-02` is in the past; can force immediate expiration effects and unintentionally dominate assertions if not expected by the test.
- `GROUP=nogroup` requires that group to exist in fixture data; otherwise failures may reflect fixture mismatch, not `useradd` logic.
- `SHELL=/bin/foobar` may trigger validation/path issues in environments that enforce shell existence.
- Ambiguity risk from comments: default behavior text references private group creation unless specific flags are present; tests must explicitly control flags to avoid misinterpreting outcomes.

### Study notes
- This file is intentionally non-production-like; unusual values help expose whether defaults are actually being read.
- For this test item, prioritize tracing code paths where `useradd`:
  1. loads `/etc/default/useradd`,
  2. applies `GROUP` only under documented flag conditions,
  3. falls back to user-private-group logic otherwise.

