# Research: sources/base-system/shadow/tests/usertools/useradd/62_useradd-p/config/etc/default/useradd

Source group: `group-007943-197a5af69a2c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/62_useradd-p/config/etc/default/useradd`

### Purpose
Test fixture for `useradd(8)` defaults in Shadow’s `useradd` test suite (`62_useradd-p`). It overrides normal system defaults to force deterministic behavior and validate how `useradd` applies `/etc/default/useradd` values.

### Important symbols / configuration
- `SHELL=/bin/foobar`: default login shell assigned when not explicitly set.
- `GROUP=10`: default primary group when `-n` is used (per comments); otherwise default flow is user-private group creation.
- `HOME=/tmp`: base/default home directory behavior.
- `INACTIVE=12`: account disable interval after password expiry.
- `EXPIRE=2007-12-02`: default account expiry date.
- `SKEL` and `CREATE_MAIL_SPOOL` are intentionally commented, leaving those behaviors to built-in/default logic.

### Dependencies
- Parsed by Shadow `useradd` implementation via default config loading for `/etc/default/useradd`.
- Semantics depend on `useradd` option interaction (`-n`, `-g`, and defaults handling).
- Uses filesystem paths and IDs that must exist or be handled by test harness (`/bin/foobar`, group `10`, `/tmp`).

### Integration role
- Provides controlled input for one test scenario under `tests/usertools/useradd/62_useradd-p`.
- Helps verify precedence between command-line flags and config defaults.
- Exercises date/inactive handling paths and default account metadata generation.

### Risks / edge cases
- `SHELL=/bin/foobar` is likely non-existent on real systems; safe in test context but unsuitable for production-like configs.
- `EXPIRE=2007-12-02` is historical; in live environments this would create immediately expired accounts, but here it likely tests parser/application behavior.
- Hardcoded `GROUP=10` is distro/environment-dependent if run outside isolated test setup.
- `HOME=/tmp` could create unsafe/shared-home behavior if accidentally reused outside tests.

### Study notes
- Comments are valuable: they document intended `useradd` behavior differences (`-n` vs default private group creation).
- This file is best read as a behavior trigger matrix, not a recommended baseline config.
- To fully interpret expected outcomes, pair with the corresponding test script/assertions in `62_useradd-p`.

