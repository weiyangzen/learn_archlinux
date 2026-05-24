# Research: sources/base-system/shadow/tests/subids/07_useradd_fill_gap_end/config/etc/default/useradd

Source group: `group-007004-010e1ed1601c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/07_useradd_fill_gap_end/config/etc/default/useradd`

### Purpose
Test fixture for `useradd` defaults in a Shadow test case (`subids/07_useradd_fill_gap_end`).  
It supplies deterministic `/etc/default/useradd` values so test behavior is controlled and not host-dependent.

### Important Symbols / Configuration
- `SHELL=/bin/foobar`: default login shell for new users (intentionally nonstandard).
- `GROUP=10`: fallback primary group only when `-n` is used.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: days after password expiry before permanent disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented options (not active).

### Dependencies
- Parsed by Shadow’s `useradd(8)` logic reading `/etc/default/useradd`.
- Behavior depends on invocation flags (`-n`, `-g`) and account creation paths in test harness.
- Indirectly interacts with filesystem expectations (`/tmp`, shell path validity) in test environment.

### Integration Role
This file is part of test-local config under `tests/.../config/etc/default/useradd`, so it likely overrides system defaults during the test run.  
It ensures `useradd` uses known defaults while validating subid-related behavior in this scenario.

### Risks / Edge Cases
- Nonexistent shell (`/bin/foobar`) may trigger failures or warnings if shell validation is enforced.
- Past `EXPIRE` date can create immediately expired accounts, affecting test outcomes.
- `GROUP=10` assumes group ID presence/semantics in test root; mismatch can cause account/group setup errors.
- `HOME=/tmp` can blur ownership/isolation if multiple tests share temp paths.

### Study Notes
- In this test, separate subid-allocation assertions from account-default side effects.
- Verify whether the harness mounts a private `/etc` and `/tmp`; otherwise host leakage may occur.
- Confirm whether expected results rely on these defaults or just tolerate them.

