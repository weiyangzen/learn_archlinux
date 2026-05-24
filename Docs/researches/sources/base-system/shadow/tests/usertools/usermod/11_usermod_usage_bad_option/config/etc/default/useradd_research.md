# Research: sources/base-system/shadow/tests/usertools/usermod/11_usermod_usage_bad_option/config/etc/default/useradd

Source group: `group-008055-78091437641d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/11_usermod_usage_bad_option/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s `usermod` test case `11_usermod_usage_bad_option`.  
It provides a controlled `/etc/default/useradd` with non-default values so test behavior is deterministic and can detect unintended option/config interactions.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally unusual default shell value.
- `GROUP=10`: default primary group when `useradd -n` logic applies.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: days after password expiry before disable.
- `EXPIRE=2007-12-02`: default account expiry date.
- Commented optional knobs:
  - `SKEL` (skeleton files dir)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

### Dependencies
- Consumed by Shadow user-management tooling that reads `/etc/default/useradd` (especially `useradd`; indirectly relevant for tests touching account defaults).
- Parsed as shell-style `KEY=VALUE` config; comments and disabled settings are part of fixture semantics.

### Integration role
- Lives under a test-specific `config/etc/default/useradd`, indicating isolated test environment injection rather than host config.
- Supports negative/usage-path testing (`bad_option`) by ensuring baseline defaults are explicit and reproducible.

### Risks / edge cases
- `SHELL=/bin/foobar` may be invalid on real systems; safe only in isolated tests.
- Historical date `EXPIRE=2007-12-02` can force immediate-expiry behavior if code path uses this value unexpectedly.
- If test harness accidentally leaks this file into non-test runtime, account creation behavior would be incorrect.

### Study notes
- When analyzing related test results, verify whether `usermod` should read this file directly or whether only `useradd` defaults are expected to influence setup state.
- Compare with neighboring test fixtures to spot which fields are intentionally perturbed for scenario coverage.

