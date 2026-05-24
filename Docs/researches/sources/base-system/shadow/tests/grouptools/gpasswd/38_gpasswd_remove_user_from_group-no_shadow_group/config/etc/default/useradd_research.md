# Research: sources/base-system/shadow/tests/grouptools/gpasswd/38_gpasswd_remove_user_from_group-no_shadow_group/config/etc/default/useradd

Source group: `group-005888-7bbddaf83a01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/38_gpasswd_remove_user_from_group-no_shadow_group/config/etc/default/useradd`

### Purpose
Test fixture for `/etc/default/useradd` in a Shadow `gpasswd` test scenario (`38_gpasswd_remove_user_from_group-no_shadow_group`). It provides deterministic, nonstandard defaults so account/group tooling behavior can be validated under controlled config.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally unusual default shell to detect whether tooling reads/applies this file.
- `GROUP=10`: default primary group ID when `useradd -n` path is used.
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: inactivity lock period after password expiry.
- `EXPIRE=2007-12-02`: default account expiration date (fixed historical date, useful for predictable test outcomes).
- Commented `SKEL` and `CREATE_MAIL_SPOOL`: documents optional defaults but leaves them inactive for this case.

### Dependencies
- Consumed by `useradd(8)` logic (from Shadow suite).
- Indirectly affects `gpasswd`/group-tool tests if users/groups are created or modified during setup/teardown.
- Depends on test harness mounting/injecting this file at `etc/default/useradd` in isolated test root.

### Integration role
Acts as configuration input in the test environment to shape user creation defaults before/around group membership operations. In this `gpasswd` test family, it likely ensures user/group state is reproducible even when `/etc/gshadow`-related conditions are special (`no_shadow_group`).

### Risks
- Hardcoded past `EXPIRE` can make newly created test users immediately expired if code path uses it unexpectedly.
- Nonexistent shell path (`/bin/foobar`) can break login/shell-dependent steps if tests assume executable shell.
- `HOME=/tmp` may create collisions or permission side effects across parallel tests.
- `GROUP=10` assumes that GID exists/has expected semantics in fixture passwd/group data.

### Study notes
- Verify whether the specific test case actually invokes `useradd`; if not, this file may be inherited boilerplate.
- Cross-check companion fixture files (`passwd`, `group`, `gshadow`) to understand whether `GROUP=10` maps correctly.
- If failures are flaky, inspect whether test harness isolates `/tmp` and whether account expiry fields are asserted anywhere.

