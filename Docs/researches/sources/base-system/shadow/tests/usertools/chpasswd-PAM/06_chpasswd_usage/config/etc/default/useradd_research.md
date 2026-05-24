# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/06_chpasswd_usage/config/etc/default/useradd

Source group: `group-007580-f50d12ff9db5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/06_chpasswd_usage/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` used by the `shadow` test scenario `chpasswd-PAM/06_chpasswd_usage`.
- Supplies deterministic, nonstandard defaults so user/account creation behavior can be validated under controlled conditions.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: Forces an unusual default shell value, likely to verify that tooling reads config rather than assuming `/bin/sh` or `/bin/bash`.
- `GROUP=10`: Sets default primary group when `useradd -n` behavior is exercised.
- `HOME=/tmp`: Changes default home base path from typical `/home`.
- `INACTIVE=12`: Default grace period (days) after password expiry before account disable.
- `EXPIRE=2007-12-02`: Fixed default account expiration date (intentionally old for predictable test outcomes).
- Commented knobs retained for context: `SKEL`, `CREATE_MAIL_SPOOL`.

**Dependencies**
- Consumed by `useradd(8)` semantics; indirectly relevant when tests drive account setup before/around `chpasswd` + PAM flows.
- Depends on test harness mounting/using this file as the active `etc/default/useradd` in the test environment.

**Integration role**
- Acts as baseline policy input for account metadata in this test case.
- Helps verify whether password/account tools respect system defaults coming from `useradd` config during setup phases.

**Risks / gotchas**
- Values are intentionally unrealistic (`/bin/foobar`, past `EXPIRE` date, `HOME=/tmp`); unsafe for real system use.
- If this fixture leaks outside isolated test context, account creation could fail or create broken accounts.
- Date-sensitive behavior may differ if code validates expired defaults strictly vs permissively.

**Study notes**
- This file is configuration-only; behavior must be confirmed by examining the corresponding test script/assertions in `06_chpasswd_usage`.
- Key question for follow-up: which fields are asserted by the test versus present as background defaults.

