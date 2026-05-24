# Research: sources/base-system/shadow/tests/subids/06_useradd_fill_gap_middle/config/etc/default/useradd

Source group: `group-007000-bc7382987995`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/06_useradd_fill_gap_middle/config/etc/default/useradd`

### Purpose
Test-scoped `useradd` defaults file used by shadow’s subids test case (`06_useradd_fill_gap_middle`) to force deterministic account-creation behavior during the scenario.

### Important symbols / configuration
- `SHELL=/bin/foobar`: overrides default login shell to a nonstandard path, useful for asserting config propagation rather than relying on system defaults.
- `GROUP=10`: default primary group when `useradd -n` is used; comments clarify normal behavior is per-user group creation unless `-n/-g` alter it.
- `HOME=/tmp`: default base home directory for new users.
- `INACTIVE=12`: password inactivity lock window after expiry.
- `EXPIRE=2007-12-02`: account default expiration date (fixed historical date for predictable test behavior).
- `SKEL` and `CREATE_MAIL_SPOOL` are intentionally commented out, leaving those features at tool/runtime defaults.

### Dependencies
- Consumed by `useradd(8)` parsing logic for `/etc/default/useradd`.
- Interacts with test harness filesystem layout under `config/etc/default/`.
- Behavior also depends on CLI flags used by the test (especially `-n`/`-g`) and shadow account/group/subid backends.

### Integration role
Provides fixture-level policy inputs so this test can isolate subid allocation behavior while holding account defaults stable and explicit.

### Risks / edge cases
- `SHELL=/bin/foobar` may fail in environments that validate shell existence strictly.
- `EXPIRE=2007-12-02` guarantees “already expired” semantics relative to modern test dates, which may trigger side effects if test assumptions drift.
- `GROUP=10` is distro-sensitive (comment says Debian `users`), so semantic meaning may differ across test hosts.
- `HOME=/tmp` can collide with host cleanup/security policies if isolation is weak.

### Study notes
- Treat this as a fixture, not production guidance.
- Pay attention to which `useradd` invocation paths actually consult each key (`GROUP` is conditional).
- Compare with neighboring test configs to see which defaults are varied specifically for subid gap-filling coverage.

