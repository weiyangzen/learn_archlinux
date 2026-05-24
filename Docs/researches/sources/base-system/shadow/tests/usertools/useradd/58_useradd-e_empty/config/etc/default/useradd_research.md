# Research: sources/base-system/shadow/tests/usertools/useradd/58_useradd-e_empty/config/etc/default/useradd

Source group: `group-007927-9d244cfbf4df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/58_useradd-e_empty/config/etc/default/useradd`

### Purpose
Test fixture for `useradd` defaults used by the Shadow test case `58_useradd-e_empty`.  
It provides a nontrivial `/etc/default/useradd` so the test can verify behavior when `-e` is passed as empty (inference from test name) against preconfigured defaults.

### Important Symbols / Configuration
- `SHELL=/bin/foobar`: intentionally unusual default shell to make default propagation easy to detect.
- `GROUP=10`: default primary group used with `-n` behavior.
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: default inactivity days after password expiry.
- `EXPIRE=2007-12-02`: explicit default account expiration date (key for `-e`-related tests).
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented options, documenting available knobs but inactive in this fixture.

### Dependencies
- Consumed by `useradd(8)` default-file parser in Shadow utilities during test execution.
- Depends on test harness wiring that mounts/uses this file as `/etc/default/useradd` for the case.
- Interacts with CLI flags (`-e`, `-n`, `-g`, etc.) that may override these defaults.

### Integration Role
Acts as deterministic input for a single behavior test in the `usertools/useradd` suite.  
Its values are intentionally “loud” so assertions can distinguish “used default” vs “overridden by CLI”.

### Risks / Edge Cases
- Hardcoded past date `EXPIRE=2007-12-02` can create brittle expectations if test logic assumes current-date-relative behavior.
- Nonexistent shell path (`/bin/foobar`) may fail if code starts validating shell existence in this scenario.
- `GROUP=10` is distro-sensitive; test must isolate from host group DB assumptions.

### Study Notes
- Confirm exact precedence rules: empty `-e` vs config `EXPIRE` vs compiled defaults.
- Check parser behavior for commented keys (`SKEL`, `CREATE_MAIL_SPOOL`) and whitespace/comment tolerance.
- Review neighboring `useradd` tests to map which defaults are expected to survive or be reset when flags are empty.

