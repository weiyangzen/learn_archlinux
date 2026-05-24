# Research: sources/base-system/shadow/tests/usertools/useradd/04_useradd_usage_2_users/config/etc/default/useradd

Source group: `group-007711-fb351510911f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/04_useradd_usage_2_users/config/etc/default/useradd`

### Purpose
Test fixture for `useradd(8)` defaults used in the `04_useradd_usage_2_users` scenario. It overrides `/etc/default/useradd` values so the test can verify how `useradd` applies defaults when creating users.

### Important symbols / configuration
- `SHELL=/bin/foobar`: default login shell for new users (intentionally nonstandard-looking; likely useful for assertion visibility).
- `GROUP=10`: default primary group when `-n` is used.
- `HOME=/tmp`: base/default home directory.
- `INACTIVE=12`: days after password expiry before account disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented options (documented but inactive).

### Dependencies
- Parsed by `useradd` from shadow’s user-management tools.
- Behavior depends on test harness arranging this file at effective `/etc/default/useradd` for the test run.
- Group ID `10` and shell path semantics depend on system/user database behavior in the test environment.

### Integration role
- Provides deterministic baseline defaults for a multi-user creation test.
- Helps validate that `useradd` reads config-file defaults (instead of builtin defaults) across repeated invocations in the same test case.

### Risks / edge cases
- `EXPIRE=2007-12-02` is long in the past; can force immediate expiry-related behavior if test expects active accounts.
- `SHELL=/bin/foobar` may not exist; could fail account usability checks (or intentionally test non-validation behavior).
- `HOME=/tmp` can cause collisions/shared-path side effects when adding multiple users.
- `GROUP=10` assumes a meaningful GID exists in fixture environment.

### Study notes
- In this test family, verify whether assertions target raw account fields vs. functional login outcomes.
- Check companion test scripts for expected handling of nonexistent shell and past expiration date.
- Compare with neighboring `useradd` fixtures to see which defaults are being stress-tested versus normal-path defaults.

