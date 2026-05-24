# Research: sources/base-system/shadow/tests/usertools/usermod/44_usermod-l_move_mailbox/config/etc/default/useradd

Source group: `group-008190-73440e8068e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/44_usermod-l_move_mailbox/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s `usermod` test case `44_usermod-l_move_mailbox`. It provides a controlled `useradd` defaults file so the test runs with deterministic account defaults (shell, group, home, aging fields) instead of host-specific settings.

### Important symbols / configuration
- `SHELL=/bin/foobar`: forces a nonstandard default shell value.
- `GROUP=10`: sets default group ID used with `useradd -n` behavior.
- `HOME=/tmp`: changes default base home directory.
- `INACTIVE=12`: password-expiry grace period before disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present only as commented examples, so they are not active in this fixture.

### Dependencies
- Parsed by Shadow tools that read `/etc/default/useradd` semantics (primarily `useradd`; indirectly relevant to `usermod` test setup).
- Depends on test harness mounting/copying this file into the test environment’s `etc/default/useradd`.
- Behavior also depends on system/user database handling in the test sandbox (passwd/group/mail-spool paths).

### Integration role
- Part of test-local config tree (`config/etc/default/useradd`) likely injected before running the mailbox-move scenario.
- Helps validate mailbox-related behavior under explicitly customized account defaults, reducing nondeterminism from distro defaults.

### Risks / edge cases
- `EXPIRE` is an old fixed date; if test logic creates users from defaults, this can yield immediately expired accounts unless expected by test design.
- `SHELL=/bin/foobar` may be intentionally invalid on many systems; useful for robustness, but could fail flows that validate shell existence.
- `GROUP=10` assumes a meaningful GID mapping in test environment; mismatch could alter expectations.
- If harness accidentally applies this outside isolated test scope, it would be unsafe for real user provisioning.

### Study notes
- For this work item, treat this file as **test data**, not production baseline.
- Cross-check the corresponding test script for which keys are actually consumed (`SHELL`, `HOME`, `EXPIRE`, mail spool behavior) versus merely present.
- Verify whether mailbox-move assertions depend on `CREATE_MAIL_SPOOL` being unset/commented.

