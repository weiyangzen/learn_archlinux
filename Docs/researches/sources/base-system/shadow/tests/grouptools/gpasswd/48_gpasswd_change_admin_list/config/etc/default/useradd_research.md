# Research: sources/base-system/shadow/tests/grouptools/gpasswd/48_gpasswd_change_admin_list/config/etc/default/useradd

Source group: `group-005928-b410ad8581ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/48_gpasswd_change_admin_list/config/etc/default/useradd`

### Purpose
Fixture config for `useradd(8)` defaults inside a Shadow test scenario (`gpasswd` admin-list change case). It provides deterministic, non-host defaults so tests can run against controlled account-creation behavior.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally unusual default shell path; useful to verify config parsing/propagation rather than relying on real system shells.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: disables account 12 days after password expiry.
- `EXPIRE=2007-12-02`: fixed account expiry date (historical and deterministic).
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

### Dependencies
- Consumed by Shadow tools (`useradd`) through `/etc/default/useradd` semantics.
- Depends on test harness mounting/using this file as target config root (`config/etc/default/useradd`).
- Interacts indirectly with account/group tests that create users as setup/fixtures.

### Integration role
Although located under a `gpasswd` test tree, this file supports user/account setup defaults that can affect prerequisites for group-admin manipulation tests. It stabilizes environment assumptions across test runs.

### Risks
- `EXPIRE=2007-12-02` can immediately expire created accounts in modern dates, potentially causing brittle behavior if tests assume active accounts.
- `SHELL=/bin/foobar` may break flows that execute login shells unless tests explicitly avoid shell invocation.
- `HOME=/tmp` risks collisions/shared-state if parallel tests create overlapping homes.
- `GROUP=10` assumes group ID meaning that may differ across environments unless fully sandboxed.

### Study notes
- Confirm whether the specific `gpasswd` case actually invokes `useradd`; if not, this may be inherited fixture noise.
- Trace test setup scripts for chroot/prefix handling to verify this file is actually loaded.
- Check whether test assertions depend on account expiry/shell validity or only on group database mutations.

