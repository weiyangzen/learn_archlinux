# Research: sources/base-system/shadow/tests/usertools/useradd/02_useradd_usage_invalid_option/config/etc/default/useradd

Source group: `group-007703-c666d5c01263`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/02_useradd_usage_invalid_option/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd` defaults, placed under a usage/invalid-option test case.
- Provides a controlled `/etc/default/useradd` so test behavior is deterministic and not affected by host system defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: nonstandard shell path.
- `GROUP=10`: fixed default group ID when `-n` behavior applies.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: inactivity grace period after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiry date.
- `SKEL` and `CREATE_MAIL_SPOOL` are documented but commented out.

**Dependencies**
- Parsed by `useradd(8)` from shadow utilities when reading `/etc/default/useradd`.
- Depends on test harness layout that injects this file as the runtime config for the test.

**Integration role**
- Supports the `02_useradd_usage_invalid_option` scenario by pinning defaults while CLI option validation is exercised.
- Likely ensures invalid-option/usage-path assertions are isolated from environment-specific defaults.

**Risks / edge cases**
- If accidentally reused outside this test context, `SHELL=/bin/foobar` and historical `EXPIRE` could cause invalid account defaults.
- Fixed numeric `GROUP=10` may not map consistently across distros if used in non-test environments.

**Study notes**
- In this fixture, focus less on semantic correctness of values and more on reproducibility.
- Useful follow-up: compare with neighboring test fixtures to see which keys are varied per scenario versus held constant.

