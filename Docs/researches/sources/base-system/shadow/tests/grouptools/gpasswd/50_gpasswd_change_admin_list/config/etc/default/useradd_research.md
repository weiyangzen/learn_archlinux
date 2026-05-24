# Research: sources/base-system/shadow/tests/grouptools/gpasswd/50_gpasswd_change_admin_list/config/etc/default/useradd

Source group: `group-005936-9e639e972e33`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/grouptools/gpasswd/50_gpasswd_change_admin_list/config/etc/default/useradd`

- **Purpose**: Test fixture for `useradd` defaults used during the `gpasswd` grouptools test scenario (`50_gpasswd_change_admin_list`). It provides deterministic account-creation defaults inside the test config tree.
- **Important symbols / configuration**:
  - `SHELL=/bin/foobar`: deliberately nonstandard shell path.
  - `GROUP=10`: fixed default primary group when `useradd -n` is used.
  - `HOME=/tmp`: default home base directory.
  - `INACTIVE=12`: disables account 12 days after password expiry.
  - `EXPIRE=2007-12-02`: hardcoded account expiry date (historical/past).
  - `SKEL` and `CREATE_MAIL_SPOOL` are present as commented options, documenting optional behavior not enabled here.
- **Dependencies**: Parsed by `useradd(8)` behavior in shadow utilities; semantics depend on shadow’s default-file parser and test harness wiring that points tools at this `config/etc/default/useradd`.
- **Integration role**: Supplies controlled defaults that can influence user/group state setup before or during `gpasswd` admin-list change tests, helping validate behavior under non-default account policy inputs.
- **Risks / edge cases**:
  - Past `EXPIRE` date can create immediately expired accounts, potentially masking unrelated failures.
  - Invalid shell (`/bin/foobar`) may break login-related assumptions if any test step expects executable shells.
  - `HOME=/tmp` can cause shared-path side effects across test users if isolation is weak.
  - `GROUP=10` may conflict with environment expectations if group IDs differ.
- **Study notes**:
  - Verify how the test harness injects this file (global `/etc/default/useradd` replacement vs tool-specific path override).
  - Trace whether `useradd -n` is actually used in this test; `GROUP` only matters in that mode.
  - Check whether account expiry/shell validity is part of intended assertions or just noise for coverage.

