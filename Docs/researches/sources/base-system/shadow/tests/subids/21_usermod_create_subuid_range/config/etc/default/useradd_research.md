# Research: sources/base-system/shadow/tests/subids/21_usermod_create_subuid_range/config/etc/default/useradd

Source group: `group-007060-77c8cac6de9f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/21_usermod_create_subuid_range/config/etc/default/useradd`

### Purpose
Test fixture for `useradd(8)` defaults used inside a Shadow test scenario (`subids/21_usermod_create_subuid_range`). It provides deterministic account-creation defaults so the test can validate behavior without relying on host system policy.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell value; useful to prove config propagation rather than real shell validity.
- `GROUP=10`: default primary group when `-n` behavior is involved.
- `HOME=/tmp`: sets default home base path.
- `INACTIVE=12`: inactivity grace period after password expiry.
- `EXPIRE=2007-12-02`: fixed account expiry date (deliberately old/static for test determinism).
- `SKEL` and `CREATE_MAIL_SPOOL` are commented, so defaults from code/runtime remain in effect.

### Dependencies
- Consumed by Shadow utilities (primarily `useradd`, potentially related account-modification flows in the test harness).
- Depends on test environment loading this file as `/etc/default/useradd` within its fixture root.

### Integration role
Acts as controlled input data for subid/usermod test coverage. It isolates user-default policy effects so assertions in `21_usermod_create_subuid_range` can focus on behavior under known defaults.

### Risks / gotchas
- `SHELL=/bin/foobar` may fail in environments that validate shell existence strictly.
- Expiry date `2007-12-02` can cause immediate-expired-account behavior if test logic assumes active accounts.
- `HOME=/tmp` and `GROUP=10` are distro-sensitive assumptions if test accidentally leaks outside fixture isolation.

### Study notes
- Verify how the harness mounts/resolves `config/etc/default/useradd` into the runtime root.
- Cross-check test expectations around shell, expiry, and group creation (`-n` vs default user-private-group behavior).
- Confirm whether commented `SKEL`/mail-spool settings are intentionally excluded from assertions.

