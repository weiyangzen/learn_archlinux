# Research: sources/base-system/shadow/tests/subids/26_usermod_add_overlapping_ranges/config/etc/default/useradd

Source group: `group-007080-98b28f0bb9ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/26_usermod_add_overlapping_ranges/config/etc/default/useradd`

### Purpose
Test fixture for `shadow` test case `26_usermod_add_overlapping_ranges`.  
It provides a controlled `/etc/default/useradd` so account-creation defaults are deterministic during test setup/execution.

### Important symbols / configuration
- `SHELL=/bin/foobar`: nonstandard default login shell.
- `GROUP=10`: default primary group when `useradd -n` behavior applies.
- `HOME=/tmp`: default home base path.
- `INACTIVE=12`: days after password expiry before account disable.
- `EXPIRE=2007-12-02`: default account expiry date.
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

### Dependencies
- Parsed by `useradd(8)` from `shadow` utilities.
- Semantics depend on system/group database state (e.g., existence of GID `10`, shell path validity).
- Used indirectly by test scripts/tools that create users under this fixture config.

### Integration role
- Lives under a test-specific `config/etc/default/` tree, indicating it is injected into an isolated test environment.
- Supports reproducibility by overriding host defaults that could otherwise affect subid/usermod-related test behavior.

### Risks / sharp edges
- `SHELL=/bin/foobar` may be intentionally invalid; if validation paths change, tests could fail for unrelated reasons.
- `EXPIRE=2007-12-02` is in the past; account expiry effects may interfere with tests if account aging is exercised.
- `GROUP=10` assumes a specific group mapping that may vary across environments.
- `HOME=/tmp` can increase collision/cleanup risk in parallel test runs.

### Study notes
- Confirm whether this case actually invokes `useradd` or only relies on pre-created users.
- Compare with neighboring test fixtures to identify which defaults are intentional for this case vs copied baseline.
- Trace where fixture injection occurs in the subids test harness to understand isolation guarantees.

