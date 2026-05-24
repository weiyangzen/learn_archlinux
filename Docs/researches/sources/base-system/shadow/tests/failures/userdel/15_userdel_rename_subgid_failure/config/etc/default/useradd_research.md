# Research: sources/base-system/shadow/tests/failures/userdel/15_userdel_rename_subgid_failure/config/etc/default/useradd

Source group: `group-005582-865ee3b17c5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/failures/userdel/15_userdel_rename_subgid_failure/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s failure-case test (`userdel` / subgid rename failure scenario).  
This file provides `/etc/default/useradd` defaults so test-created users get deterministic attributes.

### Important Symbols / Configuration
- `SHELL=/bin/foobar`: nonstandard shell path, likely intentional to validate handling of unusual defaults.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default home base directory for new users.
- `INACTIVE=12`: days after password expiry before account disable.
- `EXPIRE=2007-12-02`: default account expiry date.
- Commented optional controls:
  - `SKEL` (skeleton directory copy source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

### Dependencies
- Consumed by `useradd(8)` behavior in Shadow tests.
- Indirectly depends on test harness creating/reading this path as simulated `etc/default/useradd`.
- Interacts with account/group metadata operations that `userdel` test flow later exercises.

### Integration Role
- Acts as input state for account creation phase in this failure test directory.
- Helps make the `userdel` scenario reproducible by fixing defaults instead of relying on host system config.

### Risks / Fragility
- Hardcoded historical date (`2007-12-02`) can force immediate-expiry semantics and may affect unrelated assertions if reused.
- Fake shell (`/bin/foobar`) may trigger side effects in code paths that validate shell existence.
- `HOME=/tmp` and `GROUP=10` are environment-sensitive assumptions if host/test namespaces differ.
- Commented options (`SKEL`, mail spool) mean behavior depends on tool defaults, which can vary across versions.

### Study Notes
- For debugging this test, verify whether account creation uses `-n` (to make `GROUP=10` relevant).
- Check whether failure is in `userdel` proper or in setup state produced by these defaults.
- Compare with neighboring test fixtures to see which defaults are intentionally varied for isolation.

