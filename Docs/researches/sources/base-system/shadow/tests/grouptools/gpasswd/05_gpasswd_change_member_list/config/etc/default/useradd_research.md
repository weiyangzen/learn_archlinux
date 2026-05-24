# Research: sources/base-system/shadow/tests/grouptools/gpasswd/05_gpasswd_change_member_list/config/etc/default/useradd

Source group: `group-005764-318e5cfeebf1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/05_gpasswd_change_member_list/config/etc/default/useradd`

### Purpose
Test fixture for `/etc/default/useradd` used by the `shadow` test case `gpasswd/05_gpasswd_change_member_list`.  
It defines deterministic `useradd` defaults so account/group operations in the test run against known baseline values.

### Important symbols / configuration
- `SHELL=/bin/foobar`: nonstandard shell path; likely intentional to verify config ingestion rather than real login usability.
- `GROUP=10`: default primary group ID when `useradd -n` behavior is involved.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: days after password expiry before disablement.
- `EXPIRE=2007-12-02`: fixed default account expiry date (already in the past).
- Commented optionals:
  - `SKEL=/etc/skel`
  - `CREATE_MAIL_SPOOL=yes`

### Dependencies
- Parsed by `useradd(8)` (from shadow tools), not by `gpasswd` directly.
- Effective behavior depends on test harness placing this file at `etc/default/useradd` inside the test root/chroot.
- Interacts with account/group setup steps that may precede `gpasswd` membership changes.

### Integration role in this test area
- Provides controlled defaults for any user creation done during setup.
- Helps isolate `gpasswd` member-list behavior from host system defaults.
- Ensures reproducibility across environments by pinning values that would otherwise vary by distro.

### Risks / caveats
- `SHELL=/bin/foobar` can break flows if tests unexpectedly require executable login shells.
- Past `EXPIRE` date can cause accounts to appear immediately expired, potentially affecting unrelated assertions.
- `GROUP=10` assumes a specific GID meaning; may be semantically different across distros unless fully namespaced in test root.

### Study notes
- Confirm which setup step actually invokes `useradd` in this test case.
- Check whether assertions rely on expiry/inactive semantics or only on group membership mutation.
- Review neighboring fixtures to see if these defaults are shared or case-specific.

