# Research: sources/base-system/shadow/tests/grouptools/gpasswd/49_gpasswd_change_admin_list/config/etc/default/useradd

Source group: `group-005932-4a2be2ef7c8c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/49_gpasswd_change_admin_list/config/etc/default/useradd`

### Purpose
Test fixture for `shadow` test scenario `grouptools/gpasswd/49_gpasswd_change_admin_list`.  
It provides a controlled `/etc/default/useradd` so account-creation defaults are deterministic during the test run.

### Important symbols / configuration
- `SHELL=/bin/foobar`: nonstandard shell path to force explicit default-shell behavior.
- `GROUP=10`: default primary group ID when `useradd -n` is used.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: account disable delay (days) after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented options, documenting optional defaults but inactive in this fixture.

### Dependencies
- Consumed by `useradd(8)` logic that reads `/etc/default/useradd`.
- Indirect dependency in this `gpasswd` test: user/group setup steps likely rely on `useradd` defaults before group-admin list changes are exercised.
- Depends on test harness mounting/using `config/etc/default/useradd` as the effective config in test environment.

### Integration role
- Provides deterministic account defaults so `gpasswd` behavior is tested without host-environment variance.
- Lives under test-local `config/` tree, signaling isolation from system-wide `/etc/default/useradd`.

### Risks / gotchas
- `SHELL=/bin/foobar` may be intentionally invalid; if test assumptions change, this could trigger unrelated failures.
- `EXPIRE=2007-12-02` is long in the past; can force immediate expiry semantics and affect account usability in setup.
- `HOME=/tmp` and `GROUP=10` may collide with environment expectations if isolation is incomplete.
- Commented options (`SKEL`, `CREATE_MAIL_SPOOL`) are easy to misread as active.

### Study notes
- For debugging this test, verify whether `useradd` is invoked and whether this fixture is actually loaded.
- Check whether failures are from `gpasswd` itself or from prerequisite user creation side effects caused by these defaults.
- Compare with neighboring test fixtures to see which defaults are intentionally varied vs. baseline.

