# Research: sources/base-system/shadow/tests/usertools/13_usermod_move_homedir_file/config/etc/default/useradd

Source group: `group-007360-1450f9e62d18`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/13_usermod_move_homedir_file/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s `usertools` test case `13_usermod_move_homedir_file`.  
It overrides `/etc/default/useradd` defaults so account creation behavior is deterministic during the test setup (before `usermod` home-move checks run).

### Important Symbols / Configuration
- `SHELL=/bin/foobar`
  - Nonstandard shell path used as a controlled value to verify defaults are read from config, not host environment.
- `GROUP=10`
  - Forces default primary group when `useradd -n` is used (per inline comments).
- `HOME=/tmp`
  - Default home base directory for new accounts.
- `INACTIVE=12`
  - Account disable grace period after password expiry.
- `EXPIRE=2007-12-02`
  - Explicit default account expiration date.
- Commented knobs:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation behavior)

### Dependencies
- Parsed by `useradd(8)` from Shadow.
- Semantics depend on `useradd` option combinations (notably `-n` / `-g` behavior noted in comments).
- Consumed within test harness path-specific config injection (`.../config/etc/default/useradd`), not system-global config.

### Integration Role
- Acts as input data for integration-style user tooling tests.
- Supports reproducibility by pinning defaults that may otherwise vary by distro/CI host.
- Indirectly affects `usermod` test flow via initial account attributes (home base, shell, group, expiry metadata).

### Risks / Edge Cases
- `SHELL=/bin/foobar` may be invalid on real systems; safe in fixture context but fragile if test unexpectedly validates shell existence.
- `EXPIRE=2007-12-02` is intentionally old; could trigger account-expired behavior if test logic touches expiry-sensitive paths.
- `GROUP=10` is distro-dependent in meaning; comments mention Debian `users=100`, so numeric group assumptions are portability-sensitive.
- If harness accidentally leaks this into non-test environments, account defaults become unsafe/unexpected.

### Study Notes
- This file is primarily a deterministic config fixture, not policy guidance.
- Inline comments encode expected `useradd` behavior and are useful as executable documentation for option/default interactions.
- For deeper tracing, next step is mapping this fixture to the exact test script assertions in `13_usermod_move_homedir_file` (how `HOME` and move operations are validated).

