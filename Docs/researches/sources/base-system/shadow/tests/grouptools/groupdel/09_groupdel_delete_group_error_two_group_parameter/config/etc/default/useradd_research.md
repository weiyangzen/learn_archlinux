# Research: sources/base-system/shadow/tests/grouptools/groupdel/09_groupdel_delete_group_error_two_group_parameter/config/etc/default/useradd

Source group: `group-006151-c5e319f8d398`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/groupdel/09_groupdel_delete_group_error_two_group_parameter/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` used by a `shadow` grouptools test scenario.
- Provides deterministic `useradd(8)` defaults inside the test environment, not host defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell value (likely sentinel/edge-case data).
- `GROUP=10`: default primary group when relevant flags are used.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: inactive-day lockout policy.
- `EXPIRE=2007-12-02`: fixed default account expiry date.
- Commented knobs: `SKEL`, `CREATE_MAIL_SPOOL`.

**Dependencies**
- Consumed by `useradd(8)` behavior in the test root.
- Indirect dependency on test harness logic that stages `config/etc/default/useradd` into a disposable filesystem.

**Integration role**
- In a `groupdel` error test, this file likely supports setup/auxiliary account creation rather than `groupdel` itself.
- Acts as baseline policy/config so account/group setup paths are reproducible during test execution.

**Risks**
- `SHELL=/bin/foobar` may fail if any test step requires an existing shell path.
- Historic `EXPIRE` date can force immediate-expired accounts if account creation semantics are exercised.
- `GROUP=10` embeds distro-style numeric assumptions that may not match all test environments unless fully isolated.

**Study notes**
- Verify where this fixture is copied/mounted in the test harness and whether `useradd` is actually invoked in this case.
- Check whether failures in this `groupdel` case are expected from argument parsing only; if so, this file may be inert but still part of shared test scaffolding.

