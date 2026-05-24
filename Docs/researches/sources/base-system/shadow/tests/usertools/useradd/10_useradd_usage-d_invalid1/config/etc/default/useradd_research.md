# Research: sources/base-system/shadow/tests/usertools/useradd/10_useradd_usage-d_invalid1/config/etc/default/useradd

Source group: `group-007735-6518d6a8be91`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/10_useradd_usage-d_invalid1/config/etc/default/useradd`

### Purpose
This file is a test fixture for `useradd(8)` defaults, placed under a specific test case (`10_useradd_usage-d_invalid1`). It provides deterministic baseline values that `useradd` will read from `/etc/default/useradd` during the test.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful for checking that parsing/propagation of defaults is handled even with unusual values.
- `GROUP=10`: default primary group ID used when `-n` behavior applies.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: days after password expiry before disabling account.
- `EXPIRE=2007-12-02`: default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented examples, not active settings.

### Dependencies
- Consumed by `useradd` logic that reads `/etc/default/useradd`.
- Semantics depend on shadow’s `useradd` option handling (especially interactions with CLI flags like `-d`, `-g`, `-n`).

### Integration role in tests
- Acts as controlled config input for this test scenario.
- Helps isolate CLI behavior from host-machine defaults by overriding them in test-local `config/etc/default/useradd`.

### Risks / edge cases
- Nonexistent shell (`/bin/foobar`) can trigger validation or downstream account usability issues, depending on what the test asserts.
- Expire date is in the past relative to modern runs, which may cause immediate-expiry behavior if the test path actually applies it.
- If tests rely on system-specific group IDs, `GROUP=10` may vary in meaning across distros.

### Study notes
- Confirm in corresponding test script whether this fixture is expected to be fully applied or only parsed.
- Check how the `usage-d_invalid1` case ties `-d` argument validation to defaults loaded from this file.
- Compare with sibling fixtures in `tests/usertools/useradd/*/config/etc/default/useradd` to identify which fields are varied per scenario.

