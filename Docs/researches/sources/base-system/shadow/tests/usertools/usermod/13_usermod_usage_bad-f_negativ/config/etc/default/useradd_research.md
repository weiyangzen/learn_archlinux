# Research: sources/base-system/shadow/tests/usertools/usermod/13_usermod_usage_bad-f_negativ/config/etc/default/useradd

Source group: `group-008063-0fc5b980515f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/13_usermod_usage_bad-f_negativ/config/etc/default/useradd`

### Purpose
Test fixture for `shadow` user tools: a synthetic `/etc/default/useradd` used during a negative `usermod -f` usage test run. It defines deterministic defaults so test behavior is reproducible.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally unusual/nonstandard shell path.
- `GROUP=10`: fixed default primary group when `-n` behavior applies.
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: default inactivity days after password expiry.
- `EXPIRE=2007-12-02`: default account expiry date (ISO-like date string).
- Commented options show supported knobs: `SKEL`, `CREATE_MAIL_SPOOL`.

### Dependencies
- Parsed by Shadow account-management tooling that reads `/etc/default/useradd` semantics (`useradd` defaults; potentially shared code paths affecting related tools/tests).
- Depends on key-value parsing rules and date/integer interpretation in the test target binaries.

### Integration role
- Lives under a test-specific `config/...` tree, so it is likely staged into an isolated test environment rather than host `/etc`.
- Provides controlled baseline defaults while the negative `usermod -f` scenario validates argument/error handling.

### Risks
- If accidentally applied to a real system config, it could create unusable accounts (`/bin/foobar` shell, old `EXPIRE` date).
- Hardcoded legacy values can hide regressions if parser validation changes (especially date/number handling).

### Study notes
- This fixture is useful for tracing how tests inject config files into runtime.
- For this work item, the most relevant fields to follow in code are `INACTIVE` and parsing/validation paths, since the test name targets bad `-f` (inactive-days option).

