# Research: sources/base-system/shadow/tests/failures/useradd/11_useradd_time_0/config/etc/default/useradd

Source group: `group-005504-520b4cbfa431`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/useradd/11_useradd_time_0/config/etc/default/useradd`

### Purpose
Test fixture for `useradd(8)` default configuration in a failure-case test (`failures/useradd/11_useradd_time_0`).  
It supplies deterministic non-default values so the test can exercise how `useradd` reads and applies `/etc/default/useradd`.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally unusual shell path; useful for validating that defaults are read as configured (and potentially for invalid-shell behavior paths).
- `GROUP=10`: default group ID used when `-n` behavior applies.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: default inactive days after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiry date.
- Commented options:
  - `SKEL` (skeleton files directory)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

### Dependencies
- Consumed by `useradd` from the Shadow suite (`shadow-utils`) via `/etc/default/useradd` semantics.
- Behavior also depends on system/group database state (`/etc/group`, NSS), and runtime date handling for `EXPIRE` logic.
- Test harness likely mounts/copies this file into an isolated config root for the case.

### Integration role
- Acts as a controlled input to the `11_useradd_time_0` failure scenario.
- Pins defaults so test outcomes do not depend on host distro defaults.
- Supports coverage of date-related handling (`EXPIRE`) and default-account-attribute parsing.

### Risks / edge cases
- `EXPIRE=2007-12-02` is historical; test may be sensitive to “already expired” interpretation and time-origin logic.
- `SHELL=/bin/foobar` may not exist; if test intent is not shell validation, this can introduce secondary failure signals.
- `GROUP=10` assumes meaning/stability of GID 10 in test environment; mismatch can alter behavior.
- `HOME=/tmp` may collide with environment policies or permissions in stricter sandboxes.

### Study notes
- For analysis, correlate with the exact `useradd` invocation in this test case to see which defaults are expected to apply vs. overridden by CLI flags.
- Check whether the assertion is about parse/format validity, expiry computation, or account-creation refusal.
- Compare with neighboring `useradd` failure fixtures to identify which single variable change drives this specific test.

