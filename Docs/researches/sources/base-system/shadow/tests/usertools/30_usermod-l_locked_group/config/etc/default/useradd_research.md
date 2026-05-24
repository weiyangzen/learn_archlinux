# Research: sources/base-system/shadow/tests/usertools/30_usermod-l_locked_group/config/etc/default/useradd

Source group: `group-007428-93f24f92915e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/30_usermod-l_locked_group/config/etc/default/useradd`

### Purpose
This is a **test fixture** for Shadow’s user tools tests, providing a custom `/etc/default/useradd` baseline used during `30_usermod-l_locked_group`. It controls default account-creation behavior so test outcomes are deterministic.

### Important symbols / configuration
- `SHELL=/bin/foobar`: overrides default login shell to a nonstandard path.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default home base directory for new users.
- `INACTIVE=12`: days after password expiry before account disable.
- `EXPIRE=2007-12-02`: default account expiry date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present only as commented references (not active).

### Dependencies
- Parsed by `useradd(8)` from Shadow user-management tooling.
- Behavior depends on CLI flags (`-n`, `-g`) as noted in comments.
- Test harness must mount/use this file as the effective `etc/default/useradd` in its isolated config tree.

### Integration role
- Supplies controlled defaults that can influence user/group/account metadata during setup steps preceding `usermod -L`-related assertions.
- Helps validate that lock/group behavior is robust even when defaults are unusual (custom shell, fixed group, legacy expiry).

### Risks
- `SHELL=/bin/foobar` may be intentionally invalid; if a test unexpectedly requires a real shell, it can fail for the wrong reason.
- `EXPIRE=2007-12-02` is far in the past, which can create expired accounts by default and confound unrelated checks.
- `GROUP=10` is environment-sensitive if GID mappings differ in the test sandbox.
- `HOME=/tmp` can cause shared-path side effects if test isolation is weak.

### Study notes
- Distinguish **active keys** vs commented docs; only uncommented assignments affect behavior.
- When reading failures, first check whether account state came from these defaults vs explicit test commands.
- Pay attention to code paths where `useradd` ignores defaults due to command-line overrides.

