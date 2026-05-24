# Research: sources/base-system/shadow/tests/usertools/usermod/27_usermod-e_invalid1/config/etc/default/useradd

Source group: `group-008120-2f63c79e000d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/27_usermod-e_invalid1/config/etc/default/useradd`

### Purpose
This is a test fixture for Shadow’s `usermod` test case `27_usermod-e_invalid1`.  
It provides `/etc/default/useradd` defaults with intentionally unusual/edge values (notably shell and expiry-related fields) to drive deterministic behavior during the test.

### Important symbols / configuration
- `SHELL=/bin/foobar`
  - Nonstandard shell path; likely used to verify command behavior when defaults are atypical.
- `GROUP=10`
  - Default primary group ID when `-n` is used.
- `HOME=/tmp`
  - Default home base directory for created users.
- `INACTIVE=12`
  - Account disable delay after password expiry.
- `EXPIRE=2007-12-02`
  - Default account expiry date, set to an old/past date.
- Commented options:
  - `SKEL` and `CREATE_MAIL_SPOOL` are documented but inactive in this fixture.

### Dependencies
- Consumed by Shadow user-management tooling that reads `/etc/default/useradd` semantics (`useradd`, and indirectly tests around `usermod` flows).
- Depends on test harness placing this file at the expected path for the case (`config/etc/default/useradd`).

### Integration role
- Acts as environment input for this specific regression/behavior test.
- Helps isolate CLI behavior from host defaults by pinning explicit config values in test scope.

### Risks
- `EXPIRE=2007-12-02` is time-sensitive by design (always in the past now), which can affect expectations if test logic assumes relative dates differently.
- `SHELL=/bin/foobar` may fail differently across environments if validation rules or filesystem checks change.
- If harness path mapping is wrong, tests may silently use host `/etc/default/useradd`, causing non-reproducible results.

### Study notes
- Cross-check this fixture against assertions in `27_usermod-e_invalid1` to confirm which field(s) are actually under test versus incidental noise.
- Validate whether the test expects parse acceptance, warning, or hard failure for past `EXPIRE` and invalid shell defaults.
- When debugging failures, first confirm the fixture is mounted/copied into the runtime root used by the test.

