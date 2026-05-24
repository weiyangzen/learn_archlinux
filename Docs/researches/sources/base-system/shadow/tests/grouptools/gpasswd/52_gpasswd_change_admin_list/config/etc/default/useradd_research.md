# Research: sources/base-system/shadow/tests/grouptools/gpasswd/52_gpasswd_change_admin_list/config/etc/default/useradd

Source group: `group-005944-9762791f331a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/52_gpasswd_change_admin_list/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s `gpasswd` test scenario (`52_gpasswd_change_admin_list`) that supplies a custom `/etc/default/useradd` baseline. It controls default account-creation behavior during the test environment setup.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard default shell; useful to verify tooling reads config rather than assuming `/bin/sh` or `/bin/bash`.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default home root for created users.
- `INACTIVE=12`: days after password expiry before account disablement.
- `EXPIRE=2007-12-02`: default account expiry date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented documentation, not active settings.

### Dependencies
- Consumed by `useradd(8)` behavior in test runs.
- Indirectly affects any test helper/setup that creates users before exercising `gpasswd`.
- Relies on Shadow test harness placing this file at effective `/etc/default/useradd` inside the test sandbox/chroot.

### Integration role
Provides deterministic user defaults so group-admin-list changes can be tested in a controlled environment. Even though this is a `gpasswd` test path, user defaults influence fixture user accounts and therefore group membership/admin manipulation preconditions.

### Risks
- Hardcoded old `EXPIRE` date (`2007-12-02`) can produce immediately expired accounts if account aging is evaluated, potentially causing side effects unrelated to group-admin logic.
- Fake shell path (`/bin/foobar`) may break login/shell-validation paths if those are touched by setup scripts.
- `HOME=/tmp` may introduce collisions or cleanup sensitivity across tests if isolation is weak.

### Study notes
- Treat this as **test-only configuration**, not production guidance.
- When debugging flaky `gpasswd` tests, check whether account creation or aging defaults from this file are influencing preconditions.
- Validate whether test harness overrides any of these values at runtime before attributing failures directly to `gpasswd`.

