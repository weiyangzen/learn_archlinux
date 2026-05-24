# Research: sources/base-system/shadow/tests/failures/userdel/11_userdel_open_gshadow_failure/config/etc/default/useradd

Source group: `group-005566-67b858e836a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/userdel/11_userdel_open_gshadow_failure/config/etc/default/useradd`

### Purpose
Test fixture for `/etc/default/useradd` used in a `shadow` failure test scenario. It provides deterministic non-default account-creation settings so test behavior is controlled and reproducible.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path (likely to exercise edge/error paths).
- `GROUP=10`: default group ID when `useradd -n` behavior applies.
- `HOME=/tmp`: default home base for new users.
- `INACTIVE=12`: disables account 12 days after password expiry.
- `EXPIRE=2007-12-02`: fixed absolute account expiry date.
- Optional/disabled knobs shown in comments:
  - `SKEL` (skeleton directory)
  - `CREATE_MAIL_SPOOL`

### Dependencies
- Consumed by `useradd(8)` logic in `shadow` tools.
- Semantics depend on system user/group DB (`/etc/passwd`, `/etc/group`) and filesystem paths (`/tmp`, shell binary path).

### Integration role
- Lives under a failure-test directory; acts as injected config input for test environment setup.
- Supports isolating behavior from host defaults by pinning values in the fixture tree.

### Risks / edge cases
- `SHELL=/bin/foobar` may break account usability if accidentally applied outside test isolation.
- `EXPIRE=2007-12-02` is always in the past on modern systems; can force immediate expiry-related behavior.
- `GROUP=10` assumes a specific group mapping; portability risk across distros/test images.
- `HOME=/tmp` can create collisions or weak isolation if multiple test users are created.

### Study notes
- Verify how the test harness mounts/copies this file into runtime `/etc/default/useradd`.
- Check whether this specific `userdel` failure case actually reads `useradd` defaults or if the fixture is shared boilerplate.
- Cross-reference parser behavior for invalid shell paths and past expiry dates to confirm intended assertions.

