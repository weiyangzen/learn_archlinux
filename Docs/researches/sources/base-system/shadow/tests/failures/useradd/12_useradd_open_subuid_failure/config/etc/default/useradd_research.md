# Research: sources/base-system/shadow/tests/failures/useradd/12_useradd_open_subuid_failure/config/etc/default/useradd

Source group: `group-005509-f3e956ecbba0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/useradd/12_useradd_open_subuid_failure/config/etc/default/useradd`

### Purpose
Test fixture for `useradd(8)` defaults in a failure-oriented Shadow test case (`12_useradd_open_subuid_failure`). It provides a controlled `/etc/default/useradd` input so behavior is deterministic during the test.

### Important symbols / configuration
- `SHELL=/bin/foobar`: nonstandard shell path; likely intentional to verify config loading/propagation without relying on real login shells.
- `GROUP=10`: default group used with `-n` mode.
- `HOME=/tmp`: default home base path.
- `INACTIVE=12`: inactivity lockout days after password expiry.
- `EXPIRE=2007-12-02`: fixed account expiry date (historical/static test value).
- `SKEL` and `CREATE_MAIL_SPOOL` are documented but commented out, so defaults from tool/runtime apply.

### Dependencies
- Consumed by Shadow’s `useradd` implementation via `/etc/default/useradd` semantics.
- Depends on test harness mounting/copying this file into the test rootfs/config tree.
- Indirectly interacts with account/group/subid handling paths exercised by the surrounding failure test.

### Integration role
This file is part of a per-test configuration bundle under `tests/failures/.../config/etc/default/`, isolating defaults from host state so the failure scenario is reproducible.

### Risks / pitfalls
- Invalid shell path may trigger additional warnings/errors that can mask the targeted failure if assertions are too broad.
- Hard-coded past `EXPIRE` date can influence account state and introduce side effects unrelated to subuid-open failure.
- Commented options (`SKEL`, mail spool) rely on upstream defaults, which may vary by build/runtime config.

### Study notes
- When analyzing test results, separate failures caused by default-account policy (`SHELL`, `EXPIRE`, `INACTIVE`) from the intended subuid file-open failure path.
- Compare with neighboring `useradd` failure fixtures to identify which knobs are unique to this case versus shared baseline defaults.

