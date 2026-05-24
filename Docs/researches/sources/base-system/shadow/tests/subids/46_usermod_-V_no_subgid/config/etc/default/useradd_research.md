# Research: sources/base-system/shadow/tests/subids/46_usermod_-V_no_subgid/config/etc/default/useradd

Source group: `group-007160-aa2757289063`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/46_usermod_-V_no_subgid/config/etc/default/useradd`

### Purpose
Test fixture for `useradd(8)` defaults used in the `shadow` test scenario `46_usermod_-V_no_subgid`.  
It provides a controlled `/etc/default/useradd` so test behavior does not depend on host system defaults.

### Important symbols / configuration
- `SHELL=/bin/foobar`
  - Nonstandard shell value; likely a deliberate sentinel to verify config consumption.
- `GROUP=10`
  - Default group when `-n` behavior path is used (per comments).
- `HOME=/tmp`
  - Default home base path for created users.
- `INACTIVE=12`
  - Days after password expiry before account disable.
- `EXPIRE=2007-12-02`
  - Fixed absolute account expiry date (historical/past date).
- Commented options:
  - `SKEL=/etc/skel`
  - `CREATE_MAIL_SPOOL=yes`

### Dependencies
- Consumed by `useradd`/`usermod` test tooling in the `shadow` test suite.
- Semantics depend on shadow-utils parsing rules for `/etc/default/useradd`.

### Integration role
- Acts as deterministic input for a subids-focused test (`no_subgid` case).
- Helps isolate behavior under specific account-default settings while validating command behavior around `usermod -V` and subgid handling.

### Risks / edge cases
- `EXPIRE` is a past date, which can force immediate-expiry behavior and may interact with unrelated assertions if not intentionally accounted for.
- `SHELL=/bin/foobar` may trigger failures if code path validates shell existence.
- Comments document behavior assumptions; if upstream option semantics change, fixture may become misleading.

### Study notes
- Verify in adjacent test scripts which fields are actually asserted vs. incidental.
- Confirm whether this file is used directly by `useradd`, through `usermod -V`, or via a generated environment/chroot wrapper.
- Check if test intent is subid-only; if so, identify whether defaults here are noise or deliberate regression guards.

