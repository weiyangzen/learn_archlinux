# Research: sources/base-system/shadow/tests/grouptools/groupadd/23_groupadd_no_groups/config/etc/default/useradd

Source group: `group-006100-6c55987638d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/23_groupadd_no_groups/config/etc/default/useradd`

### Purpose
Test fixture for `/etc/default/useradd` used in a Shadow test scenario. It defines non-default account-creation defaults so test behavior is deterministic and can exercise edge conditions.

### Important symbols / configuration
- `SHELL=/bin/foobar`: default login shell (intentionally unusual/possibly invalid for testing).
- `GROUP=10`: fallback primary group when `useradd -n` is used.
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: days after password expiration before disabling account.
- `EXPIRE=2007-12-02`: default account expiry date.
- Commented options:
  - `SKEL` (skeleton files directory)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

### Dependencies
- Consumed by Shadow `useradd(8)` behavior (KEY=VALUE defaults file format).
- Depends on test harness providing this file at the expected path (`config/etc/default/useradd`) during execution.

### Integration role
Although located under a `groupadd` test path, this file is part of the broader test environment configuration and can influence user/group-related command behavior in that scenario. It helps isolate and reproduce expected defaults.

### Risks / caveats
- Values are test-oriented, not production-safe (`/bin/foobar`, old `EXPIRE` date, `HOME=/tmp`).
- If accidentally reused outside isolated tests, could cause account creation failures or surprising account policy outcomes.
- Semantics of `GROUP` only apply under specific flags (`-n`), so test intent can be misread without command-level context.

### Study notes
- Treat this as fixture data, not distro baseline guidance.
- To fully validate impact, pair with the test script/command invocation for `23_groupadd_no_groups` and confirm which `useradd` code paths are actually exercised.

