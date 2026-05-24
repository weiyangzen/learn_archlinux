# Research: sources/base-system/shadow/tests/failures/groupadd/04_groupadd_group_open_failure/config/etc/default/useradd

Source group: `group-005270-9ec15d900b19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/groupadd/04_groupadd_group_open_failure/config/etc/default/useradd`

### Purpose
Test-fixture copy of `/etc/default/useradd` used inside a **failure-path** test scenario for `shadow` (`groupadd_group_open_failure`). It provides deterministic account defaults for tools that read `useradd` defaults during test execution.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to test behavior with unusual defaults.
- `GROUP=10`: default primary group ID when `useradd -n` behavior applies.
- `HOME=/tmp`: default home directory base.
- `INACTIVE=12`: account disable delay after password expiry.
- `EXPIRE=2007-12-02`: explicit default account expiry date (historical date in this fixture).
- `SKEL` and `CREATE_MAIL_SPOOL` are present only as commented examples.

### Dependencies
- Semantics are tied to `useradd(8)` config parsing (`/etc/default/useradd` format).
- Indirectly coupled to shadow-suite test harness that mounts/uses this `config/` tree as synthetic `/etc`.

### Integration role
- Sits under a specific failure test case directory, so it likely participates in environment setup for reproducible negative testing.
- Even though the case targets `groupadd`, this file helps ensure surrounding account-default config is controlled and not inherited from host state.

### Risks
- Very old `EXPIRE` date and invalid shell path can cause surprising side effects if reused outside isolated tests.
- Assumptions about parser tolerance may differ across shadow versions; fixture may mask or trigger version-specific behavior.
- If test harness accidentally uses host `/etc/default/useradd` instead, results become non-deterministic.

### Study notes
- Verify in harness scripts exactly how `config/etc/default/useradd` is injected (chroot, env var, bind mount, etc.).
- Check whether this specific `groupadd` failure path reads `useradd` defaults directly or only relies on global `/etc` consistency.
- Compare with sibling failure fixtures to identify which fields are intentional stressors vs shared boilerplate.

