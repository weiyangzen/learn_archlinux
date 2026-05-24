# Research: sources/base-system/shadow/tests/usertools/11_usermod_move_homedir/config/etc/default/useradd

Source group: `group-007352-83e20c2170d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/11_usermod_move_homedir/config/etc/default/useradd`

### Purpose
Test fixture for Shadow `usertools` behavior, providing a controlled `/etc/default/useradd` used during `11_usermod_move_homedir`. It sets nonstandard defaults so tests can verify tooling reads and applies config-driven account defaults.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally unusual default login shell, useful for detecting whether `useradd` honors this file.
- `GROUP=10`: default primary group when `-n` is used (per comments); avoids auto-per-user-group path.
- `HOME=/tmp`: default base home directory for new users.
- `INACTIVE=12`: days after password expiry before permanent disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are commented out, so behavior should fall back to built-in/tool defaults.

### Dependencies
- Consumed by Shadow user-management utilities (`useradd`, and indirectly tests involving `usermod` setup/migration behavior).
- Depends on parser behavior for `/etc/default/useradd` key-value format and date parsing (`YYYY-MM-DD`).
- Test harness must bind/mount or stage this path so utilities read this fixture rather than host config.

### Integration role
This file is part of a test-specific config tree (`config/etc/default/...`) likely injected into an isolated test environment. In move-home-dir scenarios, it influences initial user creation state (home path, shell, expiry metadata), which then affects what `usermod` is expected to move/update.

### Risks
- `EXPIRE=2007-12-02` is always in the past, which can make created accounts immediately expired; fragile if test logic assumes login-capable accounts.
- `SHELL=/bin/foobar` may not exist in runtime image; if code validates shell existence, behavior can vary by build config.
- `HOME=/tmp` can collide across parallel tests if usernames are reused.
- Semantics around `GROUP` + `-n` are subtle and distro/tool-version sensitive.

### Study notes
- Cross-check the corresponding test script/assertions for expected effects of past `EXPIRE` and non-existent shell.
- Confirm whether this fixture is used only for `useradd` setup or also read during `usermod` operations.
- Verify isolation strategy (chroot/container/tmpdir) to ensure host `/etc/default/useradd` cannot leak into test outcomes.

