# Research: sources/base-system/shadow/tests/usertools/31_usermod-l_locked_gshadow/config/etc/default/useradd

Source group: `group-007432-0edaf820ece2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/31_usermod-l_locked_gshadow/config/etc/default/useradd`

### Purpose
Test fixture for `shadow` user tools: a custom `/etc/default/useradd` used by the `31_usermod-l_locked_gshadow` scenario.  
It provides deterministic, non-host defaults so test behavior is isolated from the real system configuration.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally unusual default shell to make default-shell usage visible in tests.
- `GROUP=10`: fixed default group when `useradd -n` is used.
- `HOME=/tmp`: test-specific default home base.
- `INACTIVE=12`: default inactivity lockout period after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiration date.
- Commented options:
  - `SKEL` (skeleton dir)
  - `CREATE_MAIL_SPOOL` (mail spool creation)

### Dependencies
- Consumed by `useradd(8)` behavior in shadow’s user-management tools/tests.
- Interacts with test harness filesystem layout under `config/etc/default/...`.
- Depends on the test environment honoring this fixture path as `/etc/default/useradd`.

### Integration role
This file is part of test input setup, not production runtime config.  
It helps validate how `usermod`/related tooling behaves when users were created under specific defaults, including potentially odd or legacy values.

### Risks / gotchas
- Extremely old `EXPIRE` date can force immediate expiry behavior if a test unexpectedly creates new accounts from these defaults.
- `SHELL=/bin/foobar` may be non-existent; tests must not assume shell path validity unless explicitly testing that case.
- `HOME=/tmp` can cause collisions or cleanup issues if tests run concurrently or leave artifacts.
- `GROUP=10` assumes group id semantics that may differ across distros unless namespace-isolated.

### Study notes
- Verify in this test case whether `useradd` is actually invoked, or whether only `usermod -l` is exercised against prebuilt accounts.
- Check how the harness mounts/applies `config/etc/default/useradd` to avoid leaking host `/etc/default/useradd`.
- Correlate this fixture with expected passwd/shadow/gshadow golden outputs for this test.

