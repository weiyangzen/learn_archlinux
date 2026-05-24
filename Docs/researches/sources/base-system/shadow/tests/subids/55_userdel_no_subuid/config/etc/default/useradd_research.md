# Research: sources/base-system/shadow/tests/subids/55_userdel_no_subuid/config/etc/default/useradd

Source group: `group-007196-dd4ee390738a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/55_userdel_no_subuid/config/etc/default/useradd`

### Purpose
Test fixture for `useradd(8)` defaults in a specific Shadow test case (`55_userdel_no_subuid`). It defines deterministic account-creation defaults so test behavior does not depend on host system settings.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; likely used to verify that defaults are read literally.
- `GROUP=10`: fixed default primary group when `useradd -n` behavior applies.
- `HOME=/tmp`: forces home base directory away from typical `/home`.
- `INACTIVE=12`: password-expiry grace period before account disablement.
- `EXPIRE=2007-12-02`: hard-coded account expiration date (already in the past).
- `SKEL` and `CREATE_MAIL_SPOOL` are commented, so those defaults are not overridden here.

### Dependencies
- Parsed by Shadow’s `useradd` default-config handling for `/etc/default/useradd`.
- Depends on test harness wiring this file into the test environment path as `/etc/default/useradd`.

### Integration role
This file is part of a test-local `/etc` tree (`config/etc/default/useradd`), so it provides controlled defaults during account operations in the subids test scenario, including flows that may precede `userdel`.

### Risks / edge cases
- `EXPIRE` in the past can cause immediate-expired accounts, which is useful for testing but hazardous if reused outside isolated tests.
- Nonexistent shell (`/bin/foobar`) could break login-related assumptions if a test unexpectedly validates executable shells.
- `GROUP=10` assumes that numeric group ID semantics are stable in the test environment.

### Study notes
- Verify in the test script how this fixture is installed (copy/chroot/env override) before execution.
- Cross-check whether assertions explicitly rely on expired account state or invalid shell side effects.
- Compare with neighboring Shadow tests to identify which fields are intentionally varied versus boilerplate.

