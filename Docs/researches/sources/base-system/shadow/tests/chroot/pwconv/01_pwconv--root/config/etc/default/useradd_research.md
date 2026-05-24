# Research: sources/base-system/shadow/tests/chroot/pwconv/01_pwconv--root/config/etc/default/useradd

Source group: `group-004736-cc57abb36447`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chroot/pwconv/01_pwconv--root/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s chrooted `pwconv` test scenario, providing a custom `/etc/default/useradd` to control default account-creation behavior during test execution.

### Important symbols / configuration
- `SHELL=/bin/foobar`: sets default login shell to a deliberately unusual value.
- `GROUP=10`: default group ID when `useradd -n` is used.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: disables account 12 days after password expiry.
- `EXPIRE=2007-12-02`: default account expiration date (fixed historical date).
- Commented options:
  - `SKEL=/etc/skel` (skeleton files source)
  - `CREATE_MAIL_SPOOL=yes` (mail spool creation toggle)

### Dependencies
- Consumed by `useradd(8)` behavior in the test root.
- Relevant to tests that involve account metadata generated before/around `pwconv`.
- Depends on test chroot layout containing this path as `/etc/default/useradd`.

### Integration role
Acts as deterministic input data for account defaults in the `pwconv` chroot test tree. It helps validate that downstream passwd/shadow conversion logic is robust against non-default useradd policy values.

### Risks / edge cases
- `SHELL=/bin/foobar` may not exist; account creation/login checks can fail if tests assume valid shells.
- `EXPIRE=2007-12-02` is long expired; can force immediate expiry-related behavior and brittle assertions.
- `GROUP=10` is distro/environment-sensitive if GID mappings differ.
- `HOME=/tmp` may interact badly with cleanup or permission assumptions in tests.

### Study notes
- This file is test data, not production policy.
- For debugging failures, compare test expectations against these explicit defaults first.
- Pay special attention to options that are only active under certain `useradd` flags (`-n`, `-g`).

